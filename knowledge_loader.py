import json
from pathlib import Path


class KnowledgeLoader:

    def __init__(self, root: str = "knowledge"):

        self.root = Path(root)

    def load(self, relative_path: str):

        file = self.root / relative_path

        with open(file, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_all(self):

        data = {}

        for file in self.root.rglob("*.json"):

            key = file.relative_to(self.root).with_suffix("").as_posix()

            with open(file, "r", encoding="utf-8") as f:

                data[key] = json.load(f)

        return data