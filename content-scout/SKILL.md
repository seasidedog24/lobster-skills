# Content Scout — 竞品品牌内容探子

> 监控竞品在小红书/B站/微博等平台发布的品牌内容，用 LLM 筛选有灵感价值的，推送到飞书群。
> 触发词：竞品、灵感、小红书、品牌内容、看看竞品、Kimi 发了什么、内容探子

## 快速使用

```bash
# 全量扫描所有竞品所有平台
cd ~/Documents/rode_bridge && python3 scripts/content-scout.py

# 只看 Kimi
python3 scripts/content-scout.py --competitor kimi

# 只看小红书
python3 scripts/content-scout.py --platforms xiaohongshu

# 深度模式：进入每条帖子详情页提取全文再分析
python3 scripts/content-scout.py --enrich

# 测试跑，不写入不推送
python3 scripts/content-scout.py --dry-run

# 自动搜索某竞品的社交媒体账号 URL
python3 scripts/content-scout.py --discover kimi
```

## 前置条件

1. **CDP Proxy 运行中** — `bash ~/.claude/skills/web-access/scripts/check-deps.sh`
2. **Chrome 已开启 remote debugging** — chrome://inspect/#remote-debugging → Allow
3. **cursor-proxy 运行中** — localhost:3100（LLM 分析用，launchd 自动管理）

## 竞品账号配置

配置文件：`~/Documents/rode_bridge/data/scout/sources.json`

目前追踪的竞品：Kimi、智谱、MiniMax、阶跃星辰、DeepSeek、零一万物
覆盖平台：小红书、B站、微博

**添加/修改竞品账号**：编辑 `sources.json` 的 `competitors[].accounts.平台.url`
**添加新竞品**：在 `competitors` 数组中新增条目
**禁用竞品/平台**：设置 `enabled: false`

## 数据位置

| 文件 | 说明 |
|------|------|
| `data/scout/sources.json` | 竞品账号配置 |
| `data/scout/repository.jsonl` | 全量抓取记录（含 LLM 分析结果） |
| `data/scout/seen_hashes.json` | 去重指纹索引 |
| `data/scout/YYYY-MM-DD/report.md` | 每日灵感日报 |
| `data/scout/YYYY-MM-DD/stats.json` | 每日统计 |

## 查看数据

```bash
# 今日灵感日报
cat ~/Documents/rode_bridge/data/scout/$(date +%Y-%m-%d)/report.md

# 今日统计
cat ~/Documents/rode_bridge/data/scout/$(date +%Y-%m-%d)/stats.json

# 搜索历史抓取
rg "关键词" ~/Documents/rode_bridge/data/scout/repository.jsonl

# 高价值灵感统计
jq 'select(.analysis.inspiration_score >= 4)' ~/Documents/rode_bridge/data/scout/repository.jsonl
```

## 与 Sentinel 的区别

| | Sentinel | Content Scout |
|---|---|---|
| 方向 | 别人怎么说**我们** | **竞品**在发什么 |
| 数据源 | 各平台搜索 "面壁智能" 等关键词 | 竞品官方账号页面 |
| 抓取方式 | opencli CLI | web-access CDP Proxy |
| 分析 | 无 LLM | LLM 灵感评分 |
| 输出 | 舆情日报 | 灵感日报 |

## 定时任务

launchd `com.jiuge.content-scout` 每日 11:00 自动运行。
安装：`cp scripts/com.jiuge.content-scout.plist ~/Library/LaunchAgents/ && launchctl load ~/Library/LaunchAgents/com.jiuge.content-scout.plist`

## 成本

- 抓取：¥0（web-access CDP，本机 Chrome）
- LLM 分析：cursor-proxy → Cursor auto 模型 token（免费额度内）
- 飞书推送：¥0
