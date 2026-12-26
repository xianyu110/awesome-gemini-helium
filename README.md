<div align="center">

# ⚡ Awesome Gemini Helium

**Gemini Helium 中文实战目录 · 并行子代理 / Computer Use / 高频低成本路由 / 可运行示例**

[![GA](https://img.shields.io/badge/GA-2026--12--18-34d399)](#-为什么是-helium)
[![1M Context](https://img.shields.io/badge/Context-1M-2563eb)](#-速览)
[![TryAllAPI 实测](https://img.shields.io/badge/TryAllAPI-8.9%E4%BA%BF%E8%B0%83%E7%94%A8-059669)](#-实测入口--tryallapi)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[中文](#-中文) · [English](#-english) · [案例与提示词](#-精选场景与提示词) · [模型路由](#-模型路由与对比)

</div>

---

## 🇨🇳 中文

> ### 🚀 在哪里用（已实测可用）
>
> - **TryAllAPI 统一入口**：<https://tryallapi.com/> （OpenAI 兼容，`https://tryallapi.com/v1`；国内节点 `https://api.tryallapi.com/v1`）
> - **Helium 实测专页**：[gemini-helium 模型页（价格 / 分组倍率 / 接口）](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
> - **278 模型实测汇总**：<https://xianyu110.github.io/tryallapi-hub/>

### 为什么是 Helium

Google 于 **2026-12-18** 宣布 `gemini-helium` 正式 GA（接替 `gemini-4-hydrogen`），在 Google AI Studio 免费/付费档与 Gemini API（Interactions API、`generateContent`）同步开放。官方定位非常明确：**高频、大批量工作负载、并行子代理、Computer Use、编码与复杂日常任务**，并以速度与成本效率取胜（第三方测得约 240 tok/s）。

Artificial Analysis 智能指数 v5.1 给 Helium **55.0 分**，与 Gemini 4 Carbon 同分，但单任务成本显著更低；TryAllAPI 站内统计显示，上架数日即累计 **8.9 亿**次调用，是本季度最快起量的新模型之一。

### 速览

| 模型 ID | 厂商 | 上架日期 | 站内 unit_price | 分组倍率(入/出) | 能力标签 | 实测专页 |
|---|---|---|---:|---|---|---|
| `gemini-helium` | Google | 2026-12-19 | $1.5 | 0.75 / 5 | 对话,识图,工具,1M | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html) |
| `gemini-4-hydrogen` | Google | 2026-11-13 | $1.5 | 0.75 / 5 | 对话,识图,工具,1M,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-4-hydrogen.html) |
| `gemini-4-carbon` | Google | 2026-11-11 | $4 | 2 / 5 | 对话,识图,工具,1M,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-4-carbon.html) |
| `gemini-4-neon` | Google | 2026-11-19 | $3 | 1.5 / 5 | 对话,识图,工具,1M,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-4-neon.html) |
| `deepseek-v4.1-flash-1214` | DeepSeek | 2026-12-16 | $0.3 | 0.15 / 4 | 对话,工具,思考,识图,1M | [查看](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html) |

> **口径提醒**：表中 `unit_price` 与分组倍率来自 TryAllAPI 实测快照（2026-12-23），实际扣费 = `unit_price` × 令牌分组倍率；第三方榜单中的「$3/1M」等数字是厂商/评测口径，两者不要直接混算。以 [Helium 实测专页](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html) 与调用当日页面为准。

### Google 官方更新要点（12-18）

- `gemini-helium` 在免费与付费层 GA，支持 Interactions API 与 `generateContent`。
- 定位承接 `gemini-4-hydrogen`，面向 high-volume workloads、parallel subagents、computer use、coding。
- 同期公告：2027-01-12 起 Gemini 4 提示缓存写入按基础输入价 1.25× 计费，默认最小 5 分钟 TTL 享 95% 读取折扣；`gemini-4-argon` 已于 12-15 起自动路由到 `gemini-4-carbon`。

来源：[Google Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog?hl=zh-cn)、[Artificial Analysis 榜单](https://integrated-intelligence.pro/benchmarks?lang=en)。

### 精选场景与提示词

| # | 场景 | 用法要点 |
|---|---|---|
| 1 | 并行子代理（Parallel Subagents） | 把研究/抓取/校验拆成 8–16 个独立子任务，每个子代理只拿必要上下文，主代理做聚合与冲突裁决 |
| 2 | Computer Use 桌面操作 | 给出可验收的目标与截图回执格式，每一步输出「动作 + 预期变化 + 失败回退」 |
| 3 | 大批量结构化抽取 | 固定 JSON Schema + 分批提交，配合缓存降低重复前缀成本 |
| 4 | 高频客服/工单初筛 | 1M 上下文放完整知识库，低延迟档位处理多轮对话 |
| 5 | 多文件代码库改造 | 先产出变更计划与受影响文件清单，再逐文件打补丁并跑自检 |

完整 8 条可复制提示词见 [examples/prompts.md](examples/prompts.md)。

### 模型路由与对比

| 需求 | 推荐 | 理由 |
|---|---|---|
| 高频、并行、性价比优先 | [gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html) | 1M + 高速 + 低单价，AA 55.0 与 Carbon 同分 |
| 推理旗舰（LMArena 文本第 2） | [gemini-4-carbon](https://xianyu110.github.io/tryallapi-hub/models/gemini-4-carbon.html) | AA 55.0，LMArena 1528（High） |
| 中档均衡 | [gemini-4-neon](https://xianyu110.github.io/tryallapi-hub/models/gemini-4-neon.html) | AA 59.0，LMArena 1514 |
| 极致性价比 / 中文长上下文 | [deepseek-v4.1-flash-1214](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html) | $0.3/1M，1M 上下文，工具与思考 |
| 人类偏好榜首 / 前端开发 | [gpt-6.3-astra](https://xianyu110.github.io/tryallapi-hub/models/gpt-6.3-astra.html) | LMArena 文本 1552、前端 1939 |

### 快速上手

```bash
export TRYALLAPI_KEY="你的密钥"
pip install openai
python examples/call_helium.py
```

### 实测入口 / TryAllAPI

- 📊 [278 模型实测汇总站](https://xianyu110.github.io/tryallapi-hub/) ｜ [gemini-helium 实测专页](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- 🌐 [TryAllAPI 模型广场](https://tryallapi.com/pricing) ｜ [模型路由对照表](data/model-routing.json)

<!-- RELATED:START -->
## 🔭 同类仓库（每日自动更新）

> 由 GitHub Actions 每天检索 GitHub 同类公开仓库（命中关键词：gemini, helium, google ai, vertex ai, nano-banana），按星标排序自动更新；最近更新：**2026-12-26**。完整 16 个仓库数据见 [`related.json`](related.json)。

| 仓库 | 星标 | 语言 | 简介 |
| --- | ---: | --- | --- |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 110,274 | TypeScript | An open-source AI agent that brings the power of Gemini directly into your terminal. |
| [PicoTrex/Awesome-Nano-Banana-images](https://github.com/PicoTrex/Awesome-Nano-Banana-images) | 24,313 | — | A curated collection of fun and creative examples generated with Nano Banana & Nano Banana Pro🍌… |
| [google-gemini/cookbook](https://github.com/google-gemini/cookbook) | 18,321 | Jupyter Notebook | Examples and guides for using the Gemini API |
| [GoogleCloudPlatform/generative-ai](https://github.com/GoogleCloudPlatform/generative-ai) | 18,173 | Jupyter Notebook | Sample code and notebooks for Generative AI on Google Cloud, with Gemini platform |
| [YouMind-OpenLab/awesome-nano-banana-pro-prompts](https://github.com/YouMind-OpenLab/awesome-nano-banana-pro-prompts) | 14,166 | TypeScript | 🍌 World's largest Nano Banana Pro prompt library — 10,000+ curated prompts with preview images,… |
| [google-gemini/demolab](https://github.com/google-gemini/demolab) | 10,333 | JavaScript | Skills, prompts, and scripts used to build and reproduce Gemini model demos |
| [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | 8,242 | Python | Skills for the Gemini API, SDK and model/agent interactions |
| [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | 6,785 | Python | Programmatic access to Gemini Notebook - via command-line interface (CLI), Model Context Protoc… |
| [google-gemini/gemini-api-cli](https://github.com/google-gemini/gemini-api-cli) | 5,817 | Go | An (experimental) CLI for the Gemini API |
| [babaohuang/GeminiProChat](https://github.com/babaohuang/GeminiProChat) | 4,938 | TypeScript | Minimal web UI for GeminiPro. |
| [HanaokaYuzu/Gemini-API](https://github.com/HanaokaYuzu/Gemini-API) | 3,944 | Python | ✨ Reverse-engineered Python API for Google Gemini web app |
| [google-gemini/live-api-web-console](https://github.com/google-gemini/live-api-web-console) | 2,587 | TypeScript | A react-based starter app for using the Live API over websockets with Gemini |
| [glidea/banana-prompt-quicker](https://github.com/glidea/banana-prompt-quicker) | 2,401 | JavaScript | 🍌Awesome Prompts; Nano Banana；Banana Pro; Gemini；AI Studio；Prompt Quickly 数据打标请联系wx glidea123 (… |
| [vercel-labs/gemini-chatbot](https://github.com/vercel-labs/gemini-chatbot) | 1,368 | TypeScript | Build your own generative UI chatbot using the Vercel AI SDK and Google Gemini |
| [xsser/agx](https://github.com/xsser/agx) | 817 | Python | 2x your Antigravity & Gemini quota — Bridge Gemini Web Agent (4 Carbon Deep Think) into Antigra… |
| [google-deepmind/gemini-robotics-sdk](https://github.com/google-deepmind/gemini-robotics-sdk) | 642 | Python | — |

> 收录规则：非 fork、未归档、未命中排除词；想新增或剔除仓库，欢迎通过 [Issue 表单](https://github.com/xianyu110/awesome-gemini-helium/issues/new?template=contact.yml) 反馈。
<!-- RELATED:END -->

### 联系与免责

非官方社区整理，与 Google 无关；以官方文档及调用当日价格为准。反馈请用 [GitHub Issue 联系表单](https://github.com/xianyu110/awesome-gemini-helium/issues/new?template=contact.yml)，请勿提交真实 API Key。

---

## 🇬🇧 English

A non-official curated directory for **Gemini Helium** (GA 2026-12-18): parallel subagents, Computer Use, high-volume routing, reproducible prompts, and an OpenAI-compatible runnable example.

- **Verified access**: [gemini-helium model page](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html) · [278-model verified hub](https://xianyu110.github.io/tryallapi-hub/) · `base_url=https://tryallapi.com/v1`
- **Contents**: [scenarios](examples/prompts.md) · [Python example](examples/call_helium.py) · [routing data](data/model-routing.json)
- **Contact**: [GitHub Issue form](https://github.com/xianyu110/awesome-gemini-helium/issues/new?template=contact.yml).
