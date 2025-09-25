from __future__ import annotations

import json
import os
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable, List, Optional


DEFAULT_HISTORY_PATH = os.path.expanduser("~/.what2eat_history.json")


@dataclass
class EatRecord:
    name: str
    at: str  # ISO 时间字符串


def _load_raw(path: str) -> List[dict]:
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
    except Exception:
        # 文件损坏或不可读，返回空
        return []
    return []


def _save_raw(path: str, data: List[dict]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def read_history_names(path: Optional[str] = None, within_days: Optional[int] = None) -> List[str]:
    path = path or DEFAULT_HISTORY_PATH
    raw = _load_raw(path)
    if within_days is None:
        return [str(it.get("name", "")) for it in raw if it.get("name")]

    cutoff = datetime.utcnow() - timedelta(days=max(0, within_days))
    names: List[str] = []
    for it in raw:
        name = str(it.get("name", "")).strip()
        at = str(it.get("at", "")).strip()
        if not name or not at:
            continue
        try:
            ts = datetime.fromisoformat(at)
        except ValueError:
            continue
        if ts >= cutoff:
            names.append(name)
    return names


def append_history(name: str, path: Optional[str] = None) -> None:
    path = path or DEFAULT_HISTORY_PATH
    raw = _load_raw(path)
    raw.append({"name": name, "at": datetime.utcnow().isoformat(timespec="seconds")})
    _save_raw(path, raw)


def reset_history(path: Optional[str] = None) -> None:
    path = path or DEFAULT_HISTORY_PATH
    _save_raw(path, [])


