import json, os, tempfile
from pathlib import Path
from uuid import uuid4
from typing import Any
from backend.config import DATABASE_DIR

def _path(filename: str) -> Path:
    path = (DATABASE_DIR / filename).resolve()
    if path.parent != DATABASE_DIR.resolve() or path.suffix != ".json": raise ValueError("Invalid JSON filename")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

def read_json(filename: str) -> list[dict[str, Any]]:
    path = _path(filename)
    if not path.exists() or not path.read_text(encoding="utf-8").strip(): return []
    try: data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError: return []
    return data if isinstance(data, list) else []

def write_json(filename: str, data: list[dict[str, Any]]) -> None:
    path = _path(filename)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.stem}-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False); handle.flush(); os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary): os.unlink(temporary)

def add_record(filename: str, record: dict[str, Any]) -> dict[str, Any]:
    record = {"id": record.get("id", str(uuid4())), **record}
    records = read_json(filename); records.append(record); write_json(filename, records); return record

def get_record_by_id(filename: str, record_id: str):
    return next((item for item in read_json(filename) if item.get("id") == record_id), None)

def update_record(filename: str, record_id: str, updates: dict[str, Any]):
    records = read_json(filename)
    for index, record in enumerate(records):
        if record.get("id") == record_id:
            records[index] = {**record, **updates, "id": record_id}
            write_json(filename, records)
            return records[index]
    return None

def delete_record(filename: str, record_id: str) -> bool:
    records = read_json(filename)
    remaining = [record for record in records if record.get("id") != record_id]
    if len(remaining) == len(records): return False
    write_json(filename, remaining)
    return True
