---
name: skill-analyzer
description: |
  分析 Skill 使用日志，输出频率排行、满意度趋势、未使用 Skill 清单。
  触发词："分析 Skill 使用情况"、"Skill 周报"、"哪些 Skill 用得多"、"看看 Skill 数据"。
  集成到暮哨周日 18:30 自动运行一次。
---

# Skill 使用分析

读取 `data/skill_usage.jsonl`，分析 Skill 使用情况，输出周报。

## 日志文件位置

```
~/Documents/rode_bridge/data/skill_usage.jsonl
```

## 使用方式

```
分析 Skill 使用情况
```

默认分析最近 7 天。指定时间范围：

```
分析过去两周的 Skill 数据
```

## 工作流程

### Step 1：运行分析脚本

```bash
# 终端可读格式
python3 ~/Documents/rode_bridge/scripts/analyze_skill_usage.py --days 7

# Markdown 格式（供飞书推送）
python3 ~/Documents/rode_bridge/scripts/analyze_skill_usage.py --days 7 --md

# 两周范围（含未使用 Skill 检测）
python3 ~/Documents/rode_bridge/scripts/analyze_skill_usage.py --days 14 --md
```

### Step 2：整理报告

脚本输出的分析包含：

- **使用频率排行** — 哪些 Skill 最常用
- **满意度偏低** — 哪些 Skill 需要优化
- **高频 Skill** — 达到自动化阈值的 Skill
- **未使用 Skill** — 已安装但 N 天内零调用（仅 --days >= 14 时输出）
- **建议** — 基于数据的改进建议

### Step 3：推送或归档

- 周日暮哨自动运行 `--days 7 --md`，结果附在巡逻报告末尾推飞书
- 用户手动触发时，在终端直接展示

## 分析维度

| 维度 | 说明 |
|------|------|
| 频率 | 各 Skill 使用次数排行 |
| 满意度 | 平均分 + 低分预警（< 3.5） |
| 来源 | feishu / terminal / scheduled / wechat 分布 |
| 未使用 | 安装了但 14+ 天没用过的 Skill |
| 自动化候选 | 使用次数 >= 5 的高频 Skill |
