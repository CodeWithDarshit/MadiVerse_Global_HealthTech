# Governance, Safety & Responsible Research

## Purpose
This directory defines minimum practices for responsible learning, research, engineering and prototype development across MADIVERSE.

## Non-negotiable principles
- Human welfare and patient safety take priority over speed or novelty.
- Respect privacy, confidentiality, consent, data minimization and applicable law.
- Be honest about evidence, uncertainty, limitations and conflicts of interest.
- Do not present educational prototypes as clinically validated or approved.
- Use qualified supervision for clinical, wet-lab, human-subject, animal, biosafety, medical-device or other regulated work.
- Do not attempt diagnosis or treatment on real people using unvalidated systems.

## Data rules
1. Never commit patient-identifiable or confidential health data.
2. Prefer synthetic or appropriately licensed open datasets.
3. Verify data provenance, license, consent basis, permitted use and known biases.
4. Store secrets outside source control; use environment variables and secret managers.
5. Document retention, access, transformations and deletion expectations.

## Research integrity
- Predefine the question, outcome measures and analysis where feasible.
- Preserve raw observations appropriately and document transformations.
- Report failed experiments and negative findings.
- Avoid cherry-picking, fabricated results, misleading visualizations and unsupported performance claims.
- Cite original sources and respect licenses and intellectual property.

## AI and clinical safety
For every AI-related healthcare prototype, document intended use, excluded use, users, foreseeable harms, failure modes, human oversight, subgroup performance, calibration, robustness, privacy and escalation paths. A benchmark score alone is not evidence of clinical utility.

## Work requiring external oversight
Human-subject research, clinical studies, biological experimentation, pathogen work, animal studies, medical-device testing and deployment in care settings may require ethics review, institutional authorization, biosafety controls, qualified supervision and regulatory review. Do not bypass these requirements.

## Incident handling
Stop the affected activity, preserve relevant logs without exposing personal data, notify the responsible supervisor or maintainer, assess impact, document corrective action and do not conceal safety concerns.

## Review
These guidelines are a project baseline, not legal advice. Update them as the project matures and obtain domain-expert review before any real-world deployment.
