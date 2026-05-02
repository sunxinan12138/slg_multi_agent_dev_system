from pathlib import Path
from dataclasses import dataclass

CODE_EXTS = {".java", ".cs", ".shader", ".lua", ".proto", ".json", ".csv"}
IGNORE_DIRS = {".git", "Library", "Temp", "obj", "bin", "node_modules", "target", "build", ".venv"}

@dataclass
class CodeFile:
    path: str
    ext: str
    text: str

class GitScanner:
    def __init__(self, max_files: int = 500):
        self.max_files = max_files

    def scan(self, repo_path: str) -> list[CodeFile]:
        root = Path(repo_path)
        files: list[CodeFile] = []

        if not root.exists():
            return files

        for p in root.rglob("*"):
            if len(files) >= self.max_files:
                break

            if not p.is_file() or p.suffix.lower() not in CODE_EXTS:
                continue

            if any(part in IGNORE_DIRS for part in p.parts):
                continue

            try:
                text = p.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            files.append(CodeFile(
                path=str(p.relative_to(root)),
                ext=p.suffix.lower(),
                text=text[:20000]
            ))

        return files
