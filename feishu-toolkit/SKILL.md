# Feishu Toolkit — 飞书全能工具箱

> 当用户需要操作飞书文档、多维表格、群聊、云盘时使用。
> 触发词：飞书、多维表格、bitable、文档、wiki、群聊记录

## 多维表格 (Bitable)

### 通过 Python 脚本操作

```bash
# 同步数据到飞书多维表格
FEISHU_APP_ID='your_app_id' \
FEISHU_APP_SECRET='your_app_secret' \
FEISHU_APP_TOKEN='your_app_token' \
python3 scripts/sync_to_feishu.py
```

### 通过飞书 Open API 直接调用

```bash
# 获取 tenant_access_token
curl -s -X POST https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal/ \
  -H 'Content-Type: application/json' \
  -d '{"app_id":"YOUR_APP_ID","app_secret":"YOUR_APP_SECRET"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['tenant_access_token'])"

# 列出表格
curl -s https://open.feishu.cn/open-apis/bitable/v1/apps/APP_TOKEN/tables \
  -H "Authorization: Bearer $TOKEN"

# 查询记录
curl -s "https://open.feishu.cn/open-apis/bitable/v1/apps/APP_TOKEN/tables/TABLE_ID/records" \
  -H "Authorization: Bearer $TOKEN"
```

## 飞书文档 & Wiki

可通过飞书 Open API 读取文档内容和 Wiki 结构。

## 飞书群聊

可提取群聊消息历史（需 `im:message` 权限）。

## 配置

### 环境变量

在你的环境或 `.env` 中配置以下变量：

```bash
FEISHU_APP_ID=cli_xxxxx         # 飞书开放平台应用 ID
FEISHU_APP_SECRET=xxxxx         # 飞书开放平台应用 Secret
FEISHU_APP_TOKEN=xxxxx          # Bitable App Token
FEISHU_CHAT_ID=oc_xxxxx         # 目标群聊 ID（推送用）
```

### 所需权限

- `bitable:app` — 多维表格读写
- `im:message` — 消息读取
- `im:message:send` — 消息发送
- `contact:contact:readonly_as_app` — 通讯录读取

## 与其他能力的配合

- **舆情分析 → 飞书看板**：Sentinel 日报数据可写入飞书多维表格做可视化
- **联网调研 → 飞书文档**：web-access 调研结果可整理成飞书文档
- **简报推送 → 飞书群聊**：Morning Briefing 结果推送到指定群
