# FADM Actions

Public repository for small, reusable, auditable GitHub Actions workflows used by FADM.

## Scope

This repository contains generic automation building blocks only. The private source of truth is [FADM Core](https://github.com/ForgeBlue-Factory/fadm-core).

## Available workflows

| Workflow | Purpose | Contract |
|---|---|---|
| `reusable-json-validation.yml` | Validate a JSON object and required top-level keys | [JSON Validation v1](docs/json-validation-v1.md) |
| `reusable-dry-run-plan.yml` | Validate a dry-run plan envelope and calculate a deterministic normalized digest | [Dry-Run Plan v1](docs/dry-run-plan-v1.md) |

## Versioning and adoption

- Each contract has an explicit version.
- Consumers must review the exact implementation and pin a full 40-character commit SHA.
- A digest is an integrity identifier for the normalized input under the pinned implementation. It is not approval, authorization, or a digital signature.
- Breaking contract changes require a new contract version.

## Security model

- No FADM private records, internal decisions, credentials, production data, or private evidence belong here.
- Workflows do not inherit caller secrets.
- Workflow token permissions are empty unless a reviewed requirement proves otherwise.
- Inputs are untrusted. They are passed through environment variables, not interpolated into shell source.
- Workflows do not execute caller-provided payload content.
- Public code must be reviewed before the private Core repository adopts a revision.

## Current status

Bootstrap implementation. Workflows validate public contracts and provide limited outputs. They do not execute plans, grant approvals, deploy infrastructure, or mutate repositories.
