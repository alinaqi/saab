"""Offline core structural and cross-record checks; not a security or conformance verifier."""
import argparse, hashlib, json, math, re
from pathlib import Path, PurePosixPath
from jsonschema import Draft202012Validator, FormatChecker
BASE=Path(__file__).resolve().parent
KINDS=tuple(p.name.removesuffix('.schema.json') for p in sorted((BASE/'schemas').glob('*.schema.json')))
def read(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def digest(path): return 'sha256:'+hashlib.sha256(Path(path).read_bytes()).hexdigest()
def fail(msg): raise ValueError(msg)
def require(condition,message):
    if not condition: fail(message)
def structure(record):
    kind=record.get('kind'); require(kind in KINDS,f'Unknown core record kind {kind}')
    schema=read(BASE/'schemas'/f'{kind}.schema.json'); Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema,format_checker=FormatChecker()).validate(record)
    return record

def normalized_rel(path):
    p=PurePosixPath(path)
    require(not p.is_absolute() and '\\' not in path and not any(part in ('..','.') for part in p.parts) and p.as_posix()==path, f'Noncanonical artifact path {path}')
    return p

def package_index_digest(entries):
    # Freeze algorithm v1: sorted Unicode POSIX paths; UTF-8 compact JSON, sorted object keys.
    data=sorted(entries,key=lambda e:e['path']); require(len({e['path'] for e in data})==len(data),'Duplicate index path')
    for e in data:
        normalized_rel(e['path']); require(bool(re.fullmatch(r'sha256:[0-9a-f]{64}',e['digest'])),'Invalid digest')
    return 'sha256:'+hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')).hexdigest()

def validate_manifest(m,root,manifest_path=None):
    paths=set(); idx=[]
    for e in m['artifacts']:
        rel=normalized_rel(e['path']); require(e['path'] not in paths,'Duplicate manifest path'); paths.add(e['path']); names=[part.lower() for part in rel.parts]
        require(not any('overlay' in n or 'conformance-report' in n or n in {'certificate.json','candidate-results','heldout','private','verifier-package','manifest.json','manifest.yaml'} for n in names), f'Forbidden frozen-builder artifact {rel}')
        p=root/rel; require(p.resolve().is_relative_to(root.resolve()) and not p.is_symlink() and p.is_file(),f'Missing or unsafe artifact {p}')
        require(digest(p)==e['digest'],f'Artifact digest mismatch {p}')
        if p.suffix=='.json':
            obj=read(p)
            if isinstance(obj,dict):
                require(obj.get('kind') not in {'release-overlay','freeze-receipt'},'Post-build/outer receipt inside builder artifact')
                require(obj.get('visibility')!='verifier-only','Private scenario/projection in builder package')
        idx.append({'path':e['path'],'digest':e['digest']})
    if manifest_path:
        idx.append({'path':Path(manifest_path).relative_to(root).as_posix(),'digest':digest(manifest_path)})
        return package_index_digest(idx)

def counts(c):
    require(sum(c[k] for k in ('passed','failed','blocked','unexecuted','unqualified'))==c['planned'],'Planned count does not reconcile')
    return c['passed']/c['planned'] if c['planned'] else None

def validate_profile(p):
    applicable=[d for d in p['dimensions'] if d['applicable']]
    require(len({d['id'] for d in p['dimensions']})==len(p['dimensions']),'Duplicate dimension')
    require(applicable,'No applicable dimensions')
    require(all(d['planned_units']>0 and d['exclusion_reason'] is None for d in applicable),'Missing applicable denominator or incorrectly excluded')
    require(all(d['diagnostic_weight']==0 and d['exclusion_reason'] for d in p['dimensions'] if not d['applicable']),'Non-applicable dimensions must have zero weight and rationale')
    require(math.isclose(sum(d['diagnostic_weight'] for d in applicable),1,abs_tol=1e-8),'Diagnostic weights must sum to 1')

def validate_overlay(o,p,f):
    require(o['profile_ref']==p['id']==f['profile_ref'],'Profile ref mismatch')
    require(o['freeze_receipt_ref']==f['id'] and o['blueprint_package_digest']==f['blueprint_package_digest'] and o['profile_digest']==f['profile_digest'] and o['holdout_commitment_ref']==f['holdout_commitment_ref'],'Overlay differs from freeze receipt')
    require(o['assurance_tier']==p['assurance_tier']==f['assurance_tier'],'Assurance tier mismatch')
    dims={x['id']:x for x in p['dimensions'] if x['applicable']}; measured={x['dimension_ref']:x for x in o['dimensions']}
    require(set(dims)==set(measured) and len(measured)==len(o['dimensions']),'Dimension inventory mismatch')
    qualified=True; fid=0
    for k,d in dims.items():
        m=measured[k]; value=counts(m['counts']); require(m['counts']['planned']==d['planned_units'],f'Frozen denominator changed: {k}')
        require(value is not None and m['ratio'] is not None and math.isclose(value,m['ratio'],abs_tol=1e-8),f'Invalid diagnostic ratio: {k}')
        expected='pass' if value>=d['minimum_pass_ratio'] else 'fail'; require(m['gate_status']==expected,f'Incorrect dimension verdict: {k}'); qualified &= expected=='pass'; fid+=d['diagnostic_weight']*value
    if o['diagnostic_fidelity'] is not None: require(math.isclose(o['diagnostic_fidelity'],fid,abs_tol=1e-8),'Diagnostic F mismatch')
    h=o['heldout']; h_count=h['counts']['planned']; par=p['holdout_policy']; counts(h['counts'])
    required=math.ceil(h_count*par['pass_floor']); independent=max(par['independent_author_min_groups'],math.ceil(h_count*par['independent_author_min_share']))
    require(h['required_passes']==required and h['meets_minimum']==(h_count>=par['min_groups']),'Wrong hold-out arithmetic')
    require(h['independently_authored_groups']<=h_count,'Impossible author count'); hold_pass=h_count>=par['min_groups'] and h['independently_authored_groups']>=independent and h['counts']['passed']>=required
    require((h['gate_status']=='pass')==hold_pass,'Wrong hold-out gate verdict')
    if o['verdict'] in {'PILOT_PASS','CERTIFIED'}:
        require(qualified and hold_pass,'Positive verdict despite failed dimension or hold-out')
        gates={g['id']:g['status'] for g in o['gates']}; require(len(gates)==len(o['gates']),'Duplicate gate')
        require(set(p['required_gate_refs'])<=set(gates),'Missing mandatory gate')
        require(all(gates[k]=='pass' for k in p['required_gate_refs']),'Mandatory gate failed')
        if o['verdict']=='CERTIFIED': require(gates.get('G11')=='pass' and o['signature_ref'],'Missing full G11 or signature reference')

def validate_example(root):
    records={k:structure(read(root/f'{k}.json')) for k in KINDS}; refs={x['id']:x['kind'] for x in records.values()}
    require(len(refs)==len(records),'Duplicate record ID')
    for ck in records['claim']['evidence_refs']: require(refs.get(ck)=='evidence','Missing claim evidence')
    for ck in records['requirement']['claim_refs']: require(refs.get(ck)=='claim','Missing requirement claim')
    for ck in records['scenario']['requirement_refs']: require(refs.get(ck)=='requirement','Missing scenario requirement')
    for ck in records['test-projection']['scenario_refs']: require(refs.get(ck)=='scenario','Missing test scenario')
    m,p,h,f,o=(records[k] for k in ('manifest','verification-profile','holdout-commitment','freeze-receipt','release-overlay'))
    require(records['evidence']['authorization_ref']==m['authorization_ref']==records['authorization-manifest']['id'],'Authorization reference mismatch')
    require(m['profile_ref']==h['profile_ref']==f['profile_ref']==p['id'],'Profile identity mismatch')
    require(m['holdout_commitment_ref']==h['id']==f['holdout_commitment_ref'],'Hold-out commitment mismatch')
    require(h['profile_digest']==f['profile_digest']==digest(root/'verification-profile.json'),'Profile digest mismatch')
    require(h['precommit_contract_digest']==p['contract_digest'],'Precommit contract mismatch')
    require(f['commitment_artifact_digest']==digest(root/'holdout-commitment.json'),'Commitment digest mismatch')
    require(validate_manifest(m,root,root/'manifest.json')==f['blueprint_package_digest'],'Frozen package digest mismatch')
    validate_profile(p); validate_overlay(o,p,f)
    return len(records)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('record',nargs='?',type=Path);ap.add_argument('--fixtures',type=Path,default=BASE/'examples');args=ap.parse_args()
    if args.record: structure(read(args.record));print('Structurally valid:',args.record)
    else: print('Validated',validate_example(args.fixtures),'synthetic core documents, references, exact-byte digests and example release-overlay arithmetic.')
