import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import daotong_ops.core as core


def test_register_and_resolve():
    assert core.register("t1", lambda: 1)["ok"]
    assert core.resolve("t1") is not None
    assert not core.register("t1", lambda: 2)["ok"]  # 同名拒绝


def test_catalog_only_grows():
    import uuid
    n = len(core.catalog())
    core.register(f"t{uuid.uuid4().hex[:8]}", lambda: 0)
    assert len(core.catalog()) == n + 1
