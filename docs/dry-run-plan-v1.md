# Dry-Run Plan Contract v1

## Purpose

This contract defines a small public envelope for describing a proposed plan. The public workflow validates shape and produces a digest. It does not execute, authorize, approve, schedule, or mutate any operation.

## Workflow

`.github/workflows/reusable-dry-run-plan.yml`

Trigger: `workflow_call`.

### Input

| Input | Type | Required | Meaning |
|---|---|---:|---|
| `plan_json` | string | Yes | Version 1 plan envelope; maximum 48,000 UTF-8 bytes |

### Outputs

| Output | Meaning |
|---|---|
| `plan_status` | `validated` when the shape contract passes |
| `plan_sha256` | SHA-256 of the deterministic normalized JSON representation |
| `step_count` | Number of validated steps |

## Envelope

The root object must contain exactly:

- `contract_version`: string `"1"`.
- `plan_id`: a 1–64 character identifier.
- `mode`: exactly `"dry_run"`.
- `steps`: an array containing 1–100 step objects.

Each step contains exactly the required `step_id`, `operation`, `risk_level` fields and optional `parameters` object.

- `step_id` is unique within the plan.
- `operation` is a lowercase identifier.
- `risk_level` is one of `low`, `medium`, `high`, or `critical`.
- `parameters`, when present, must be an object.

Duplicate JSON object keys and non-standard JSON constants are rejected. The maximum JSON nesting depth is 32.

The machine-readable schema is `schemas/dry-run-plan-v1.schema.json`.

## Example

```json
{
  "contract_version": "1",
  "plan_id": "smoke-test-001",
  "mode": "dry_run",
  "steps": [
    {
      "step_id": "inspect-001",
      "operation": "repository.inspect",
      "risk_level": "low",
      "parameters": {
        "target": "synthetic-example"
      }
    }
  ]
}
```

## Hash semantics

The workflow serializes the validated object with sorted keys, compact separators, UTF-8 output, and non-ASCII characters preserved, then calculates SHA-256. This is a deterministic normalization profile for this pinned workflow implementation; it is not RFC 8785/JCS and is not a digital signature, authorization token, or proof of approval.

The plan payload itself is not returned as an output and is not printed to logs. Consumers should retain their source plan in their own trusted repository.

## Security and authority boundary

- Public validation establishes structural conformance only.
- A risk label is declarative input; this workflow does not decide whether a step is safe.
- A validated plan is not an approved plan.
- Approval must be a separate owner-controlled event in the private Core.
- Execution must be implemented behind a separate adapter and a separate authorization check.
- Never pass credentials, private FADM records, or sensitive payload data to this public workflow.

## Compatibility

This is contract version 1. Breaking changes require a new contract version. A consumer adopts an implementation by pinning its reviewed full commit SHA.
