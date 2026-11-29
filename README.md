# 道统算子谱 · daotong-ops

> 铭文：道统定名，一谱归宗

## 逻辑本体

算子注册表：17 枚道统定名算子各归其位；注册只增不覆盖，同名再注册即拒；按名可取、按谱可查。

## 架构

```
src/daotong_ops/core.py   # 核心算子
mcp_server.py # MCP stdio 服务入口
tests/test_core.py
```

## 算子注册

- `daotong.register.v1`
- `daotong.resolve.v1`
- `daotong.catalog.v1`

## 用法

```
python3 mcp_server.py（stdio）
```
