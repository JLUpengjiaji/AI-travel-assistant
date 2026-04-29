# 大模型 API 配置指南

## 概述

本项目默认使用大模型 API 生成旅行规划，支持多种主流大模型平台。

## 运行模式

### 1. AI 模式（默认）
- 使用真实大模型生成个性化行程
- 支持全球任意城市
- 需要配置 API Key

### 2. Mock 模式（仅测试）
- 使用本地数据模板
- 需显式配置 `LLM_PROVIDER=mock`
- 仅用于开发测试

### 3. 自动回退
- 大模型调用失败时自动使用本地模板
- 默认启用，可通过 `ENABLE_FALLBACK=false` 禁用

## 支持的平台

| 平台 | 提供商 | 配置标识 | 官网 |
|------|--------|----------|------|
| **通义千问** | 阿里云 | `qwen` | https://dashscope.aliyun.com/ |
| 文心一言 | 百度智能云 | `wenxin` | https://console.bce.baidu.com/qianfan/ |
| 豆包 | 字节火山引擎 | `doubao` | https://www.volcengine.com/product/doubao |
| OpenAI GPT | OpenAI | `openai` | https://openai.com/ |
| OpenAI 兼容 | 各类中转服务 | `openai-compatible` | - |
| Mock 模式 | 本地数据 | `mock` | - |

---

## 配置方式

所有配置都在 `backend/.env` 文件中进行。

### 1. 阿里灵积 - 通义千问配置（默认推荐）

**这是默认配置，新用户有免费额度，推荐优先使用。**

#### 步骤：
1. 访问 https://dashscope.aliyun.com/
2. 注册/登录阿里云账号
3. 开通灵积模型服务
4. 在控制台创建 API Key
5. 配置到 `.env` 文件

#### 配置示例：
```env
LLM_PROVIDER=qwen
QWEN_API_KEY=sk-你的API密钥
QWEN_MODEL=qwen-max
```

**特点：**
- 国内访问快，无需科学上网
- 新用户有免费额度
- 支持多种模型（qwen-max、qwen-plus、qwen-turbo）
- 中文能力强，适合旅行规划场景

---

### 2. Mock 模式（仅测试）

使用本地数据模板生成行程，无需任何 API Key，**仅用于开发测试**。

```env
LLM_PROVIDER=mock
```

**特点：**
- 无需 API Key，开箱即用
- 支持 5 个热门城市（北京、上海、成都、西安、杭州）
- 使用固定模板，不够灵活
- 适合开发测试和快速体验

---

### 3. OpenAI 配置

#### 步骤：
1. 访问 https://platform.openai.com/
2. 注册/登录账号
3. 创建 API Key
4. 配置到 `.env` 文件

#### 配置示例：
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

#### 常用模型：
| 模型 | 说明 |
|------|------|
| `gpt-4o-mini` | 最新版 GPT-4 轻量版，性价比高 |
| `gpt-4o` | 最新版 GPT-4，功能最强 |
| `gpt-4-turbo` | GPT-4 Turbo 版本 |
| `gpt-3.5-turbo` | GPT-3.5，便宜快速 |

---

### 3. OpenAI 兼容服务配置

适用于：
- OneAPI 等 API 聚合服务
- Azure OpenAI
- 其他兼容 OpenAI 格式的中转服务

#### 配置示例：
```env
LLM_PROVIDER=openai-compatible
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_API_BASE=https://your-api-endpoint.com/v1
OPENAI_MODEL=gpt-4
```

---

### 4. 阿里灵积 - 通义千问配置

#### 步骤：
1. 访问 https://dashscope.aliyun.com/
2. 注册/登录阿里云账号
3. 开通灵积模型服务
4. 创建 API Key

#### 配置示例：
```env
LLM_PROVIDER=qwen
QWEN_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
QWEN_MODEL=qwen-max
```

#### 常用模型：
| 模型 | 说明 |
|------|------|
| `qwen-max` | 通义千问旗舰版 |
| `qwen-plus` | 通义千问增强版 |
| `qwen-turbo` | 通义千问极速版 |

---

### 5. 百度文心一言配置

#### 步骤：
1. 访问 https://console.bce.baidu.com/qianfan/
2. 注册/登录百度账号
3. 开通千帆大模型平台
4. 创建应用，获取 API Key 和 Secret Key

#### 配置示例：
```env
LLM_PROVIDER=wenxin
WENXIN_API_KEY=xxxxxxxxxxxxxxxx
WENXIN_SECRET_KEY=xxxxxxxxxxxxxxxx
WENXIN_MODEL=ernie-3.5
```

#### 常用模型：
| 模型 | 配置值 | 说明 |
|------|--------|------|
| 文心一言 3.5 | `ernie-3.5` | 平衡性能和成本 |
| 文心一言 4.0 | `ernie-4.0` | 功能最强 |
| 文心一言 Turbo | `ernie-turbo` | 快速响应 |

---

### 6. 字节火山引擎 - 豆包配置

#### 步骤：
1. 访问 https://www.volcengine.com/product/doubao
2. 注册/登录火山引擎账号
3. 开通豆包大模型服务
4. 创建 API Key

#### 配置示例：
```env
LLM_PROVIDER=doubao
DOUBAO_API_KEY=xxxxxxxxxxxxxxxx
DOUBAO_MODEL=doubao-pro-32k
```

#### 常用模型：
| 模型 | 说明 |
|------|------|
| `doubao-pro-32k` | 豆包专业版（32K上下文） |
| `doubao-lite-32k` | 豆包轻量版（32K上下文） |

---

## 大模型参数配置

```env
# 生成温度 (0.0 - 1.0)
# 越低越稳定，越高越有创意
LLM_TEMPERATURE=0.7

# 最大输出 token 数
LLM_MAX_TOKENS=4000
```

---

## 不同平台对比

| 平台 | 优点 | 缺点 | 推荐指数 |
|------|------|------|----------|
| OpenAI | 模型最强、生态最完善 | 需科学上网、价格较高 | ⭐⭐⭐⭐ |
| 通义千问 | 国内访问快、中文能力强、新用户免费额度 | 模型能力略逊于 GPT-4 | ⭐⭐⭐⭐⭐ |
| 文心一言 | 国内访问快、中文能力强 | 配置稍复杂 | ⭐⭐⭐⭐ |
| 豆包 | 国内访问快、性价比高 | 生态相对较小 | ⭐⭐⭐⭐ |
| Mock 模式 | 无需 API Key、零成本 | 数据固定、不够灵活 | ⭐⭐⭐ |

---

## 获取 API Key 指南

### 阿里灵积（推荐，有免费额度）

1. 访问 https://dashscope.aliyun.com/
2. 点击"立即开通"
3. 登录阿里云账号（支持淘宝/支付宝账号）
4. 开通后，点击"管理控制台"
5. 左侧菜单选择"API-KEY 管理"
6. 点击"创建新的 API-KEY"
7. 复制生成的 API Key 到配置文件

**新用户福利：** 新开通用户通常有一定的免费额度。

---

## 测试配置是否成功

配置完成后，可以通过以下方式测试：

### 方式一：使用 API 测试

启动后端服务后，使用 curl 测试：

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/trips/plan" \
  -H "Content-Type: application/json" \
  -d '{
    "destination": "东京",
    "days": 3,
    "budget": 5000,
    "preferences": "美食,购物",
    "transportation": "飞机"
  }'
```

如果大模型配置成功，你会得到一个包含真实景点、餐厅的详细行程，而不是模板化的内容。

### 方式二：查看日志

启动后端服务时，查看控制台日志：

- **AI 模式**：会显示 `使用 AI 模式，将调用大模型生成行程`
- **Mock 模式**：会显示 `使用 Mock 模式，将使用本地数据模板生成行程`

---

## 大模型生成的 Prompt 结构

当使用 AI 模式时，系统会发送以下结构的 Prompt 给大模型：

### System Prompt
```
你是一位专业的旅行规划专家，拥有丰富的全球旅游知识和规划经验。

你的任务是根据用户的需求，生成一份详细、实用、个性化的旅行规划方案。

规划要求：
1. 行程安排要合理，考虑交通时间、景点开放时间、体力消耗等因素
2. 每天的活动要均衡，不要过于紧凑也不要过于松散
3. 要包含早餐、午餐、晚餐的用餐推荐
4. 要包含景点、交通、用餐、休息等完整的活动类型
5. 费用估算要合理，参考当地实际消费水平
6. 时间安排要具体，使用 24 小时制格式（如 09:00）

活动类型说明：
- attraction: 景点游览
- transportation: 交通出行
- dining: 用餐
- rest: 休息/回酒店

请严格按照指定的 JSON 格式返回结果，不要添加任何额外的解释。
```

### User Prompt
```
请为我规划一次旅行，具体需求如下：

【基本信息】
- 目的地：{destination}
- 游玩天数：{days} 天
- 预算：约 {budget} 元人民币
- 出行方式：{transportation}
- 出行喜好：{preferences}（如有）

【规划要求】
...（详细的规划要求和输出格式）
```

---

## 故障排除

### 问题 1：配置了 API Key 但还是使用 Mock 模式

**检查：**
1. 确认 `LLM_PROVIDER` 设置正确（不是 `mock`）
2. 确认 API Key 配置正确
3. 重启后端服务

### 问题 2：大模型调用失败

**常见原因：**
1. API Key 无效或已过期
2. 账户余额不足
3. 网络问题（OpenAI 需科学上网）
4. API 端点配置错误

**排查步骤：**
1. 检查 API Key 是否正确
2. 检查账户余额
3. 查看后端日志中的具体错误信息
4. 确认模型名称是否正确

### 问题 3：返回的 JSON 解析失败

**原因：** 大模型返回的内容不是严格的 JSON 格式

**解决方案：**
1. 系统会自动尝试清理格式（移除 ```json 标记等）
2. 如果持续失败，可以尝试调整 `LLM_TEMPERATURE` 为较低值（如 0.3）
3. 或者换一个更稳定的模型

---

## 最佳实践建议

### 选择合适的模型

- **开发测试**：使用 Mock 模式或 `gpt-3.5-turbo` / `qwen-turbo`
- **生产环境**：使用 `gpt-4o-mini` / `qwen-max` 等高质量模型
- **预算敏感**：选择各平台的轻量版或 Turbo 版

### 成本控制

1. **使用免费额度**：多数平台对新用户有免费额度
2. **选择合适模型**：轻量版模型价格通常只有旗舰版的 1/10
3. **设置合理参数**：`LLM_MAX_TOKENS` 不要设置过大

### 安全性

1. **不要提交 API Key 到代码仓库**：`.env` 文件已在 .gitignore 中
2. **定期轮换 API Key**：定期更换 Key 提高安全性
3. **设置使用限额**：在各平台控制台设置每日/每月限额

---

## 联系支持

如果在配置过程中遇到问题，请：
1. 查看后端控制台的错误日志
2. 确认 API Key 和配置是否正确
3. 检查对应平台的服务状态
