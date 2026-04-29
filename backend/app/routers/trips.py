from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
import logging

from app.database import get_db
from app.models.trip import Trip, DailyItinerary, Activity
from app.schemas.trip import (
    TripCreate,
    TripPlanRequest,
    TripResponse,
    TripListResponse,
    PaginatedResponse,
    APIResponse,
)
from app.services.ai_planner import generate_travel_plan_with_llm, generate_travel_plan_fallback
from app.services.llm_service import get_llm_client, MockLLMClient

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/trips", tags=["trips"])


@router.post("/plan", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
def create_trip_plan(
    request: TripPlanRequest,
    db: Session = Depends(get_db)
):
    """
    创建旅行规划
    用户输入目的地、游玩天数、预算、喜好和出行方式，自动生成每日旅行方案
    
    默认使用大模型（AI 模式）生成行程，当大模型调用失败且启用回退时，使用本地模板。
    
    运行模式说明：
    1. AI 模式（默认）：使用大模型动态生成个性化行程（需配置 API Key）
    2. Mock 模式：显式指定 LLM_PROVIDER=mock 时使用本地数据模板
    3. 自动回退：大模型调用失败时，若 ENABLE_FALLBACK=true 则自动使用本地模板
    """
    logger.info(f"接收到行程规划请求: 目的地={request.destination}, 天数={request.days}")
    
    llm_client = get_llm_client()
    
    if isinstance(llm_client, MockLLMClient):
        logger.info("使用 Mock 模式，将使用本地数据模板生成行程")
        itineraries, total_cost = generate_travel_plan_fallback(request)
    else:
        logger.info("使用 AI 模式，将调用大模型生成行程")
        itineraries, total_cost = generate_travel_plan_with_llm(request)
    
    trip = Trip(
        destination=request.destination,
        days=request.days,
        budget=request.budget,
        preferences=request.preferences,
        transportation=request.transportation,
        total_cost=total_cost
    )
    db.add(trip)
    db.commit()
    db.refresh(trip)
    
    for itinerary_data in itineraries:
        itinerary = DailyItinerary(
            trip_id=trip.id,
            day_number=itinerary_data.day_number,
            date=itinerary_data.date
        )
        db.add(itinerary)
        db.commit()
        db.refresh(itinerary)
        
        for activity_data in itinerary_data.activities:
            activity = Activity(
                daily_itinerary_id=itinerary.id,
                type=activity_data.type,
                title=activity_data.title,
                description=activity_data.description,
                location=activity_data.location,
                start_time=activity_data.start_time,
                end_time=activity_data.end_time,
                duration=activity_data.duration,
                cost=activity_data.cost,
                notes=activity_data.notes,
                transportation=activity_data.transportation,
                transport_cost=activity_data.transport_cost,
                order=activity_data.order
            )
            db.add(activity)
        
        db.commit()
    
    db.refresh(trip)
    return trip


@router.get("", response_model=PaginatedResponse)
def get_trips(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量"),
    db: Session = Depends(get_db)
):
    """
    获取所有历史行程（分页）
    """
    total = db.query(Trip).count()
    
    offset = (page - 1) * page_size
    trips = (
        db.query(Trip)
        .order_by(desc(Trip.created_at))
        .offset(offset)
        .limit(page_size)
        .all()
    )
    
    return PaginatedResponse(
        total=total,
        page=page,
        page_size=page_size,
        trips=[TripListResponse.model_validate(trip) for trip in trips]
    )


@router.get("/{trip_id}", response_model=TripResponse)
def get_trip_by_id(
    trip_id: int,
    db: Session = Depends(get_db)
):
    """
    根据ID获取单个行程详情
    """
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"旅行行程 ID={trip_id} 不存在"
        )
    return trip


@router.delete("/{trip_id}", response_model=APIResponse, status_code=status.HTTP_200_OK)
def delete_trip(
    trip_id: int,
    db: Session = Depends(get_db)
):
    """
    根据ID删除行程
    """
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"旅行行程 ID={trip_id} 不存在"
        )
    
    db.delete(trip)
    db.commit()
    
    return APIResponse(
        success=True,
        message=f"旅行行程 ID={trip_id} 已成功删除"
    )


@router.post("/{trip_id}/save", response_model=TripResponse)
def save_updated_trip(
    trip_id: int,
    request: TripCreate,
    db: Session = Depends(get_db)
):
    """
    保存更新后的行程
    """
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"旅行行程 ID={trip_id} 不存在"
        )
    
    trip.destination = request.destination
    trip.days = request.days
    trip.budget = request.budget
    trip.preferences = request.preferences
    trip.transportation = request.transportation
    
    db.commit()
    db.refresh(trip)
    
    return trip
