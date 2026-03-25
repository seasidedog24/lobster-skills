---
name: skill-logger
description: |
  记录一次 Skill 使用情况到日志文件。每次用完某个 Skill 后自动调用，追加一条使用记录。
  触发词："记录这次使用"、"记录用了 xxx"、"log skill"、"记录一下"。
  柳比歇夫法则：只记录不评判，先有数据再优化。
---

# Skill 使用日志记录

每次使用完某个 Skill 后，调用本 Skill 记录一条使用日志。日志追加到 `data/skill_usage.jsonl`。

## 日志文件位置

```
~/Documents/rode_bridge/data/skill_usage.jsonl
```

## 使用方式

**方式一：任务完成后自动触发**

龙虾在完成一次 Skill 调用后，自动追加记录。无需用户手动触发。

**方式二：用户手动触发**

```
记录这次使用：sentinel-intel，场景是查看今日舆情日报，满意度 4 分，来自飞书
```

**方式三：让 AI 引导填写**

直接说"记录一下"，逐项询问：
1. 用了哪个 Skill？
2. 使用场景是什么？
3. 满意度（1-5 分）？
4. 触发来源？（feishu/terminal/scheduled/wechat）
5. 备注（可选）？

## 工作流程

### Step 1：收集信息

- **skill**：Skill 名称（如 `sentinel-intel`、`web-access`、`content-scout`）
- **scene**：这次用它做了什么（一句话描述）
- **satisfaction**：满意度 1-5 分
- **source**：触发来源 — `feishu` / `terminal` / `scheduled` / `wechat`
- **note**：备注（可为空）

### Step 2：运行追加脚本

```bash
python3 ~/Documents/rode_bridge/scripts/log_skill_usage.py \
  --skill "sentinel-intel" \
  --scene "查看今日舆情日报" \
  --satisfaction 4 \
  --source feishu \
  --note ""
```

### Step 3：确认写入

```
已记录：sentinel-intel（满意度 4/5）
  场景：查看今日舆情日报
  来源：feishu
```

## 日志格式

每条记录是一行 JSON：

```json
{"date": "2026-03-25", "time": "14:30:00", "weekday": "周三", "week": "W13", "skill": "sentinel-intel", "scene": "查看今日舆情日报", "satisfaction": 4, "source": "feishu", "note": ""}
```
