# AI 旅行规划助手 - API 接口测试示例

## 接口概览

| 方法 | 路径 | 描述 |
|------|------|------|
| POST | /api/v1/trips/plan | 创建旅行规划 |
| GET | /api/v1/trips | 获取历史行程列表（分页） |
| GET | /api/v1/trips/{id} | 获取行程详情 |
| DELETE | /api/v1/trips/{id} | 删除行程 |

---

## 1. 创建旅行规划

**请求示例：**

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/trips/plan" \
  -H "Content-Type: application/json" \
  -d '{
    "destination": "北京",
    "days": 3,
    "budget": 3000,
    "preferences": "历史古迹,美食",
    "transportation": "高铁"
  }'
```

**使用 PowerShell：**

```powershell
$body = @{
    destination = "北京"
    days = 3
    budget = 3000
    preferences = "历史古迹,美食"
    transportation = "高铁"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/trips/plan" -Method POST -ContentType "application/json" -Body $body
```

**请求参数说明：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| destination | string | 是 | 目的地，如：北京、上海、成都等 |
| days | integer | 是 | 游玩天数（1-30天） |
| budget | number | 是 | 预算金额（元） |
| preferences | string | 否 | 出行喜好，如：自然风光、历史古迹、美食、购物 |
| transportation | string | 是 | 出行方式：飞机、高铁、自驾、公交 |

**响应示例：**

```json
{
  "id": 1,
  "destination": "北京",
  "days": 3,
  "budget": 3000.0,
  "preferences": "历史古迹,美食",
  "transportation": "高铁",
  "total_cost": 2580.0,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00",
  "daily_itineraries": [
    {
      "id": 1,
      "trip_id": 1,
      "day_number": 1,
      "date": "第1天",
      "activities": [
        {
          "id": 1,
          "daily_itinerary_id": 1,
          "type": "dining",
          "title": "早餐",
          "description": "在酒店或附近享用早餐",
          "start_time": "08:00",
          "end_time": "08:30",
          "duration": "30分钟",
          "cost": 20.0,
          "order": 0
        },
        {
          "id": 2,
          "daily_itinerary_id": 1,
          "type": "attraction",
          "title": "故宫博物院",
          "description": "中国明清两代的皇家宫殿，世界文化遗产",
          "location": "东城区",
          "start_time": "09:00",
          "end_time": "11:30",
          "duration": "3小时",
          "cost": 60.0,
          "order": 1
        }
      ]
    }
  ]
}
```

---

## 2. 获取历史行程列表

**请求示例：**

```bash
curl "http://127.0.0.1:8000/api/v1/trips?page=1&page_size=10"
```

**使用 PowerShell：**

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/trips?page=1&page_size=10" -Method GET
```

**请求参数：**

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| page | integer | 否 | 1 | 页码 |
| page_size | integer | 否 | 10 | 每页数量（1-100） |

**响应示例：**

```json
{
  "total": 5,
  "page": 1,
  "page_size": 10,
  "trips": [
    {
      "id": 1,
      "destination": "北京",
      "days": 3,
      "budget": 3000.0,
      "total_cost": 2580.0,
      "transportation": "高铁",
      "created_at": "2024-01-15T10:30:00"
    },
    {
      "id": 2,
      "destination": "成都",
      "days": 5,
      "budget": 5000.0,
      "total_cost": 4200.0,
      "transportation": "飞机",
      "created_at": "2024-01-14T08:00:00"
    }
  ]
}
```

---

## 3. 获取行程详情

**请求示例：**

```bash
curl "http://127.0.0.1:8000/api/v1/trips/1"
```

**使用 PowerShell：**

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/trips/1" -Method GET
```

**路径参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | integer | 是 | 行程ID |

---

## 4. 删除行程

**请求示例：**

```bash
curl -X DELETE "http://127.0.0.1:8000/api/v1/trips/1"
```

**使用 PowerShell：**

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/trips/1" -Method DELETE
```

**响应示例：**

```json
{
  "success": true,
  "message": "旅行行程 ID=1 已成功删除"
}
```

---

## 支持的目的地

目前内置支持以下 8 个热门城市：

| 城市 | 主要景点 |
|------|----------|
| 北京 | 故宫、长城、天坛、颐和园、鸟巢、南锣鼓巷、798、恭王府 |
| 上海 | 外滩、东方明珠、豫园、迪士尼、南京路、田子坊、上海博物馆 |
| 成都 | 大熊猫基地、锦里、宽窄巷子、都江堰、青城山、武侯祠、杜甫草堂 |
| 西安 | 兵马俑、大雁塔、回民街、古城墙、钟楼、陕西历史博物馆、华清宫 |
| 杭州 | 西湖、灵隐寺、千岛湖、宋城、河坊街、雷峰塔 |
| 厦门 | 鼓浪屿、厦门大学、中山路、曾厝垵、南普陀寺、环岛路 |
| 三亚 | 亚龙湾、蜈支洲岛、天涯海角、南山、三亚湾、大东海 |
| 丽江 | 丽江古城、玉龙雪山、束河古镇、泸沽湖、虎跳峡、蓝月谷 |

> 输入其他城市时，系统会使用默认模板生成规划。

---

## 使用 Python requests 测试

```python
import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"

# 1. 创建旅行规划
response = requests.post(
    f"{BASE_URL}/trips/plan",
    json={
        "destination": "北京",
        "days": 3,
        "budget": 3000,
        "preferences": "历史古迹,美食",
        "transportation": "高铁"
    }
)
print("创建规划响应:", response.json())

# 2. 获取历史列表
response = requests.get(f"{BASE_URL}/trips", params={"page": 1, "page_size": 10})
print("历史列表:", response.json())

# 3. 获取详情（假设行程ID为1）
response = requests.get(f"{BASE_URL}/trips/1")
print("行程详情:", response.json())

# 4. 删除行程
response = requests.delete(f"{BASE_URL}/trips/1")
print("删除结果:", response.json())
```
