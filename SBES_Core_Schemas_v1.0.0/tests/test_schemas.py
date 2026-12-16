import copy, importlib.util, unittest
from pathlib import Path
from jsonschema import ValidationError
P=Path(__file__).resolve().parents[1]; spec=importlib.util.spec_from_file_location('validate',P/'validate.py'); v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
E=P/'examples'
class Core(unittest.TestCase):
    def get(self,k): return copy.deepcopy(v.read(E/f'{k}.json'))
    def test_all_schema_examples(self): self.assertEqual(v.validate_example(E),11)
    def bad(self,r): self.assertRaises(ValidationError,v.structure,r)
    def test_missing_claim_provenance(self):
        r=self.get('claim');r['evidence_refs']=[];self.bad(r)
    def test_unknown_claim_status(self):
        r=self.get('claim');r['epistemic_status']='probably';self.bad(r)
    def test_corroboration_requires_two_evidence_ids(self):
        r=self.get('claim');r['epistemic_status']='corroborated';self.bad(r)
    def test_invalid_digest(self):
        r=self.get('manifest');r['artifacts'][0]['digest']='gibberish';self.bad(r)
    def test_manifest_cannot_assert_l4(self):
        r=self.get('manifest');r['prebuild_readiness']='L4';self.bad(r)
    def test_manifest_postbuild_overlay_rejected(self):
        r=self.get('manifest');r['artifacts'].append({'path':'release-overlay.json','digest':v.digest(E/'release-overlay.json'),'classification':'builder-visible','media_type':'application/json'});self.assertRaises(ValueError,v.validate_manifest,r,E)
    def test_private_artifact_rejected(self):
        r=self.get('manifest');r['artifacts'].append({'path':'heldout/private.json','digest':r['artifacts'][0]['digest'],'classification':'builder-visible','media_type':'application/json'});self.assertRaises(ValueError,v.validate_manifest,r,E)
    def test_pilot_cannot_award_l4(self):
        r=self.get('release-overlay');r['earned_readiness']='L4';self.bad(r)
    def test_pilot_cannot_claim_certified(self):
        r=self.get('release-overlay');r['verdict']='CERTIFIED';self.bad(r)
    def test_minimum_holdout_scope(self):
        r=self.get('verification-profile');r['holdout_policy']['min_groups']=9;self.bad(r)
    def test_diagnostic_only(self):
        r=self.get('verification-profile');r['fidelity_policy']='aggregate-gate';self.bad(r)
    def test_9_of_10_cannot_pass(self):
        r=self.get('release-overlay');r['heldout']['gate_status']='pass';self.assertRaises(ValueError,v.validate_overlay,r,self.get('verification-profile'),self.get('freeze-receipt'))
    def test_no_denominator_change(self):
        r=self.get('release-overlay');r['dimensions'][0]['counts']['planned']=49;self.assertRaises(ValueError,v.validate_overlay,r,self.get('verification-profile'),self.get('freeze-receipt'))
    def test_no_retroactive_overlay_binding(self):
        r=self.get('release-overlay');r['blueprint_package_digest']='sha256:'+'0'*64;self.assertRaises(ValueError,v.validate_overlay,r,self.get('verification-profile'),self.get('freeze-receipt'))
    def test_prose_baseline_required_pilot(self):
        r=self.get('verification-profile');r['baseline_experiment_required']=False;self.bad(r)
    def test_no_corrupted_artifact_digest(self):
        r=self.get('manifest');r['artifacts'][0]['digest']='sha256:'+'0'*64;self.assertRaises(ValueError,v.validate_manifest,r,E)
    def test_no_circular_commitment_field(self):
        r=self.get('holdout-commitment');r['blueprint_package_digest']='sha256:'+'0'*64;self.bad(r)
    def test_minimum_verifier_authorship(self):
        r=self.get('release-overlay');r['heldout']['counts']['passed']=10;r['heldout']['counts']['failed']=0;r['heldout']['independently_authored_groups']=1;r['heldout']['gate_status']='pass';self.assertRaises(ValueError,v.validate_overlay,r,self.get('verification-profile'),self.get('freeze-receipt'))
    def test_10_of_10_holdout_meets_gate_but_other_gate_blocks(self):
        r=self.get('release-overlay');r['heldout']['counts']['passed']=10;r['heldout']['counts']['failed']=0;r['heldout']['gate_status']='pass';r['verdict']='PILOT_PASS';self.assertRaises(ValueError,v.validate_overlay,r,self.get('verification-profile'),self.get('freeze-receipt'))
    def test_full_certification_requires_signature(self):
        r=self.get('release-overlay');r['assurance_tier']='FULL_CERTIFICATION';r['verdict']='CERTIFIED';r['earned_readiness']='L4';self.bad(r)
if __name__=='__main__': unittest.main()
