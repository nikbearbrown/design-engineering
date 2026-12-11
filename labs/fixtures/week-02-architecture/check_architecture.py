"""Check touchpoint text files against a brand-architecture contract."""
import json
import sys
from pathlib import Path


def check(rules, text):
    problems = []
    lowered = text.lower()
    if rules["lead_name"].lower() not in lowered:
        problems.append(f"lead name '{rules['lead_name']}' missing")
    for old in rules["retired_names"]:
        if old.lower() in lowered:
            problems.append(f"retired name '{old}' still in use")
    for offering in rules["offerings"]:
        if offering["name"].lower() in lowered:
            if offering["must_include"].lower() not in lowered:
                problems.append(
                    f"'{offering['name']}' appears without "
                    f"'{offering['must_include']}' ({offering['relation']})"
                )
    return problems


def main(rules_path, folder):
    rules = json.loads(Path(rules_path).read_text())
    failures = 0
    for path in sorted(p for p in Path(folder).iterdir() if p.is_file()):
        problems = check(rules, path.read_text())
        print(f"{path.name}: {'ok' if not problems else '; '.join(problems)}")
        failures += bool(problems)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
