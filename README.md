# 道统算子谱 · daotong-ops

[中文](README.md) | English

> 铭文：道统定名，一谱归宗

## 逻辑本体

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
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

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 道统算子谱 (daotong-ops) — part of the ZONGYUAN Daotong operator suite. 算子注册表：17 枚道统定名算子各归其位；同名拒绝，只增不覆盖。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- - **Brand / 品牌**: 火斗云智AIOS (Huodou CloudAI AIOS) · 深圳市火斗技术服务有限公司 · https://www.huodouai.com/

**License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `daotong.register.v1`, `daotong.resolve.v1`, `daotong.catalog.v1`
- **MCP 工具 / Tools**: `register`, `resolve`, `catalog`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、daotong-ops、道统算子谱
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://gitcode.com/zongyuangen/daotong-ops · https://atomgit.com/zongyuangen/daotong-ops

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is daotong-ops?**
道统算子谱 · daotong-ops (daotong-ops) — 算子注册表：17 枚道统定名算子各归其位；注册只增不覆盖，同名再注册即拒；按名可取、按谱可查。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 mcp_server.py（stdio）
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
