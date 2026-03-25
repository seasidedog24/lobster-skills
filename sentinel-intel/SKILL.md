# Sentinel Intelligence — 舆情情报分析

> 当用户询问舆情、品牌声量、竞品动态、公关风险时，优先使用 Sentinel 已有数据回答。
> 触发词：舆情、日报、监控、品牌声量、竞品、面壁、MiniCPM、负面、风险

## 数据源

### 日报（最快路径）

每日 10:00 自动生成，直接读取即可：

```bash
cat ~/Documents/rode_bridge/data/sentinel/$(date +%Y-%m-%d)/report.md
```

日报包含：任务成功率、新增条目数、失败平台、负面/风险词命中、全部新增条目摘要（含标题+URL）。

### 统计

```bash
cat ~/Documents/rode_bridge/data/sentinel/$(date +%Y-%m-%d)/stats.json
```

字段：`tasks_total/ok/fail`、`raw_items`、`filtered_non_today`（非当日）、`filtered_duplicate`（重复）、`new_items`（入库数）、`platform_failures`。

### 素材库（全量历史检索）

```bash
rg "搜索词" ~/Documents/rode_bridge/data/sentinel/repository.jsonl
```

每条记录核心字段：
- `title` / `description` / `content` — 内容
- `_source_platform` — 来源平台（twitter/bilibili/zhihu/xiaohongshu/reddit/jike/xueqiu）
- `_ingested_date` — 入库日期
- `_fingerprint` — MD5 去重指纹
- `_warn_flags` — 命中的风险关键词（数组，可能为空）
- `url` / `link` — 原始链接

### 历史日报

按日期目录组织：`~/Documents/rode_bridge/data/sentinel/YYYY-MM-DD/report.md`

## 监控范围

当前追踪的关键词组（配置文件 `data/sentinel/keywords.json`）：

| 分组 | 关键词 | 权重 |
|------|--------|------|
| 公司主体 | 面壁智能、ModelBest | 10 |
| 核心模型 | MiniCPM | 9 |
| 应用/硬件 | 面壁露卡、松果派 | 8 |
| 基础设施 | EdgeClaw、OpenBMB | 7 |
| 关键人物 | 李大海 面壁 | 6 |
| 赛道/概念 | 端侧大模型 | 5 |

覆盖平台：Twitter、B站、知乎、小红书、Reddit、即刻、雪球

## 典型用法

### "今天舆情怎么样"

1. 读取今日 `report.md`
2. 提取关键信息：新增数量、风险命中、平台失败
3. 列出重要新增条目（按权重排序）
4. 如有风险词命中，高亮报告

### "最近有没有面壁智能的负面"

1. 先查今日 `report.md` 的风险词命中区
2. 再搜 `repository.jsonl` 中 `_warn_flags` 非空的记录
3. 如需更深入，用 web-access 做实时搜索

### "帮我查XXX的竞品动态"

1. 如果关键词在监控范围内，检索 `repository.jsonl`
2. 如果不在，用 web-access 做实时联网调研
3. 综合分析后返回结果

### "添加一个新关键词"

编辑 `~/Documents/rode_bridge/data/sentinel/keywords.json`，在对应 `keyword_groups` 中加入新词。下次 Sentinel 运行自动生效。

## 运维操作

```bash
# 手动触发全量抓取（通常不需要，每日自动跑）
cd ~/Documents/rode_bridge && python3 scripts/sentinel-monitor.py --workers 2

# 只跑指定平台
python3 scripts/sentinel-monitor.py --platforms bilibili,zhihu --workers 2

# 连通性验证
python3 scripts/sentinel-monitor.py --verify

# 素材库统计
wc -l ~/Documents/rode_bridge/data/sentinel/repository.jsonl
```

## 注意

- Sentinel 使用 `opencli` + 本机 Chrome 登录态抓取，**不调用 LLM API**，零成本运行
- Chrome 必须保持打开且已登录目标平台
- 修改 `keywords.json` 后不需要重启，下次运行自动生效
- 优先读取已有数据，只有需要实时、更深入的信息时才用 web-access 联网
