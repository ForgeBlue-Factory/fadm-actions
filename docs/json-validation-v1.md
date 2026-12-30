# JSON Validation Workflow — Contract v1

## Purpose

Provide one small, reusable validation primitive without embedding FADM's private schemas or business rules in this public repository.

## Workflow

`.github/workflows/reusable-json-validation.yml`

Trigger: `workflow_call`.

### Inputs

| Input | Type | Required | Meaning |
|---|---|---:|---|
| `payload_json` | string | Yes | JSON text that must decode to a top-level object |
| `required_keys_json` | string | No | JSON array of non-empty strings naming required top-level keys; defaults to `[]` |

### Output

| Output | Meaning |
|---|---|
| `validation_status` | `passed` when valid; `failed` when validation fails |

### Validation rules

1. `payload_json` must be syntactically valid JSON.
2. The decoded top-level value must be an object.
3. `required_keys_json` must be a JSON array containing only non-empty strings.
4. Each required key must exist at the top level of the payload.
5. Payload values are never executed, evaluated as code, or written to files.
6. Payload content is not printed to logs.

The contract intentionally does not define FADM's internal payload schema. FADM Core retains ownership of private domain schemas and business policy.

## Example caller

```yaml
jobs:
  validate:
    uses: ForgeBlue-Factory/fadm-actions/.github/workflows/reusable-json-validation.yml@FULL_40_CHARACTER_COMMIT_SHA
    with:
      payload_json: '{"schema_version":"1","kind":"smoke-test"}'
      required_keys_json: '["schema_version","kind"]'
```

Replace the placeholder with the reviewed full commit SHA. Do not use a mutable branch name for production use. Do not pass secrets or sensitive payload data to this workflow.

## Compatibility

This is the initial v1 interface. Changes to required input names, types, or semantics require a compatibility review and a new contract version.
