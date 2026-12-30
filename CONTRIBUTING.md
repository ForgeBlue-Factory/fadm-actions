# Contributing

## Scope and trust boundary

This is a public repository. Treat every issue, pull request, workflow input, and contribution as untrusted. Do not submit private FADM records, credentials, internal evidence, production payloads, or sensitive data.

Contributions must remain generic, deterministic, and independently reviewable. Do not add execution, approval, deployment, repository-write, credential, or infrastructure-management capabilities to a reusable validator.

## Required checks

- Add or update dependency-free tests under `tests/` for observable contract behavior.
- Tests must execute the exact embedded validator code from the workflow file; do not maintain a second implementation as the test oracle.
- Run `python3 -m unittest discover -s tests -v`.
- Keep reusable workflows read-only, secret-free, and free of unnecessary third-party actions.
- Pin any third-party action to a full commit SHA.
- Document input/output compatibility and security implications.

## Review and release

- Breaking changes require a new contract version and explicit migration notes.
- Consumers must pin reusable workflows to a reviewed full commit SHA.
- A successful validation result or digest is not approval or authorization.
- Do not merge or publish a release solely because local tests pass; review workflow runtime evidence and the full diff.
