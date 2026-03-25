# 🦞 Lobster Skills

龙虾的 Agent Skills 集合 — 为 [OpenClaw](https://github.com/OpenBMB/EdgeClaw) / Cursor Agent 打造的实用技能包。

## Skills 清单

| Skill | 说明 | 适用场景 |
|-------|------|----------|
| [sentinel-intel](./sentinel-intel/) | 多平台舆情监控 + 智能日报 | 品牌声量、竞品动态、公关风险监控 |
| [content-scout](./content-scout/) | 竞品品牌内容探子 | 监控竞品社交媒体账号，LLM 筛选有灵感价值的内容 |
| [morning-briefing](./morning-briefing/) | 晨间简报生成 | 自动串联舆情 + 竞品数据，一页纸交付 |
| [feishu-toolkit](./feishu-toolkit/) | 飞书全能工具箱 | 飞书文档、多维表格、群聊消息操作 |
| [skill-logger](./skill-logger/) | Skill 使用日志记录 | 柳比歇夫法则：只记录不评判，先有数据再优化 |
| [skill-analyzer](./skill-analyzer/) | Skill 使用分析 | 频率排行、满意度趋势、未使用检测、自动化建议 |

## 快速安装

### 单个 Skill

```bash
# 克隆仓库
git clone https://github.com/seasidedog24/lobster-skills.git

# 复制需要的 skill 到你的 Agent skills 目录
cp -r lobster-skills/sentinel-intel ~/.cursor/skills/
# 或 OpenClaw 环境
cp -r lobster-skills/sentinel-intel ~/clawd/skills/
```

### 全部安装

```bash
git clone https://github.com/seasidedog24/lobster-skills.git
for skill in lobster-skills/*/; do
    [ -f "$skill/SKILL.md" ] && cp -r "$skill" ~/.cursor/skills/
done
```

## 依赖

- **Python 3.10+**（标准库即可，无额外 pip 依赖）
- **gh CLI**（用于 GitHub API 访问，`brew install gh`）
- **配套脚本**：部分 Skill 需要配套 Python 脚本，见各 Skill 目录内 `scripts/` 说明

### 可选依赖

| Skill | 额外依赖 |
|-------|----------|
| sentinel-intel | `opencli`（OpenClaw CLI）+ Chrome 登录态 |
| content-scout | CDP Proxy (web-access) + Chrome remote debugging |
| feishu-toolkit | 飞书开放平台 App ID/Secret |

## 设计理念

### 柳比歇夫 Skill 管理法

灵感来自 [空格 (zephyrwang6)](https://github.com/zephyrwang6/myskill) 的方法论：

1. **记录** — skill-logger 自动追踪每次使用，积累数据
2. **分析** — skill-analyzer 每周生成周报，发现趋势
3. **迭代** — 高频 Skill 自动化，低效 Skill 优化或淘汰
4. **复利** — 每一个 Skill 都是给未来存下的一笔利息

### Skill 串联

Skills 不是孤立的，它们形成价值链：

```
Sentinel (舆情) ──→ Morning Briefing ──→ 飞书群推送
Content Scout (竞品) ──→     ↑
                    skill-logger 记录每次调用
                    skill-analyzer 每周分析优化
```

## 许可证

MIT License

## 致谢

- [OpenClaw / EdgeClaw](https://github.com/OpenBMB/EdgeClaw) — Agent 运行时
- [zephyrwang6/myskill](https://github.com/zephyrwang6/myskill) — 柳比歇夫 Skill 管理法
- 面壁智能 (ModelBest) — 业务场景验证
