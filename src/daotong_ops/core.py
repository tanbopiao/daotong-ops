"""道统算子谱：注册表算子。"""
from __future__ import annotations
from typing import Any, Callable, Dict, List

_REGISTRY: Dict[str, Callable] = {}
_CATALOG: List[str] = []


def register(name: str, fn: Callable) -> Dict[str, Any]:
    """注册算子：同名拒绝，只增不覆盖。"""
    if name in _REGISTRY:
        return {"ok": False, "reason": "already_registered", "name": name}
    _REGISTRY[name] = fn
    _CATALOG.append(name)
    return {"ok": True, "name": name, "total": len(_CATALOG)}


def resolve(name: str) -> Callable | None:
    return _REGISTRY.get(name)


def catalog() -> List[str]:
    return list(_CATALOG)


DISPATCH = {"register": register, "resolve": lambda name: bool(resolve(name)), "catalog": catalog}
TOOLS_META = {
    "register": {"desc": "注册算子（同名拒绝）", "schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
    "resolve": {"desc": "按名取算子", "schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
    "catalog": {"desc": "查算子谱目录", "schema": {"type": "object", "properties": {}}},
}
