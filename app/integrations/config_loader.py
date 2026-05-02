import csv
import json
from pathlib import Path
from typing import Any

class ConfigLoader:
    def auto_load(self, repo_path: str, config_paths: list[str] | None = None) -> dict[str, Any]:
        root = Path(repo_path)
        paths = [Path(p) for p in (config_paths or [])]

        if not paths and root.exists():
            paths = list(root.rglob("*.csv")) + list(root.rglob("*.json"))

        data: dict[str, Any] = {}

        for p in paths:
            full = p if p.is_absolute() else (root / p)

            if not full.exists():
                continue

            try:
                if full.suffix.lower() == ".csv":
                    with full.open("r", encoding="utf-8", errors="ignore") as f:
                        key = str(full.relative_to(root) if root in full.parents else full)
                        data[key] = list(csv.DictReader(f))

                elif full.suffix.lower() == ".json":
                    key = str(full.relative_to(root) if root in full.parents else full)
                    data[key] = json.loads(full.read_text(encoding="utf-8"))

            except Exception as e:
                data[str(full)] = {"_error": str(e)}

        return data
