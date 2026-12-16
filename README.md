# Software as a Blueprint (SaaB)

An open framework for turning existing, authorized software into a portable, evidence-backed blueprint that an independent team or AI agent can rebuild and verify.

Made by [Palgu](https://palgu.ai).

> The implementation is evidence, not the product of extraction. The product of extraction is a traceable, independently interpretable, verifiable product contract.

## What is a blueprint?

A blueprint captures what a product does and why: capabilities, journeys, business rules, data, permissions, interfaces, constraints and executable acceptance tests. It does not contain the original application code. Claims link to evidence or are marked as inferred or unknown.

A buyer can take a blueprint, choose their own stack and hosting, adapt it, and check the result against the same contract.

## What is in this repository

| Document | What it covers |
| --- | --- |
| [Software Blueprint Extraction Standard (SBES) v2.1](SBES_v2.1.md) | What a blueprint contains, how it is extracted, evidence rules, quality gates and readiness levels L0 to L4 |
| [Blueprint Conformance and Rebuild Protocol (BCRP) v1.1](Blueprint_Conformance_and_Rebuild_Protocol_v1.1.md) | How to prove that an independent rebuild satisfies a blueprint: held-out tests, mutation testing, isolation, scoring and audit |
| [SBES Core Schemas v1.0.0](SBES_Core_Schemas_v1.0.0/README.md) | JSON Schemas for 11 core records, with synthetic examples, a validator and tests |

Start with SBES sections 1 and 2, then look at the [example records](SBES_Core_Schemas_v1.0.0/examples/).

## Validate the schemas

Requires Python 3.9 or later.

```bash
cd SBES_Core_Schemas_v1.0.0
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.txt
python validate.py
python -m unittest discover -s tests -v
```

## Status

This is a draft, published for review. The specifications are proposed, the thresholds still need calibration, and the schemas cover the core records rather than every artifact type in the standard. All example records are synthetic.

Palgu's reference implementation is not published here yet.

## Feedback

Open an issue with the document name and section number.

## License

This repository is licensed under the [MIT License](LICENSE). You can use, copy, modify, merge, publish, distribute, sublicense, and sell the framework and its schemas, including in commercial products. If you reuse or extend it, you must keep the copyright and permission notices, which credit Palgu.

Suggested credit line:

> Based on [Software as a Blueprint](https://github.com/alinaqi/saab) by [Palgu](https://palgu.ai).
