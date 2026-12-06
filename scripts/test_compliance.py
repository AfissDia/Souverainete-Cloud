import json
import subprocess
from pathlib import Path

root = Path("policy-as-code")
tests = root / "tests"

tests.mkdir(parents=True, exist_ok=True)

baseline = json.loads(
    (root / "configs/conforme.json").read_text()
)

scenarios = [
    ("conforme", {}, None),
    ("provider", {"provider": "unknown"}, "POL-001"),
    ("classification", {"classification": ""}, "POL-002"),
    ("sovereignty", {"provider": "aws",
                     "region": "eu-west-3"}, "POL-003"),
    ("region", {"region": "us-east-1"}, "POL-004"),
    ("encryption", {"encrypted": False}, "POL-005"),
    ("public", {"public_access": True}, "POL-006"),
    ("mfa", {"admin_mfa": False}, "POL-007"),
    ("logging", {"logging": False}, "POL-008"),
    ("backup", {"backup": False}, "POL-009"),
    ("transfer", {"transfer_reviewed": False}, "POL-010")
]

passed = 0

for name, changes, expected in scenarios:

    config = baseline.copy()
    config.update(changes)

    path = tests / f"{name}.json"
    path.write_text(json.dumps(config, indent=2))

    result = subprocess.run(
        [
            "conftest", "test", str(path),
            "--policy", str(root / "policies")
        ],
        capture_output=True,
        text=True
    )

    if expected is None:
        success = result.returncode == 0
    else:
        success = (
            result.returncode == 1
            and expected in result.stdout
        )

    print(f"[{'OK' if success else 'FAIL'}] "
          f"{name:<16} {expected or 'PASS attendu'}")

    if success:
        passed += 1
    else:
        print(result.stdout)
        print(result.stderr)

print(f"\nTests réussis : {passed}/{len(scenarios)}")

raise SystemExit(0 if passed == len(scenarios) else 1)
