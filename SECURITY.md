# Security Policy

## Supported security boundary

This repository is public. Treat every input, payload, issue, pull request, and contribution as untrusted. The reusable workflows are validation primitives; they are not an execution environment, approval service, or authorization boundary.

## Rules

1. Never commit credentials, access tokens, private keys, internal FADM documents, private execution logs, customer data, or private evidence.
2. Do not request or inherit caller secrets by default.
3. Do not grant write permissions to `GITHUB_TOKEN` unless a reviewed requirement explicitly needs them.
4. Prefer workflows that do not check out or execute caller-provided source code.
5. Pass workflow inputs through environment variables; do not interpolate untrusted values directly into shell source.
6. Pin third-party actions and cross-repository reusable workflows to full commit SHAs.
7. Keep actions deterministic, minimal, and independently testable.
8. Do not add deployment, repository-write, infrastructure, credential, or privileged execution capabilities without an explicit security review.
9. Report suspected vulnerabilities privately to the repository maintainers rather than publishing exploit details in an issue.

## Current reusable workflows

Both reusable workflows are invoked through `workflow_call` and currently:

- declare `permissions: {}` for their jobs;
- declare no secret inputs and do not request caller secrets;
- do not check out caller source code or invoke third-party actions;
- pass untrusted inputs through environment variables rather than embedding them in shell source;
- validate data without evaluating payload content as commands or code.

The JSON validation workflow checks that the input is a JSON object and that configured top-level keys exist. Its output is a validation status.

The dry-run plan workflow validates the public v1 envelope, applies additional implementation-level limits documented in [Dry-Run Plan Contract v1](docs/dry-run-plan-v1.md), and returns only a status, step count, and normalized SHA-256 digest. It does not print the plan payload.

These properties describe the current implementations, not a guarantee about future revisions. Review the exact pinned commit and its workflow files before adopting an update.

## Consumer security requirements

- Pin each cross-repository reusable workflow reference to a reviewed full 40-character commit SHA. Do not use a mutable branch or tag as the production trust anchor.
- Do not pass credentials, private FADM records, production data, or sensitive payloads to these public workflows.
- Treat all inputs and outputs as untrusted data. A successful result, risk label, step count, or digest is not approval, authorization, or evidence that an operation is safe.
- Keep owner approval, policy evaluation, and any execution authorization in the private FADM Core or another separately reviewed trusted boundary.
- Review workflow permissions and the complete diff whenever changing a pinned revision.

## Reporting

Report suspected vulnerabilities privately to the repository maintainers. Do not publish exploit details or sensitive FADM evidence in public issues or pull requests.
