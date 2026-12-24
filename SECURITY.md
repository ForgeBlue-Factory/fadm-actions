# Security Policy

## Supported security boundary

This repository is public. Treat every input, payload, issue, pull request, and contribution as untrusted.

## Rules

1. Never commit credentials, access tokens, private keys, internal FADM documents, private execution logs, customer data, or private evidence.
2. Do not request or inherit caller secrets by default.
3. Do not grant write permissions to GITHUB_TOKEN unless a reviewed requirement explicitly needs them.
4. Prefer workflows that do not check out or execute caller-provided source code.
5. Pass workflow inputs through environment variables; do not interpolate untrusted values directly into shell source.
6. Pin third-party actions and cross-repository reusable workflows to full commit SHAs.
7. Keep actions deterministic, minimal, and independently testable.
8. Do not add deployment, repository-write, infrastructure, credential, or privileged execution capabilities without an explicit security review.
9. Never treat a validated plan or its digest as an approval or execution authorization.
10. Report suspected vulnerabilities privately to the repository maintainers rather than publishing exploit details in an issue.

## Current workflows

### JSON object validation

- Has no secret inputs.
- Grants no GitHub token permissions.
- Does not check out source code.
- Does not run commands from the payload.

### Dry-run plan validation

- Has no secret inputs.
- Grants no GitHub token permissions.
- Requires mode=dry_run and validates a bounded, versioned envelope.
- Rejects duplicate JSON keys, unknown structural fields, invalid step identifiers, and unsupported risk labels.
- Does not execute steps, authorize actions, or print the plan payload.
- Returns only a status, step count, and normalized SHA-256 digest.

## Data handling

Only synthetic or approved non-sensitive values may be passed to public workflows. Hashes of low-entropy or sensitive values can still disclose information through guessing; do not use a digest as a substitute for data classification.
