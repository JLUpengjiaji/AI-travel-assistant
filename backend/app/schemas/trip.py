from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class ActivityBase(BaseModel):
    type: str = Field(..., description="活动类型：attraction/transportation/dining/rest")
    title: str = Field(..., description="活动标题")
    description: Optional[str] = Field(None, description="活动描述")
    location: Optional[str] = Field(None, description="地点")
    start_time: Optional[str] = Field(None, description="开始时间，例如 '09:00'")
    end_time: Optional[str] = Field(None, description="结束时间，例如 '11:00'")
    duration: Optional[str] = Field(None, description="持续时间，例如 '2小时'")
    cost: float = Field(0.0, description="活动费用")
    notes: Optional[str] = Field(None, description="备注")
    transportation: Optional[str] = Field(None, description="交通方式")
    transport_cost: float = Field(0.0, description="交通费用")
    order: int = Field(0, description="活动顺序")


class ActivityCreate(ActivityBase):
    pass


class ActivityResponse(ActivityBase):
    id: int
    daily_itinerary_id: int

    class Config:
        from_attributes = True


class DailyItineraryBase(BaseModel):
    day_number: int = Field(..., description="第几天")
    date: Optional[str] = Field(None, description="日期，例如 '2024-01-01'")


class DailyItineraryCreate(DailyItineraryBase):
    activities: List[ActivityCreate] = Field(default_factory=list, description="当天的活动列表")


class DailyItineraryResponse(DailyItineraryBase):
    id: int
    trip_id: int
    activities: List[ActivityResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True


class TripBase(BaseModel):
    destination: str = Field(..., description="目的地")
    days: int = Field(..., ge=1, le=30, description="游玩天数（1-30天）")
    budget: float = Field(..., gt=0, description="预算（元）")
    preferences: Optional[str] = Field(None, description="喜好，例如：自然风光,历史古迹,美食")
    transportation: str = Field(..., description="出行方式：飞机/高铁/自驾/公交")


class TripCreate(TripBase):
    pass


class TripPlanRequest(TripBase):
    pass


class TripResponse(TripBase):
    id: int
    total_cost: float = Field(0.0, description="预估总费用")
    created_at: datetime
    updated_at: datetime
    daily_itineraries: List[DailyItineraryResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True


class TripListResponse(BaseModel):
    id: int
    destination: str
    days: int
    budget: float
    total_cost: float
    transportation: str
    created_at: datetime

    class Config:
        from_attributes = True


class TripPlanResponse(BaseModel):
    message: str = Field(default="旅行规划已生成", description="消息")
    trip: TripResponse


class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    trips: List[TripListResponse]


class APIResponse(BaseModel):
    success: bool = True
    message: str = "操作成功"
    data: Optional[Dict[str, Any]] = None
