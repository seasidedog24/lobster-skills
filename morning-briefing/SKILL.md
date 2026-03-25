# Morning Briefing — 晨间简报

> 每日开工第一件事：自动汇总舆情、竞品动态、服务状态，一页纸交付。
> 触发词：早报、晨间简报、今天啥情况、morning briefing、日报、概况

## 执行流程

收到触发后，**依次**执行以下步骤，合并为一份简报交付：

### 1. 舆情哨兵摘要

```bash
# 读取今日 Sentinel 日报
cat ~/Documents/rode_bridge/data/sentinel/$(date +%Y-%m-%d)/report.md
# 如果今天还没跑，读昨天的
cat ~/Documents/rode_bridge/data/sentinel/$(date -v-1d +%Y-%m-%d)/report.md
```

提取：
- 新增条目数量
- 各平台命中分布
- 负面/风险词命中（如有）
- 值得关注的头条（前 5 条）

### 2. 竞品探子灵感

```bash
# 读取今日 Content Scout 报告
cat ~/Documents/rode_bridge/data/scout/$(date +%Y-%m-%d)/report.md
# 如果今天还没跑，读昨天的
cat ~/Documents/rode_bridge/data/scout/$(date -v-1d +%Y-%m-%d)/report.md
```

提取：
- 高分灵感内容（score ≥ 7）完整列出
- 各竞品活跃度概览
- 值得面壁借鉴的内容方向

### 3. 服务状态

```bash
# 快速健康检查
curl -sf http://localhost:3100/v1/models > /dev/null && echo "cursor-proxy: ✅" || echo "cursor-proxy: ❌"
curl -sf http://localhost:3456/targets > /dev/null && echo "CDP Proxy: ✅" || echo "CDP Proxy: ❌"
curl -sf http://localhost:3456/targets | python3 -c "import sys,json; tabs=json.load(sys.stdin); print(f'Chrome 标签页: {len(tabs)} 个')" 2>/dev/null
```

### 4. 输出格式

```markdown
# 🌅 晨间简报 — YYYY-MM-DD

## 舆情速览
- 新增 X 条（Twitter Y / B站 Z / 知乎 W / ...）
- ⚠️ 风险命中：（如有）
- 📌 头条：...

## 竞品灵感
- 🔥 高分内容：（列出 score ≥ 7 的）
- 💡 值得借鉴：...

## 系统状态
- cursor-proxy: ✅/❌
- CDP Proxy: ✅/❌
- Chrome 标签页: N 个

## 今日建议
（基于以上数据，给出 1-3 条可执行建议）
```

## 串联其他 Skill

此 skill 是**下游消费者**，依赖以下 skill 的产出：
- `sentinel-intel` → 提供舆情数据（每日 10:00 生成）
- `content-scout` → 提供竞品内容数据（每日 11:00 生成）

如果用户说"把简报推到飞书群"，调用 `feishu-toolkit` skill 发送。

## 调度建议

最佳触发时间：11:30 之后（等 Sentinel 和 Content Scout 都跑完）。
可以配置为 OpenClaw 心跳任务或 launchd 定时推送。
