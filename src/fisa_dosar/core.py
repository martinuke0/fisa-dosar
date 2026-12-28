import json
from pathlib import Path


def load_config(explicit=None):
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    candidates.append(Path.cwd() / "config" / "default.json")
    candidates.append(Path(__file__).resolve().parents[2] / "config" / "default.json")
    for path in candidates:
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    raise SystemExit("Lipsește config/default.json")

def run(data, config):
    key = data.get("operator") or "other"
    name = data.get("operator_name") or config["operators"].get(key) or "distribuitorul"
    present = set(data.get("present") or [])
    items = []
    missing = []
    for item in config["items"]:
        label = item["label"].replace("{operator}", name)
        row = {"id": item["id"], "who": item["who"], "label": label, "have": item["id"] in present}
        items.append(row)
        if not row["have"]:
            missing.append(row)
    return {"operator": name, "have": len(items) - len(missing), "total": len(items), "missing": missing, "items": items}
