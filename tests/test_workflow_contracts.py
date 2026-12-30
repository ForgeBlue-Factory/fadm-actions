"""Dependency-free contract tests for the reusable workflow validators.

The tests execute the exact embedded Python scripts from the workflow YAML,
rather than maintaining a second implementation of either validator.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def embedded_script(path: str) -> str:
    text = (ROOT / path).read_text(encoding="utf-8")
    marker = "python3 - <<'PY'"
    if marker not in text:
        raise AssertionError(f"Could not locate Python heredoc in {path}")
    start = text.index(marker) + len(marker)
    start = text.index("\n", start) + 1
    end = text.find("\n          PY", start)
    if end < 0:
        raise AssertionError(f"Could not locate Python heredoc terminator in {path}")
    lines = text[start:end].splitlines()
    script = "\n".join(line[10:] if line.startswith("          ") else line for line in lines) + "\n"
    if not script.strip():
        raise AssertionError(f"Embedded Python code was empty in {path}")
    return script
def run_validator(path: str, env_values: dict[str, str]) -> tuple[subprocess.CompletedProcess[str], dict[str, str]]:
    script = embedded_script(path)
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / "github-output.txt"
        env = os.environ.copy()
        env.update(env_values)
        env["GITHUB_OUTPUT"] = str(output)
        result = subprocess.run(
            [sys.executable, "-c", script],
            env=env,
            text=True,
            capture_output=True,
            check=False,
            timeout=5,
        )
        outputs = {}
        if output.exists():
            for line in output.read_text(encoding="utf-8").splitlines():
                key, value = line.split("=", 1)
                outputs[key] = value
        return result, outputs


class JsonValidationContractTests(unittest.TestCase):
    workflow = ".github/workflows/reusable-json-validation.yml"

    def test_accepts_object_with_required_keys(self):
        result, outputs = run_validator(
            self.workflow,
            {"PAYLOAD_JSON": '{"kind":"smoke","version":1}', "REQUIRED_KEYS_JSON": '["kind","version"]'},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(outputs, {"validation_status": "passed"})

    def test_rejects_malformed_json(self):
        result, outputs = run_validator(
            self.workflow, {"PAYLOAD_JSON": '{"kind":', "REQUIRED_KEYS_JSON": "[]"}
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("validation_status"), "failed")

    def test_rejects_non_standard_json_constants(self):
        for raw in ('{"value":NaN}', '{"value":Infinity}', '{"value":-Infinity}'):
            with self.subTest(raw=raw):
                result, outputs = run_validator(
                    self.workflow, {"PAYLOAD_JSON": raw, "REQUIRED_KEYS_JSON": "[]"}
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(outputs.get("validation_status"), "failed")

    def test_rejects_non_object_root(self):
        result, outputs = run_validator(
            self.workflow, {"PAYLOAD_JSON": "[]", "REQUIRED_KEYS_JSON": "[]"}
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("validation_status"), "failed")

    def test_rejects_missing_required_key(self):
        result, outputs = run_validator(
            self.workflow, {"PAYLOAD_JSON": '{"kind":"smoke"}', "REQUIRED_KEYS_JSON": '["version"]'}
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("validation_status"), "failed")

    def test_does_not_echo_untrusted_missing_key_text(self):
        injected = "::warning::untrusted-workflow-command"
        result, outputs = run_validator(
            self.workflow,
            {"PAYLOAD_JSON": '{"kind":"smoke"}', "REQUIRED_KEYS_JSON": json.dumps([injected])},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("validation_status"), "failed")
        self.assertNotIn(injected, result.stdout)

    def test_rejects_duplicate_required_keys(self):
        result, outputs = run_validator(
            self.workflow,
            {"PAYLOAD_JSON": '{"kind":"smoke"}', "REQUIRED_KEYS_JSON": '["kind","kind"]'},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("validation_status"), "failed")


class DryRunPlanContractTests(unittest.TestCase):
    workflow = ".github/workflows/reusable-dry-run-plan.yml"
    valid_plan = {
        "contract_version": "1",
        "plan_id": "test-plan-1",
        "mode": "dry_run",
        "steps": [
            {
                "step_id": "step-1",
                "operation": "repository.inspect",
                "risk_level": "low",
                "parameters": {"target": "synthetic"},
            }
        ],
    }

    def run_plan(self, raw: str):
        return run_validator(self.workflow, {"PLAN_JSON": raw})

    def test_accepts_valid_plan_and_returns_digest(self):
        result, outputs = self.run_plan(json.dumps(self.valid_plan))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(outputs.get("plan_status"), "validated")
        self.assertEqual(outputs.get("step_count"), "1")
        self.assertRegex(outputs.get("plan_sha256", ""), r"^[0-9a-f]{64}$")

    def test_rejects_malformed_json(self):
        result, outputs = self.run_plan('{"contract_version":')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_non_dry_run_mode(self):
        plan = dict(self.valid_plan, mode="execute")
        result, outputs = self.run_plan(json.dumps(plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_duplicate_step_ids(self):
        plan = dict(self.valid_plan)
        plan["steps"] = [self.valid_plan["steps"][0], dict(self.valid_plan["steps"][0])]
        result, outputs = self.run_plan(json.dumps(plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_duplicate_json_object_keys(self):
        raw = (
            '{"contract_version":"1","plan_id":"a","mode":"dry_run",'
            '"steps":[{"step_id":"x","step_id":"y","operation":"repository.inspect","risk_level":"low"}]}'
        )
        result, outputs = self.run_plan(raw)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_non_standard_json_constant(self):
        plan = dict(self.valid_plan)
        plan["steps"] = [dict(self.valid_plan["steps"][0], parameters={"value": float("nan")})]
        result, outputs = self.run_plan(json.dumps(plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_input_over_48000_bytes(self):
        plan = dict(self.valid_plan)
        plan["steps"] = [dict(self.valid_plan["steps"][0], parameters={"padding": "x" * 48000})]
        result, outputs = self.run_plan(json.dumps(plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")

    def test_rejects_nesting_over_32_levels(self):
        nested = {}
        cursor = nested
        for _ in range(34):
            cursor["next"] = {}
            cursor = cursor["next"]
        plan = dict(self.valid_plan)
        plan["steps"] = [dict(self.valid_plan["steps"][0], parameters=nested)]
        result, outputs = self.run_plan(json.dumps(plan))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(outputs.get("plan_status"), "failed")


class RepositoryContractTests(unittest.TestCase):
    def test_schema_is_valid_json(self):
        schema = json.loads((ROOT / "schemas/dry-run-plan-v1.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["mode"]["const"], "dry_run")
        self.assertEqual(schema["properties"]["contract_version"]["const"], "1")

    def test_public_workflows_do_not_grant_write_permissions(self):
        for path in (
            ".github/workflows/reusable-json-validation.yml",
            ".github/workflows/reusable-dry-run-plan.yml",
        ):
            content = (ROOT / path).read_text(encoding="utf-8")
            self.assertRegex(content, r"(?m)^\s+permissions:\s*\{\s*\}\s*$")


if __name__ == "__main__":
    unittest.main(verbosity=2)
