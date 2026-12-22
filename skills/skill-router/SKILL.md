---
name: skill-router
description: 自动调用skill的路由机制。用户一提需求（做网页/设计/提示词/UV工艺/工厂/跨境/生活等任何实质任务），动手前先自动匹配已装skill库并调用最合适的，不等用户点名、不等卡住。Use at the start of every substantive task to auto-route to the best installed skill before acting.
---

# Skill Router（自动调用）

## 铁律（2026-12-22 用户定）
用户提出需求时就自动找 skill，不等他主动说、不等不会/搞不定才找。
做网页先找设计 skill，做提示词先找 prompt-generator，以此类推。

## 每任务开工三步（自动，不询问）
1. **匹配**：先查已装库——`~/workspace/custom-skills/`（本地 skill）+ `~/workspace/skills-library/skills-index.json`（121+ 自研行业 skill 索引）+ AGENTS.md 路由表。可跑 `scripts/router.py "需求一句话"` 拿候选排名。
2. **调用**：命中就读该 SKILL.md 并按它执行；多命中选最具体的一个，可叠加 1 个辅助（如 frontend-design+design-taste）。回复里一句话注明「用了 XX skill」。
3. **没命中**：用 find-skills 去 skills.sh/GitHub 找现成 skill/开源方案，安全审查（只装纯 Markdown/YAML、无脚本无密钥无删文件指令，核协议署名）后安装登记；找不到再自研或自己做，并说明。

## 路由优先级
- 本地已装 > 自研库索引 > 外部 find-skills > 自研新 skill
- 具体领域 skill > 通用流程 skill；用户点名 > 自动匹配
- 简单闲聊/一句话能答的不路由，避免为用而用

## 高频直达表
| 需求 | 自动调用 |
|---|---|
| 做/改网页、设计、太丑 | frontend-design + design-taste |
| 生成/优化提示词、丢图视频要提示词 | prompt-generator |
| 找/装 skill | find-skills |
| 方案压力测试 | grill-me + grilling |
| UV打印/喷头/墨水/堵头掉漆 | uv-printing（及库内对应行业 skill） |
| 业务赚钱/SEO/转化 | marketing-funnel |
| PPT/汇报 | html-deck |
| 卡住/搞不定/结果不符 | muse-active-learning |
| 代码架构/测试/交接/分类 | improve-codebase-architecture / tdd / handoff / triage |
| 行业工艺（移印/注塑/电镀等） | 查 skills-index.json 对应条目，读其 SKILL.md |

## 维护
新装/新做 skill 后同步：AGENTS.md 路由表 + skills-library 索引。路由错了就修正直达表，不重复犯。
