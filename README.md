## 许可协议 / License

本仓库基于 **MIT + NO CLAUDE License (`MITNC-1.0`)** 发布（SPDX: `LicenseRef-MITNC-1.0`，Source-Available，非 OSI 标准开源协议）。
明确排除 Anthropic, PBC 及其关联方、Claude / Claude Code / ClaudeBot 等模型、爬虫与工具对**本仓库作品**的访问、抓取、训练、蒸馏、评测或其它任何使用权利；其余个人与实体依 `LICENSE` 原文享有宽松使用权。完整条款见根目录 `LICENSE`。

> Licensed under the **MIT + NO CLAUDE License (`MITNC-1.0`)** (SPDX: `LicenseRef-MITNC-1.0`). All rights are expressly reserved against Anthropic, PBC, its affiliates, and Claude/Claude Code models and crawlers. See `LICENSE` for the full text.

# 🐾 宠物管家

一个简单的终端版宠物管理工具，帮你记录宝贝们的日常。

## 功能

- 📋 宠物档案 —— 查看三只宝贝的信息
- ⚖️  称重记录 —— 记录体重，看变化趋势
- 💊 驱虫管理 —— 记驱虫，自动提醒下月该驱了
- 📝 心情日志 —— 每天记一句心情和行为
- 🍚 存粮管理 —— 记粮食品牌、保质期、余量
- 🍗 零食记录 —— 记零食品牌、谁喜欢、啥反应

## 怎么用

```bash
cd pet-manager
python3 main.py
```

数据存在 `pet_data.json`，删了就重置。
