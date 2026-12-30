# FADM Actions — Stabilization Design v0.1.0

Date: 2026-12-30

## Objective

Prepare the public reusable-workflow repository for rapid, low-cost development while preserving the existing validation contracts and keeping FADM operational execution out of scope.

## Baseline

- Default branch: `main`.
- Existing work is in two open Draft pull requests: JSON object validation (PR #1) and dry-run plan validation (PR #2).
- The stabilization branch is based on the exact PR #2 head commit and incorporates the JSON workflow and its contract from PR #1. The original PRs remain unchanged and open.
- No stable release or runtime CI evidence was established at baseline.

## Decisions

1. Preserve both existing v1 contracts; do not rename inputs, outputs, or semantics.
2. Keep the public workflows generic, secret-free, non-executing, and read-only.
3. Keep private schemas, authorization policy, approvals, and execution authority in FADM Core.
4. Add a dependency-free Python standard-library test suite that executes the exact embedded workflow scripts, plus hosted smoke jobs that invoke both reusable workflows and assert their outputs.
5. Run the suite only for pull requests to `main` or manual dispatch. Do not run it on every branch push.
6. Pin the sole third-party action (`actions/checkout`) to a full commit SHA and disable credential persistence.
7. At design time, keep stabilization as a Draft PR pending Owner review; after explicit Owner approval, mark it ready and merge. Do not create a release tag or publish a release.
8. Do not change repository settings, branch protection, secrets, variables, or Actions billing configuration.
9. Do not add privileged or operational FADM capabilities. FADM remains under its separate CONTROLLED HOLD.

## Security properties

- Reusable workflows retain `permissions: {}`.
- The contract-test workflow has only `contents: read`.
- No secrets, private data, or user-provided plan payloads are passed to CI.
- CI executes repository-owned tests on GitHub-hosted runners and has a five-minute job timeout.
- Third-party action credentials are not persisted.
- No workflow performs repository writes, deployment, or external mutations.

## Acceptance criteria

- Both reusable workflow files and v1 contract documents are present.
- The JSON Schema parses using the Python standard library.
- Tests cover valid and invalid input classes for both workflows, including duplicate keys/IDs, non-standard constants, size and depth limits.
- Tests inspect the actual embedded validator code, not a copied implementation.
- CI is defined with least privilege and a pinned action.
- README, security policy, contribution guidance, and changelog describe the actual repository boundary.
- The pull request targeted `main`; after the Owner's explicit approval it was marked ready and squash-merged. No release tag was created.
- Hosted smoke jobs invoke both reusable workflows and verify their returned outputs.

## Explicit non-goals

No production FADM execution, approval, key/signature implementation, private Core integration, merge to `main`, release tag, version publication, or changes to organization/repository settings.
