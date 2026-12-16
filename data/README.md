# Data Governance and Dataset Catalogue

This directory stores data documentation, schemas, synthetic data specifications and dataset cards—not private patient records.

## Dataset card template
- Name, version and source
- Owner and contact
- License and permitted uses
- Collection context and consent/provenance
- Population and sampling
- Variables and units
- Missingness and known errors
- Known representation gaps and biases
- Preprocessing and transformations
- Intended and prohibited uses
- Privacy and security assessment
- Citation and access date

## Rules
Never commit credentials, direct identifiers, medical records, private images, or confidential institutional data. De-identification is not automatically risk-free. Confirm authorization and re-identification risk before use.

Prefer synthetic data for early development. Synthetic data must be labelled as synthetic and must not be mistaken for real-world clinical evidence.
