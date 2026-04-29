from typing import List, Dict, Any, Optional
from app.schemas.trip import (
    TripPlanRequest,
    DailyItineraryCreate,
    ActivityCreate,
)
from app.services.llm_service import get_llm_client, MockLLMClient
from app.config import settings
import logging

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """你是一位专业的旅行规划专家，拥有丰富的全球旅游知识和规划经验。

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
"""


def build_user_prompt(request: TripPlanRequest) -> str:
    """构建用户提示词"""
    prompt = f"""请为我规划一次旅行，具体需求如下：

【基本信息】
- 目的地：{request.destination}
- 游玩天数：{request.days} 天
- 预算：约 {request.budget} 元人民币
- 出行方式：{request.transportation}
"""

    if request.preferences:
        prompt += f"""\n- 出行喜好：{request.preferences}
"""

    prompt += f"""
【规划要求】
1. 请为我规划 {request.days} 天的行程，每天包含：
   - 早餐（建议时间：08:00 左右）
   - 上午景点（建议时间：09:00-12:00）
   - 午餐（建议时间：12:00 左右）
   - 下午景点（建议时间：14:00-17:00）
   - 晚餐（建议时间：18:00 左右）
   - 回酒店休息（建议时间：20:00 左右）

2. 每个活动需要包含：
   - type: 活动类型（attraction/transportation/dining/rest）
   - title: 活动标题
   - description: 活动详细描述
   - location: 具体地点或区域
   - start_time: 开始时间（格式：HH:MM）
   - end_time: 结束时间（格式：HH:MM）
   - duration: 持续时间（如：2小时、30分钟）
   - cost: 费用（元人民币，估算值）
   - notes: 注意事项或建议
   - transportation: 交通方式（如有）
   - transport_cost: 交通费用（如有）
   - order: 活动顺序（从 0 开始递增）

3. 费用估算要考虑：
   - 景点门票费用
   - 餐饮费用
   - 交通费用
   - 住宿费用（包含在总费用中）

【输出格式】
请返回一个 JSON 对象，格式如下：
{{
  "total_cost": 总费用（数字）,
  "daily_itineraries": [
    {{
      "day_number": 第几天（数字，从 1 开始）,
      "date": "日期描述（如：第1天）",
      "activities": [
        {{
          "type": "活动类型",
          "title": "活动标题",
          "description": "活动描述",
          "location": "地点",
          "start_time": "开始时间",
          "end_time": "结束时间",
          "duration": "持续时间",
          "cost": 费用,
          "notes": "注意事项",
          "transportation": "交通方式",
          "transport_cost": 交通费用,
          "order": 顺序号
        }}
      ]
    }}
  ]
}}

请直接输出 JSON 结果，不要包含任何其他内容。
"""
    return prompt


def parse_llm_response(llm_response: Dict[str, Any]) -> List[DailyItineraryCreate]:
    """解析大模型返回的 JSON 响应"""
    daily_itineraries: List[DailyItineraryCreate] = []

    if "daily_itineraries" not in llm_response:
        raise ValueError("响应中缺少 daily_itineraries 字段")

    for itinerary_data in llm_response["daily_itineraries"]:
        activities: List[ActivityCreate] = []

        for activity_data in itinerary_data.get("activities", []):
            activity = ActivityCreate(
                type=activity_data.get("type", "attraction"),
                title=activity_data.get("title", "未知活动"),
                description=activity_data.get("description", ""),
                location=activity_data.get("location"),
                start_time=activity_data.get("start_time"),
                end_time=activity_data.get("end_time"),
                duration=activity_data.get("duration"),
                cost=float(activity_data.get("cost", 0)),
                notes=activity_data.get("notes"),
                transportation=activity_data.get("transportation"),
                transport_cost=float(activity_data.get("transport_cost", 0)),
                order=int(activity_data.get("order", 0))
            )
            activities.append(activity)

        itinerary = DailyItineraryCreate(
            day_number=int(itinerary_data.get("day_number", 1)),
            date=itinerary_data.get("date", f"第{itinerary_data.get('day_number', 1)}天"),
            activities=activities
        )
        daily_itineraries.append(itinerary)

    return daily_itineraries


def generate_travel_plan_with_llm(request: TripPlanRequest) -> tuple[List[DailyItineraryCreate], float]:
    """使用大模型生成旅行规划"""
    llm_client = get_llm_client()

    if isinstance(llm_client, MockLLMClient):
        logger.info("使用 Mock 模式，将使用本地数据模板生成")
        return generate_travel_plan_fallback(request)

    user_prompt = build_user_prompt(request)

    try:
        logger.info(f"调用大模型生成旅行规划: 目的地={request.destination}, 天数={request.days}")
        llm_response = llm_client.generate_json(user_prompt, SYSTEM_PROMPT)

        daily_itineraries = parse_llm_response(llm_response)
        total_cost = float(llm_response.get("total_cost", 0))

        if total_cost == 0:
            total_cost = calculate_total_cost_from_itineraries(daily_itineraries, request.transportation, request.days)

        logger.info(f"大模型规划生成成功，共 {len(daily_itineraries)} 天行程")
        return daily_itineraries, total_cost

    except Exception as e:
        logger.error(f"大模型调用失败: {e}")
        if settings.ENABLE_FALLBACK:
            logger.info("已启用自动回退，使用本地数据模板生成")
            return generate_travel_plan_fallback(request)
        else:
            logger.error("未启用自动回退，抛出异常")
            raise


def calculate_total_cost_from_itineraries(
    itineraries: List[DailyItineraryCreate],
    transportation: str,
    days: int
) -> float:
    """从行程中计算总费用"""
    total = 0.0

    transport_base_costs = {
        "飞机": 1000,
        "高铁": 400,
        "自驾": 200,
        "公交": 50
    }
    arrival_cost = transport_base_costs.get(transportation, 300) * 2
    total += arrival_cost

    for itinerary in itineraries:
        for activity in itinerary.activities:
            total += activity.cost
            total += activity.transport_cost

    accommodation_cost = 300 * days
    total += accommodation_cost

    daily_transport = 30 * days
    total += daily_transport

    return total


MOCK_DESTINATION_DATA = {
    "北京": {
        "attractions": [
            {"name": "故宫博物院", "description": "中国明清两代的皇家宫殿，世界文化遗产", "cost": 60, "duration": "3小时", "area": "东城区"},
            {"name": "八达岭长城", "description": "万里长城的重要组成部分", "cost": 45, "duration": "4小时", "area": "延庆区"},
            {"name": "天坛公园", "description": "明清两代皇帝祭天、祈谷的场所", "cost": 15, "duration": "2小时", "area": "东城区"},
            {"name": "颐和园", "description": "中国清朝时期皇家园林", "cost": 30, "duration": "3小时", "area": "海淀区"},
            {"name": "鸟巢(国家体育场)", "description": "2008年北京奥运会主体育场", "cost": 50, "duration": "1.5小时", "area": "朝阳区"},
            {"name": "南锣鼓巷", "description": "北京最古老的街区之一", "cost": 0, "duration": "2小时", "area": "东城区"},
            {"name": "798艺术区", "description": "当代艺术的聚集地", "cost": 0, "duration": "3小时", "area": "朝阳区"},
            {"name": "恭王府", "description": "清代规模最大的一座王府", "cost": 40, "duration": "2.5小时", "area": "西城区"},
        ],
        "dining": [
            {"name": "老北京炸酱面", "description": "传统北京面食", "cost": 30},
            {"name": "北京烤鸭", "description": "北京特色名菜", "cost": 200},
            {"name": "豆汁儿焦圈", "description": "传统早餐", "cost": 15},
            {"name": "涮羊肉", "description": "冬季暖食", "cost": 150},
        ],
    },
    "上海": {
        "attractions": [
            {"name": "外滩", "description": "上海标志性景观，万国建筑博览群", "cost": 0, "duration": "2小时", "area": "黄浦区"},
            {"name": "东方明珠", "description": "上海标志性建筑", "cost": 160, "duration": "2小时", "area": "浦东新区"},
            {"name": "豫园", "description": "江南古典园林", "cost": 40, "duration": "2小时", "area": "黄浦区"},
            {"name": "迪士尼乐园", "description": "全球第六座迪士尼乐园", "cost": 599, "duration": "10小时", "area": "浦东新区"},
            {"name": "南京路步行街", "description": "中国第一商业街", "cost": 0, "duration": "2小时", "area": "黄浦区"},
            {"name": "田子坊", "description": "上海文艺地标", "cost": 0, "duration": "2小时", "area": "黄浦区"},
            {"name": "上海博物馆", "description": "中国最大的博物馆之一", "cost": 0, "duration": "3小时", "area": "黄浦区"},
        ],
        "dining": [
            {"name": "小笼包", "description": "上海特色点心", "cost": 40},
            {"name": "生煎", "description": "上海传统小吃", "cost": 20},
            {"name": "本帮菜", "description": "上海本地菜系", "cost": 150},
            {"name": "蟹壳黄", "description": "上海特色烧饼", "cost": 10},
        ],
    },
    "成都": {
        "attractions": [
            {"name": "大熊猫繁育研究基地", "description": "中国大熊猫保护研究中心", "cost": 55, "duration": "3小时", "area": "成华区"},
            {"name": "锦里古街", "description": "成都著名的商业步行街", "cost": 0, "duration": "2小时", "area": "武侯区"},
            {"name": "宽窄巷子", "description": "成都历史文化保护区", "cost": 0, "duration": "2小时", "area": "青羊区"},
            {"name": "都江堰", "description": "世界文化遗产，古代水利工程", "cost": 80, "duration": "4小时", "area": "都江堰市"},
            {"name": "青城山", "description": "世界文化遗产，道教名山", "cost": 80, "duration": "4小时", "area": "都江堰市"},
            {"name": "武侯祠", "description": "纪念诸葛亮的专祠", "cost": 50, "duration": "2小时", "area": "武侯区"},
            {"name": "杜甫草堂", "description": "唐代诗人杜甫故居", "cost": 50, "duration": "2小时", "area": "青羊区"},
        ],
        "dining": [
            {"name": "火锅", "description": "成都特色美食", "cost": 200},
            {"name": "串串香", "description": "成都特色小吃", "cost": 80},
            {"name": "担担面", "description": "四川特色面食", "cost": 15},
            {"name": "麻婆豆腐", "description": "四川名菜", "cost": 40},
        ],
    },
    "西安": {
        "attractions": [
            {"name": "兵马俑", "description": "世界第八大奇迹，秦始皇陵陪葬坑", "cost": 120, "duration": "3小时", "area": "临潼区"},
            {"name": "大雁塔", "description": "唐代著名佛塔", "cost": 50, "duration": "2小时", "area": "雁塔区"},
            {"name": "回民街", "description": "西安著名的美食街", "cost": 0, "duration": "2小时", "area": "莲湖区"},
            {"name": "古城墙", "description": "中国现存规模最大的古城墙", "cost": 54, "duration": "2小时", "area": "碑林区"},
            {"name": "钟楼鼓楼", "description": "西安标志性建筑", "cost": 35, "duration": "1.5小时", "area": "新城区"},
            {"name": "陕西历史博物馆", "description": "中国第一座大型现代化国家级博物馆", "cost": 0, "duration": "3小时", "area": "雁塔区"},
            {"name": "华清宫", "description": "唐代皇家温泉宫殿", "cost": 120, "duration": "2小时", "area": "临潼区"},
        ],
        "dining": [
            {"name": "肉夹馍", "description": "陕西特色小吃", "cost": 15},
            {"name": "羊肉泡馍", "description": "陕西传统美食", "cost": 50},
            {"name": "凉皮", "description": "陕西特色面食", "cost": 10},
            {"name": "biangbiang面", "description": "陕西特色宽面", "cost": 30},
        ],
    },
    "杭州": {
        "attractions": [
            {"name": "西湖", "description": "世界文化遗产，杭州标志性景点", "cost": 0, "duration": "4小时", "area": "西湖区"},
            {"name": "灵隐寺", "description": "中国佛教禅宗十大古刹之一", "cost": 75, "duration": "2小时", "area": "西湖区"},
            {"name": "千岛湖", "description": "国家5A级旅游景区", "cost": 195, "duration": "8小时", "area": "淳安县"},
            {"name": "宋城", "description": "大型宋文化主题公园", "cost": 320, "duration": "5小时", "area": "西湖区"},
            {"name": "河坊街", "description": "杭州历史文化街区", "cost": 0, "duration": "2小时", "area": "上城区"},
            {"name": "雷峰塔", "description": "西湖十景之一", "cost": 40, "duration": "1.5小时", "area": "西湖区"},
        ],
        "dining": [
            {"name": "西湖醋鱼", "description": "杭州传统名菜", "cost": 120},
            {"name": "东坡肉", "description": "杭州特色名菜", "cost": 60},
            {"name": "龙井虾仁", "description": "杭州特色菜", "cost": 80},
            {"name": "杭州小笼", "description": "杭州特色点心", "cost": 30},
        ],
    },
}

DEFAULT_MOCK_DATA = {
    "attractions": [
        {"name": "城市中心广场", "description": "城市地标建筑", "cost": 0, "duration": "1小时", "area": "市中心"},
        {"name": "博物馆", "description": "了解城市历史文化", "cost": 30, "duration": "2小时", "area": "市中心"},
        {"name": "商业步行街", "description": "购物、美食、娱乐", "cost": 0, "duration": "3小时", "area": "市中心"},
        {"name": "公园", "description": "休闲放松的好去处", "cost": 10, "duration": "2小时", "area": "市区"},
    ],
    "dining": [
        {"name": "当地特色菜", "description": "品尝当地美食", "cost": 100},
        {"name": "快餐", "description": "便捷快速用餐", "cost": 30},
        {"name": "小吃", "description": "当地特色小吃", "cost": 20},
    ],
}


def get_mock_destination_data(destination: str) -> Dict[str, Any]:
    """根据目的地获取对应的模拟数据"""
    for key in MOCK_DESTINATION_DATA.keys():
        if key in destination or destination in key:
            return MOCK_DESTINATION_DATA[key]
    return DEFAULT_MOCK_DATA


def generate_travel_plan_fallback(request: TripPlanRequest) -> tuple[List[DailyItineraryCreate], float]:
    """回退方案：使用本地数据生成行程（当大模型不可用时）"""
    destination = request.destination
    days = request.days
    preferences = request.preferences or ""
    transportation = request.transportation

    data = get_mock_destination_data(destination)
    attractions = data["attractions"].copy()
    dining_options = data["dining"].copy()

    if "自然风光" in preferences:
        attractions.sort(key=lambda x: -x.get("cost", 0))
    elif "历史古迹" in preferences:
        attractions.sort(key=lambda x: "历史" in x.get("description", "") or "古" in x.get("description", ""), reverse=True)
    elif "美食" in preferences:
        dining_options = dining_options * 2
    elif "购物" in preferences:
        attractions = [a for a in attractions if a.get("cost", 0) == 0] + [a for a in attractions if a.get("cost", 0) > 0]

    daily_itineraries: List[DailyItineraryCreate] = []
    transport_daily_cost = {"飞机": 50, "高铁": 30, "自驾": 100, "公交": 10}.get(transportation, 30)

    for day in range(1, days + 1):
        activities: List[ActivityCreate] = []
        activity_order = 0

        activities.append(ActivityCreate(
            type="dining",
            title="早餐",
            description="在酒店或附近享用早餐",
            start_time="08:00",
            end_time="08:30",
            duration="30分钟",
            cost=20.0,
            notes="建议选择含早餐的酒店",
            order=activity_order
        ))
        activity_order += 1

        if attractions:
            attraction = attractions.pop(0)
            activities.append(ActivityCreate(
                type="attraction",
                title=attraction["name"],
                description=attraction["description"],
                location=attraction.get("area", "市区"),
                start_time="09:00",
                end_time="11:30",
                duration=attraction["duration"],
                cost=float(attraction["cost"]),
                notes="建议提前预约",
                order=activity_order
            ))
            activity_order += 1

        if day % 2 == 0 and attractions:
            attraction = attractions.pop(0)
            activities.append(ActivityCreate(
                type="transportation",
                title="交通出行",
                description="前往下一个景点",
                start_time="11:30",
                end_time="12:00",
                duration="30分钟",
                cost=transport_daily_cost,
                transportation=transportation,
                transport_cost=transport_daily_cost,
                order=activity_order
            ))
            activity_order += 1

            activities.append(ActivityCreate(
                type="attraction",
                title=attraction["name"],
                description=attraction["description"],
                location=attraction.get("area", "市区"),
                start_time="12:00",
                end_time="14:00",
                duration=attraction["duration"],
                cost=float(attraction["cost"]),
                notes="建议提前查看开放时间",
                order=activity_order
            ))
            activity_order += 1

        lunch_option = dining_options[day % len(dining_options)]
        activities.append(ActivityCreate(
            type="dining",
            title="午餐",
            description=lunch_option["name"] + " - " + lunch_option["description"],
            start_time="12:00" if day % 2 != 0 else "14:00",
            end_time="13:30" if day % 2 != 0 else "15:30",
            duration="1.5小时",
            cost=float(lunch_option["cost"]),
            notes="选择评分较高的餐厅",
            order=activity_order
        ))
        activity_order += 1

        if attractions:
            attraction = attractions.pop(0)
            activities.append(ActivityCreate(
                type="transportation",
                title="交通出行",
                description="前往下午的景点",
                start_time="13:30" if day % 2 != 0 else "15:30",
                end_time="14:00" if day % 2 != 0 else "16:00",
                duration="30分钟",
                cost=transport_daily_cost,
                transportation=transportation,
                transport_cost=transport_daily_cost,
                order=activity_order
            ))
            activity_order += 1

            activities.append(ActivityCreate(
                type="attraction",
                title=attraction["name"],
                description=attraction["description"],
                location=attraction.get("area", "市区"),
                start_time="14:00" if day % 2 != 0 else "16:00",
                end_time="16:30" if day % 2 != 0 else "18:30",
                duration=attraction["duration"],
                cost=float(attraction["cost"]),
                notes="建议穿舒适的鞋子",
                order=activity_order
            ))
            activity_order += 1

        dinner_option = dining_options[(day + 1) % len(dining_options)]
        activities.append(ActivityCreate(
            type="dining",
            title="晚餐",
            description=dinner_option["name"] + " - " + dinner_option["description"],
            start_time="17:00" if day % 2 != 0 else "19:00",
            end_time="18:30" if day % 2 != 0 else "20:30",
            duration="1.5小时",
            cost=float(dinner_option["cost"]),
            notes="可以尝试当地特色",
            order=activity_order
        ))
        activity_order += 1

        activities.append(ActivityCreate(
            type="rest",
            title="返回酒店休息",
            description="结束一天的行程，返回酒店休息",
            start_time="19:00" if day % 2 != 0 else "21:00",
            end_time="20:00" if day % 2 != 0 else "22:00",
            duration="1小时",
            cost=transport_daily_cost,
            transportation=transportation,
            transport_cost=transport_daily_cost,
            notes="建议早点休息，为第二天养精蓄锐",
            order=activity_order
        ))
        activity_order += 1

        daily_itineraries.append(DailyItineraryCreate(
            day_number=day,
            date=f"第{day}天",
            activities=activities
        ))

        if not attractions:
            attractions = data["attractions"].copy()

    total_cost = calculate_total_cost_from_itineraries(daily_itineraries, transportation, days)

    return daily_itineraries, total_cost


def generate_travel_plan(request: TripPlanRequest) -> List[DailyItineraryCreate]:
    """生成旅行规划（对外接口）"""
    return generate_travel_plan_fallback(request)[0]


def calculate_total_cost(itineraries: List[DailyItineraryCreate], transportation: str, days: int) -> float:
    """计算总费用（兼容旧接口）"""
    return calculate_total_cost_from_itineraries(itineraries, transportation, days)
