# Security Policy

## Supported security boundary

This repository is public. Treat every input, payload, issue, pull request, and contribution as untrusted.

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

## Current workflow

The initial JSON validation workflow:
- has no secret inputs;
- grants no GitHub token permissions;
- does not check out source code;
- does not run commands from the payload;
- reports validation status only.
