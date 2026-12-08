# Daotong Ops (道统算子谱)

[中文](README.md) | English

> Motto: the Dao tradition names the operators; one catalog gathers them all.

## Logical ontology

Operator registry: 17 Dao-tradition-named operators, each in its place; registration is append-only — a duplicate name is rejected on re-registration; fetch by name, query by catalog.

## Architecture

```
src/daotong_ops/core.py   # core operators
mcp_server.py # MCP stdio server entry
tests/test_core.py
```

## Operator registration

- `daotong.register.v1`
- `daotong.resolve.v1`
- `daotong.catalog.v1`

## Usage

```
python3 mcp_server.py (stdio)
```

---

<!-- daotong-oss -->
## Open Source

**English**: Daotong Ops (道统算子谱) — part of the ZONGYUAN Daotong operator suite. Operator registry: 17 Dao-tradition-named operators, each in its place; duplicate names rejected, append-only. Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- **License**: MIT
- **Quick Start**: `python3 mcp_server.py` (MCP stdio: initialize → tools/list → tools/call, zero external dependencies)
- **Operators**: `daotong.register.v1`, `daotong.resolve.v1`, `daotong.catalog.v1`
- **MCP Tools**: `register`, `resolve`, `catalog`
- **Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、daotong-ops、道统算子谱
- **Catalog**: https://www.huodouai.com/daotong/ ｜ [Machine-readable catalog](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent entry](https://www.huodouai.com/daotong/llms.txt)
- **Repos**: https://gitcode.com/zongyuangen/daotong-ops · https://atomgit.com/zongyuangen/daotong-ops

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope works page</a></p>
<!-- PORTAL:END -->
