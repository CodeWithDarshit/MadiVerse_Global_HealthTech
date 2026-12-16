# Engineering

This workspace contains software architecture, implementation standards and technical design records.

## Engineering lifecycle
Problem definition → requirements → architecture → implementation → automated tests → security/privacy review → evaluation → documentation → maintenance.

## Minimum standards
- Small, focused modules and clear interfaces.
- Meaningful names, type hints where useful and explanatory documentation.
- Unit tests for core logic and integration tests for system boundaries.
- Input validation, explicit errors and structured logging.
- Dependency pinning and reproducible setup instructions.
- No secrets in source control.
- Accessibility and usability considered early.
- Threat modelling for systems handling sensitive data.
- Human oversight and safe failure modes for consequential AI systems.

## Architecture decision records
For significant choices, create an ADR with context, options, decision, consequences, risks and review date.

## Prototype boundary
A working demo demonstrates technical feasibility only within its tested conditions. It does not establish reliability, security, clinical effectiveness or regulatory compliance.
