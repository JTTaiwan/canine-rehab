"""檢查資料庫：(1) 每筆資料符合 JSON Schema (2) 所有交叉引用都指向存在的資料。
用法：python scripts/validate.py   （需要 pip install jsonschema）
"""
import json, re, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
FILES = {  # 資料檔 -> schema
    "sources.json": "source", "bones.json": "bone", "muscles.json": "muscle",
    "joints.json": "joint", "conditions.json": "condition",
    "palpation_points.json": "palpation", "gait_metrics.json": "gait_metric",
}
REF_RE = re.compile(r"^(bone|muscle|joint|condition|palpation|gait_metric|src)\.[a-z0-9_]+$")

schemas = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in (ROOT / "schema").glob("*.json")}
registry = Registry().with_resources(
    [(s["$id"], Resource.from_contents(s)) for s in schemas.values()])

errors, records = [], {}
for fname, kind in FILES.items():
    data = json.loads((ROOT / "data" / fname).read_text(encoding="utf-8"))
    v = Draft202012Validator(schemas[f"{kind}.schema.json"], registry=registry, format_checker=FormatChecker())
    for rec in data:
        rid = rec.get("id", "?")
        for e in v.iter_errors(rec):
            errors.append(f"[schema] {fname} {rid} {'/'.join(map(str, e.absolute_path))}: {e.message}")
        if rid in records:
            errors.append(f"[dup] id 重複：{rid}")
        records[rid] = rec

def walk(node, path, rid):
    """找出所有長得像 id 的字串，確認存在。"""
    if isinstance(node, dict):
        for k, val in node.items():
            if k != "id":
                walk(val, f"{path}/{k}", rid)
    elif isinstance(node, list):
        for i, val in enumerate(node):
            walk(val, f"{path}/{i}", rid)
    elif isinstance(node, str) and REF_RE.match(node) and node not in records:
        errors.append(f"[ref] {rid}{path} 指向不存在的 {node}")

for rid, rec in records.items():
    walk(rec, "", rid)

def check_landmark(rid, bone_id, key):
    bone = records.get(bone_id)
    if bone and key and key not in {l["key"] for l in bone.get("landmarks", [])}:
        errors.append(f"[landmark] {rid} 引用 {bone_id} 沒有的 landmark：{key}")

for rid, rec in records.items():
    for a in rec.get("origin", []) + rec.get("insertion", []):
        check_landmark(rid, a["bone"], a.get("landmark"))
    t = rec.get("target")
    if t and t["ref"].startswith("bone."):
        check_landmark(rid, t["ref"], t.get("landmark"))

counts = {}
for rid in records:
    counts[rid.split(".")[0]] = counts.get(rid.split(".")[0], 0) + 1
print("筆數：", counts)
if errors:
    print(f"發現 {len(errors)} 個問題：")
    print("\n".join(errors))
    sys.exit(1)
print("全部通過。")
