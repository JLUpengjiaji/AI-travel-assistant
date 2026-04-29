from typing import List, Dict, Any
from app.schemas.trip import (
    TripPlanRequest,
    DailyItineraryCreate,
    ActivityCreate,
)


# 模拟景点数据库
DESTINATION_DATA = {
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
        "transport_costs": {
            "飞机": {"arrival": 800, "daily": 50},
            "高铁": {"arrival": 300, "daily": 30},
            "自驾": {"arrival": 200, "daily": 100},
            "公交": {"arrival": 0, "daily": 10},
        }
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
        "transport_costs": {
            "飞机": {"arrival": 600, "daily": 60},
            "高铁": {"arrival": 250, "daily": 40},
            "自驾": {"arrival": 150, "daily": 120},
            "公交": {"arrival": 0, "daily": 15},
        }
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
        "transport_costs": {
            "飞机": {"arrival": 500, "daily": 40},
            "高铁": {"arrival": 200, "daily": 20},
            "自驾": {"arrival": 100, "daily": 80},
            "公交": {"arrival": 0, "daily": 8},
        }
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
        "transport_costs": {
            "飞机": {"arrival": 400, "daily": 30},
            "高铁": {"arrival": 180, "daily": 20},
            "自驾": {"arrival": 80, "daily": 60},
            "公交": {"arrival": 0, "daily": 6},
        }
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
        "transport_costs": {
            "飞机": {"arrival": 550, "daily": 45},
            "高铁": {"arrival": 220, "daily": 25},
            "自驾": {"arrival": 120, "daily": 90},
            "公交": {"arrival": 0, "daily": 10},
        }
    },
    "厦门": {
        "attractions": [
            {"name": "鼓浪屿", "description": "世界文化遗产，音乐之岛", "cost": 35, "duration": "6小时", "area": "思明区"},
            {"name": "厦门大学", "description": "中国最美大学之一", "cost": 0, "duration": "2小时", "area": "思明区"},
            {"name": "中山路步行街", "description": "厦门最繁华的商业街", "cost": 0, "duration": "2小时", "area": "思明区"},
            {"name": "曾厝垵", "description": "文艺渔村", "cost": 0, "duration": "2小时", "area": "思明区"},
            {"name": "南普陀寺", "description": "闽南佛教圣地", "cost": 0, "duration": "2小时", "area": "思明区"},
            {"name": "环岛路", "description": "厦门最美海滨公路", "cost": 0, "duration": "3小时", "area": "思明区"},
        ],
        "dining": [
            {"name": "沙茶面", "description": "厦门特色面食", "cost": 25},
            {"name": "土笋冻", "description": "厦门特色小吃", "cost": 20},
            {"name": "海蛎煎", "description": "厦门特色小吃", "cost": 30},
            {"name": "姜母鸭", "description": "厦门名菜", "cost": 100},
        ],
        "transport_costs": {
            "飞机": {"arrival": 700, "daily": 50},
            "高铁": {"arrival": 280, "daily": 30},
            "自驾": {"arrival": 150, "daily": 100},
            "公交": {"arrival": 0, "daily": 12},
        }
    },
    "三亚": {
        "attractions": [
            {"name": "亚龙湾", "description": "天下第一湾", "cost": 0, "duration": "4小时", "area": "吉阳区"},
            {"name": "蜈支洲岛", "description": "三亚最美海岛", "cost": 144, "duration": "8小时", "area": "海棠区"},
            {"name": "天涯海角", "description": "三亚标志性景点", "cost": 68, "duration": "2小时", "area": "天涯区"},
            {"name": "南山文化旅游区", "description": "108米南海观音", "cost": 122, "duration": "4小时", "area": "崖州区"},
            {"name": "三亚湾", "description": "椰梦长廊", "cost": 0, "duration": "2小时", "area": "天涯区"},
            {"name": "大东海", "description": "三亚市区最近的海湾", "cost": 0, "duration": "3小时", "area": "吉阳区"},
        ],
        "dining": [
            {"name": "海鲜大餐", "description": "三亚特色美食", "cost": 300},
            {"name": "椰子鸡", "description": "海南特色火锅", "cost": 150},
            {"name": "抱罗粉", "description": "海南特色小吃", "cost": 15},
            {"name": "清补凉", "description": "海南特色甜品", "cost": 15},
        ],
        "transport_costs": {
            "飞机": {"arrival": 800, "daily": 60},
            "高铁": {"arrival": 300, "daily": 35},
            "自驾": {"arrival": 200, "daily": 120},
            "公交": {"arrival": 0, "daily": 15},
        }
    },
    "丽江": {
        "attractions": [
            {"name": "丽江古城", "description": "世界文化遗产，纳西族聚居地", "cost": 50, "duration": "4小时", "area": "古城区"},
            {"name": "玉龙雪山", "description": "北半球最南的大雪山", "cost": 140, "duration": "8小时", "area": "玉龙县"},
            {"name": "束河古镇", "description": "茶马古道重镇", "cost": 40, "duration": "2小时", "area": "古城区"},
            {"name": "泸沽湖", "description": "高原明珠，摩梭人聚居地", "cost": 70, "duration": "10小时", "area": "宁蒗县"},
            {"name": "虎跳峡", "description": "世界最深的峡谷之一", "cost": 65, "duration": "4小时", "area": "香格里拉市"},
            {"name": "蓝月谷", "description": "玉龙雪山下的蓝色湖泊", "cost": 0, "duration": "2小时", "area": "玉龙县"},
        ],
        "dining": [
            {"name": "腊排骨火锅", "description": "丽江特色美食", "cost": 120},
            {"name": "纳西烤肉", "description": "纳西族传统美食", "cost": 60},
            {"name": "鸡豆凉粉", "description": "丽江特色小吃", "cost": 15},
            {"name": "丽江粑粑", "description": "纳西族特色点心", "cost": 10},
        ],
        "transport_costs": {
            "飞机": {"arrival": 1000, "daily": 50},
            "高铁": {"arrival": 400, "daily": 30},
            "自驾": {"arrival": 250, "daily": 100},
            "公交": {"arrival": 0, "daily": 10},
        }
    },
}

# 默认数据模板
DEFAULT_DATA = {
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
    "transport_costs": {
        "飞机": {"arrival": 500, "daily": 40},
        "高铁": {"arrival": 200, "daily": 25},
        "自驾": {"arrival": 100, "daily": 80},
        "公交": {"arrival": 0, "daily": 10},
    }
}


def get_destination_data(destination: str) -> Dict[str, Any]:
    """根据目的地获取对应的数据，如果没有则返回默认数据"""
    for key in DESTINATION_DATA.keys():
        if key in destination or destination in key:
            return DESTINATION_DATA[key]
    return DEFAULT_DATA


def generate_travel_plan(request: TripPlanRequest) -> List[DailyItineraryCreate]:
    """
    基于用户输入生成智能旅行规划
    """
    destination = request.destination
    days = request.days
    budget = request.budget
    preferences = request.preferences or ""
    transportation = request.transportation

    data = get_destination_data(destination)
    attractions = data["attractions"].copy()
    dining_options = data["dining"].copy()
    transport_costs = data["transport_costs"].get(transportation, DEFAULT_DATA["transport_costs"][transportation])

    daily_budget = budget / days if days > 0 else budget

    if "自然风光" in preferences:
        attractions.sort(key=lambda x: -x.get("cost", 0))
    elif "历史古迹" in preferences:
        attractions.sort(key=lambda x: "历史" in x.get("description", "") or "古" in x.get("description", ""), reverse=True)
    elif "美食" in preferences:
        dining_options = dining_options * 2
    elif "购物" in preferences:
        attractions = [a for a in attractions if a.get("cost", 0) == 0] + [a for a in attractions if a.get("cost", 0) > 0]

    daily_itineraries: List[DailyItineraryCreate] = []
    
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
                cost=transport_costs["daily"],
                transportation=transportation,
                transport_cost=transport_costs["daily"],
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
                cost=transport_costs["daily"],
                transportation=transportation,
                transport_cost=transport_costs["daily"],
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
            cost=transport_costs["daily"],
            transportation=transportation,
            transport_cost=transport_costs["daily"],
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

    return daily_itineraries


def calculate_total_cost(itineraries: List[DailyItineraryCreate], transportation: str, days: int) -> float:
    """计算旅行总费用"""
    total = 0.0
    data = get_destination_data("北京")
    transport_costs = data["transport_costs"].get(transportation, DEFAULT_DATA["transport_costs"][transportation])
    
    total += transport_costs["arrival"] * 2
    
    for itinerary in itineraries:
        for activity in itinerary.activities:
            total += activity.cost
            total += activity.transport_cost
    
    total += transport_costs["daily"] * days
    
    accommodation_cost = 300 * days
    total += accommodation_cost
    
    return total
