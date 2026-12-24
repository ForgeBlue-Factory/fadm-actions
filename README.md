# FADM Actions

Public repository for small, reusable, auditable GitHub Actions workflows used by FADM.

## Scope

This repository contains generic automation building blocks only. The private source of truth is [FADM Core](https://github.com/ForgeBlue-Factory/fadm-core).

Initial capability:

- `reusable-json-validation.yml`: validate that a caller-supplied JSON string is a JSON object and optionally verify required top-level keys.

## Security model

- No FADM private records, internal decisions, credentials, production data, or private evidence belong here.
- Workflows must not receive secrets unless a separately reviewed design requires them.
- No `secrets: inherit` by default.
- Keep workflow permissions empty or read-only unless a documented requirement proves otherwise.
- Consumers should pin reusable workflows to a full commit SHA.
- Public code is untrusted until reviewed and pinned by the private core repository.

## Use

See [docs/json-validation-v1.md](docs/json-validation-v1.md) for the contract and caller example.

## Status

Bootstrap implementation. The workflow is intentionally limited to deterministic JSON shape checks; it does not execute payload instructions, access private repositories, or perform external mutations.
