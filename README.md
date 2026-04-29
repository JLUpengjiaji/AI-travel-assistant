# AI 旅行规划助手

一款基于 AI 智能算法的旅行规划小工具，用户只需输入目的地、游玩天数、预算、喜好和出行方式，即可自动生成完整的每日旅行方案。

## 项目简介

- **前端技术栈**: React 18 + TypeScript + Vite + Ant Design
- **后端技术栈**: FastAPI + SQLAlchemy
- **数据库**: SQLite
- **接口规范**: RESTful API

## 功能特性

### 核心功能
- ✅ **智能行程生成**: 根据用户输入（目的地、天数、预算、喜好、出行方式）自动生成每日行程安排
- ✅ **景点推荐**: 包含热门景点、交通建议、用餐推荐
- ✅ **费用预估**: 自动计算每项活动的费用，给出总预算参考
- ✅ **时间规划**: 精确到小时的时间安排，包含活动持续时间

### 数据管理
- ✅ **保存行程**: 生成的行程自动保存到数据库
- ✅ **历史记录**: 查看所有创建过的旅行计划
- ✅ **行程详情**: 查看完整的每日行程安排
- ✅ **删除行程**: 支持删除不需要的历史记录

### 智能规划
- 🎯 支持 8 个热门城市：北京、上海、成都、西安、杭州、厦门、三亚、丽江
- 📊 根据用户喜好（自然风光/历史古迹/美食/购物）智能排序景点
- 🚗 支持多种出行方式：飞机、高铁、自驾、公交
- 💡 包含景点简介、注意事项、交通建议等实用信息

## 项目目录结构

```
AI-travel-assistant/
├── backend/                    # 后端 FastAPI 项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI 应用入口
│   │   ├── config.py          # 配置文件
│   │   ├── database.py        # 数据库连接配置
│   │   ├── models/            # 数据模型
│   │   │   ├── __init__.py
│   │   │   └── trip.py        # 行程相关数据表
│   │   ├── schemas/           # Pydantic 数据模型
│   │   │   ├── __init__.py
│   │   │   └── trip.py        # API 请求/响应模型
│   │   ├── routers/           # API 路由
│   │   │   ├── __init__.py
│   │   │   └── trips.py       # 行程相关接口
│   │   └── services/          # 业务逻辑
│   │       ├── __init__.py
│   │       └── ai_planner.py  # AI 旅行规划算法
│   ├── .env                   # 环境变量
│   └── requirements.txt       # Python 依赖
│
├── frontend/                   # 前端 React 项目
│   ├── src/
│   │   ├── main.tsx           # 应用入口
│   │   ├── App.tsx            # 主应用组件
│   │   ├── index.css          # 全局样式
│   │   ├── types/             # TypeScript 类型定义
│   │   │   └── index.ts
│   │   ├── services/          # API 服务
│   │   │   └── api.ts
│   │   └── pages/             # 页面组件
│   │       ├── PlanPage.tsx   # 创建行程页面
│   │       ├── HistoryPage.tsx# 历史记录页面
│   │       └── DetailPage.tsx # 行程详情页面
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   ├── tsconfig.node.json
│   └── vite.config.ts
│
├── start-backend.bat          # 后端启动脚本（Windows）
├── start-frontend.bat         # 前端启动脚本（Windows）
├── api-examples.md            # API 接口测试示例
└── README.md
```

## 数据库设计

### 数据表结构

#### 1. trips 表（旅行行程表）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| destination | VARCHAR(100) | 目的地 |
| days | INTEGER | 游玩天数 |
| budget | FLOAT | 预算金额 |
| preferences | TEXT | 出行喜好 |
| transportation | VARCHAR(50) | 出行方式 |
| total_cost | FLOAT | 预估总费用 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

#### 2. daily_itineraries 表（每日行程表）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| trip_id | INTEGER | 外键，关联 trips 表 |
| day_number | INTEGER | 第几天 |
| date | VARCHAR(50) | 日期描述 |

#### 3. activities 表（活动明细表）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| daily_itinerary_id | INTEGER | 外键，关联 daily_itineraries 表 |
| type | VARCHAR(50) | 活动类型（attraction/transportation/dining/rest） |
| title | VARCHAR(200) | 活动标题 |
| description | TEXT | 活动描述 |
| location | VARCHAR(200) | 地点 |
| start_time | VARCHAR(20) | 开始时间 |
| end_time | VARCHAR(20) | 结束时间 |
| duration | VARCHAR(50) | 持续时间 |
| cost | FLOAT | 活动费用 |
| notes | TEXT | 备注 |
| transportation | VARCHAR(100) | 交通方式 |
| transport_cost | FLOAT | 交通费用 |
| order | INTEGER | 活动顺序 |

### 关系图

```
trips (1) ----< daily_itineraries (N) ----< activities (N)
  |                  |                         |
  +-- id             +-- id                    +-- id
  +-- destination    +-- trip_id (FK)          +-- daily_itinerary_id (FK)
  +-- days           +-- day_number            +-- type
  +-- budget         +-- date                  +-- title
  +-- preferences                              +-- ...
  +-- transportation
  +-- total_cost
  +-- created_at
  +-- updated_at
```

## 环境要求

### 后端
- Python 3.8+
- pip

### 前端
- Node.js 16+
- npm

## 快速开始

### 方式一：使用启动脚本（Windows）

#### 1. 启动后端服务

双击运行 `start-backend.bat` 文件，或在命令行中执行：

```bash
start-backend.bat
```

脚本会自动：
- 创建 Python 虚拟环境
- 安装依赖
- 启动 FastAPI 服务

后端服务地址：http://127.0.0.1:8000

API 文档地址：http://127.0.0.1:8000/docs

#### 2. 启动前端服务

新建一个命令行窗口，双击运行 `start-frontend.bat` 文件，或执行：

```bash
start-frontend.bat
```

脚本会自动：
- 检查 Node.js
- 安装 npm 依赖
- 启动 Vite 开发服务器

前端地址：http://localhost:3000

---

### 方式二：手动启动

#### 后端启动步骤

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate.bat
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 前端启动步骤

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

## API 接口说明

### 接口概览

| 方法 | 路径 | 描述 |
|------|------|------|
| POST | /api/v1/trips/plan | 创建旅行规划 |
| GET | /api/v1/trips | 获取历史行程列表（分页） |
| GET | /api/v1/trips/{id} | 获取行程详情 |
| DELETE | /api/v1/trips/{id} | 删除行程 |

### 详细接口示例

详见 `api-examples.md` 文件，包含完整的 curl、PowerShell、Python requests 示例。

### 使用 Swagger UI 测试

启动后端服务后，访问 http://127.0.0.1:8000/docs 即可使用交互式 API 文档进行测试。

## 核心代码说明

### 后端核心模块

#### 1. 数据库模型 (`backend/app/models/trip.py`)

定义了三个核心数据表：
- `Trip`: 旅行行程主表
- `DailyItinerary`: 每日行程表
- `Activity`: 活动明细表

使用 SQLAlchemy ORM，支持级联删除。

#### 2. AI 规划算法 (`backend/app/services/ai_planner.py`)

核心功能：
- `get_destination_data()`: 根据目的地获取对应数据
- `generate_travel_plan()`: 根据用户输入生成智能行程
- `calculate_total_cost()`: 计算总费用

算法特点：
- 支持 8 个内置热门城市数据
- 根据用户喜好智能排序景点
- 自动分配每日活动时间
- 包含景点、交通、用餐、休息完整流程

#### 3. API 路由 (`backend/app/routers/trips.py`)

实现了完整的 CRUD 接口：
- `POST /trips/plan`: 创建行程（核心接口）
- `GET /trips`: 分页查询历史记录
- `GET /trips/{id}`: 查询单个行程详情
- `DELETE /trips/{id}`: 删除行程

### 前端核心模块

#### 1. 类型定义 (`frontend/src/types/index.ts`)

定义了完整的 TypeScript 类型，与后端模型对应。

#### 2. API 服务 (`frontend/src/services/api.ts`)

封装了 axios 调用，提供：
- `createPlan()`: 创建行程规划
- `getTrips()`: 获取历史列表
- `getTripById()`: 获取行程详情
- `deleteTrip()`: 删除行程

#### 3. 页面组件

**PlanPage.tsx** (创建行程页面)
- 表单输入：目的地、天数、预算、喜好、出行方式
- 提交后调用后端 AI 规划接口
- 展示生成的每日行程安排（Timeline 组件）

**HistoryPage.tsx** (历史记录页面)
- 列表展示所有历史行程
- 支持分页
- 可删除行程（带确认弹窗）
- 可跳转查看详情

**DetailPage.tsx** (行程详情页面)
- 展示完整行程信息
- 按天展示行程安排
- 显示费用统计
- 支持删除操作

## 支持的目的地

| 城市 | 主要景点 |
|------|----------|
| 北京 | 故宫博物院、八达岭长城、天坛公园、颐和园、鸟巢、南锣鼓巷、798艺术区、恭王府 |
| 上海 | 外滩、东方明珠、豫园、迪士尼乐园、南京路步行街、田子坊、上海博物馆 |
| 成都 | 大熊猫繁育研究基地、锦里古街、宽窄巷子、都江堰、青城山、武侯祠、杜甫草堂 |
| 西安 | 兵马俑、大雁塔、回民街、古城墙、钟楼鼓楼、陕西历史博物馆、华清宫 |
| 杭州 | 西湖、灵隐寺、千岛湖、宋城、河坊街、雷峰塔 |
| 厦门 | 鼓浪屿、厦门大学、中山路步行街、曾厝垵、南普陀寺、环岛路 |
| 三亚 | 亚龙湾、蜈支洲岛、天涯海角、南山文化旅游区、三亚湾、大东海 |
| 丽江 | 丽江古城、玉龙雪山、束河古镇、泸沽湖、虎跳峡、蓝月谷 |

输入其他城市时，系统会使用默认模板生成规划。

## 技术栈详解

### 后端技术

| 技术 | 版本 | 用途 |
|------|------|------|
| FastAPI | 0.109.0 | Web 框架 |
| Uvicorn | 0.27.0 | ASGI 服务器 |
| SQLAlchemy | 2.0.25 | ORM 框架 |
| Pydantic | 2.5.3 | 数据验证 |
| Pydantic Settings | 2.1.0 | 配置管理 |
| SQLite | - | 关系型数据库 |

### 前端技术

| 技术 | 版本 | 用途 |
|------|------|------|
| React | 18.2.0 | UI 框架 |
| TypeScript | 5.3.0 | 类型系统 |
| Vite | 5.0.0 | 构建工具 |
| React Router | 6.21.0 | 路由管理 |
| Axios | 1.6.0 | HTTP 客户端 |
| Ant Design | 5.12.0 | UI 组件库 |
| @ant-design/icons | 5.2.6 | 图标库 |

## 常见问题

### Q1: 后端启动失败，提示找不到 Python？
A: 请确保已安装 Python 3.8+ 并添加到系统环境变量中。

### Q2: 前端启动失败，提示找不到 Node.js？
A: 请确保已安装 Node.js 16+ 并添加到系统环境变量中。

### Q3: 前后端跨域问题？
A: 前端 Vite 已配置代理，`/api` 路径会自动转发到 `http://127.0.0.1:8000`。同时后端 CORS 配置已允许前端地址。

### Q4: 数据库文件在哪里？
A: SQLite 数据库文件 `travel_planner.db` 会在后端启动时自动创建在 `backend/` 目录下。

### Q5: 如何开启 AI 模式？
A: 
1. 获取大模型 API Key（推荐使用阿里灵积，有免费额度）
2. 编辑 `backend/.env` 文件，修改 `LLM_PROVIDER` 为对应的平台标识（如 `qwen`）
3. 配置对应的 API Key
4. 重启后端服务

详细配置指南请查看：[LLM_CONFIG.md](./LLM_CONFIG.md)

### Q6: 如何判断当前使用的是哪种模式？
A: 启动后端服务时，查看控制台日志：
- **AI 模式**：显示 `使用 AI 模式，将调用大模型生成行程`
- **Mock 模式**：显示 `使用 Mock 模式，将使用本地数据模板生成行程`

### Q7: 大模型调用失败怎么办？
A: 
1. 检查 API Key 是否正确
2. 检查账户余额是否充足
3. 查看后端日志中的具体错误信息
4. 确认网络连接（OpenAI 需要科学上网）
5. 如果持续失败，可以暂时使用 Mock 模式

### Q8: 支持哪些大模型平台？
A: 目前支持：
- OpenAI GPT（`openai`）
- 阿里灵积 - 通义千问（`qwen`）
- 百度文心一言（`wenxin`）
- 字节豆包（`doubao`）
- OpenAI 兼容服务（`openai-compatible`）

### Q9: 如何修改支持的城市数据（Mock 模式）？
A: 编辑 `backend/app/services/ai_planner.py` 文件中的 `MOCK_DESTINATION_DATA` 字典，添加或修改城市数据。

## 后续扩展建议

1. **用户认证**: 添加用户登录注册功能，实现多用户数据隔离
2. **行程分享**: 支持生成分享链接或导出 PDF
3. **实时天气**: 集成天气 API，根据天气调整行程
4. **地图集成**: 接入高德/百度地图 API，展示景点位置和路线
5. **移动端适配**: 优化移动端显示效果
6. **收藏功能**: 收藏喜欢的行程
7. **数据统计**: 添加行程数据统计和可视化图表
8. **行程编辑**: 允许用户手动调整生成的行程

## 许可证

MIT License

## 联系方式

如有问题或建议，欢迎提交 Issue。
