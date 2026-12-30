# FADM Actions Stabilization Plan

## Goal

Integrate the existing public v1 validators on an isolated branch, add repeatable zero-dependency tests and least-privilege CI, and prepare clear consumer and contributor documentation without enabling FADM execution.

## Tasks

1. **Preserve existing v1 assets**
   - Include the JSON validator, JSON v1 contract, and public security policy from the reviewed PR #1 head.
   - Preserve the dry-run validator, schema, example, and contract from the reviewed PR #2 head.
   - Do not alter either original Draft PR.

2. **Add executable contract tests**
   - Add `tests/test_workflow_contracts.py`.
   - Extract and execute the Python source embedded in each reusable workflow.
   - Cover positive and negative JSON validation, malformed/non-object inputs, missing/duplicate required keys, valid dry-run plans, wrong mode, duplicate step IDs and JSON keys, non-standard constants, 48,000-byte limit, and depth limit.
   - Use only the Python standard library.

3. **Add pull-request CI**
   - Add `.github/workflows/contract-tests.yml`.
   - Trigger on pull requests targeting `main` and manual dispatch only.
   - Use `ubuntu-24.04`, a five-minute timeout, `contents: read`, pinned checkout SHA, and `persist-credentials: false`.
   - Run `python3 -m unittest discover -s tests -v`.
   - Invoke both reusable workflows from the CI workflow and assert status, step count, and digest outputs.

4. **Complete repository documentation**
   - Update README with both workflows, pinned-SHA examples, status, and authority boundary.
   - Add contribution guidance and maintain SECURITY.md.
   - Update CHANGELOG with stabilization changes while keeping release status unreleased.
   - Link the contract documents and schema.

5. **Verify and report**
   - Read back every changed file from the exact branch.
   - Inspect the complete branch diff against `main`.
   - Run the hosted CI triggered by the Draft PR and inspect the run/job result.
   - Resolve all test failures and security issues before presenting the PR.
   - Keep the PR Draft; do not merge, tag, or publish.

## Review focus

- Workflow inputs must never be interpolated into shell source.
- No payload content or private data should appear in CI logs.
- The test extractor must run the workflow's actual embedded Python, not a parallel reimplementation.
- No permissions beyond read-only contents access for CI.
- No changes to the existing public v1 contracts or the private Core.
- No FADM activation or authority escalation.
