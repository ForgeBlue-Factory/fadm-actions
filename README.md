# FADM Actions

Public repository of small, reusable, auditable GitHub Actions workflows for FADM.

## Scope and authority boundary

This repository contains generic, non-privileged validation building blocks only. The private source of truth for FADM requirements, policy, schemas, approvals, and execution authority remains [FADM Core](https://github.com/ForgeBlue-Factory/fadm-core).

A successful validation result, risk label, or digest is not approval, authorization, or permission to execute a plan. These workflows do not execute payload instructions, access private repositories, or perform external mutations.

## Reusable workflows

| Workflow | Contract | Purpose |
|---|---|---|
| `.github/workflows/reusable-json-validation.yml` | [JSON v1](docs/json-validation-v1.md) | Validate JSON object shape and required top-level keys |
| `.github/workflows/reusable-dry-run-plan.yml` | [Dry-run plan v1](docs/dry-run-plan-v1.md) | Validate a bounded dry-run plan and return status, step count, and SHA-256 digest |

### Consumer requirements

- Pin every reusable workflow reference to a reviewed full 40-character commit SHA.
- Do not pass credentials, secrets, private FADM records, production data, or sensitive payloads.
- Treat all caller-provided values as untrusted.
- Keep approval and execution checks in the private Core; never infer authority from a validator output.

Example reference (replace the placeholder with a reviewed commit SHA):

```yaml
jobs:
  validate:
    uses: ForgeBlue-Factory/fadm-actions/.github/workflows/reusable-dry-run-plan.yml@FULL_40_CHARACTER_COMMIT_SHA
    with:
      plan_json: '{"contract_version":"1","plan_id":"example-1","mode":"dry_run","steps":[{"step_id":"inspect-1","operation":"repository.inspect","risk_level":"low"}]}'
```

## Development and verification

The repository uses a Python standard-library test suite. No package installation is required:

```bash
python3 -m unittest discover -s tests -v
```

Pull requests targeting `main` run the same suite on a GitHub-hosted runner. CI uses read-only repository access, a pinned checkout action, and no repository secrets.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Status

Stabilization v0.1.0 is merged on `main` (PR #3). No stable release tag has been published. The reusable validators are public validation primitives only; they are not an FADM runtime and do not change FADM's CONTROLLED HOLD status.
