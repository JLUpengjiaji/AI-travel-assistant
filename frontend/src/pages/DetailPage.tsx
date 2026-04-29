import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Card,
  Button,
  message,
  Spin,
  Divider,
  Tag,
  Typography,
  Space,
  Timeline,
  Popconfirm,
} from 'antd';
import {
  ArrowLeftOutlined,
  DeleteOutlined,
  EnvironmentOutlined,
  CalendarOutlined,
  MoneyCollectOutlined,
  StarOutlined,
  CarOutlined,
  BulbOutlined,
} from '@ant-design/icons';
import type { Trip, DailyItinerary, Activity } from '@/types';
import { tripApi } from '@/services/api';

const { Title, Text } = Typography;

const DetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [trip, setTrip] = useState<Trip | null>(null);

  const fetchTrip = async () => {
    if (!id) return;
    setLoading(true);
    try {
      const data = await tripApi.getTripById(parseInt(id, 10));
      setTrip(data);
    } catch (error) {
      console.error('Error fetching trip:', error);
      message.error('获取行程详情失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTrip();
  }, [id]);

  const handleDelete = async () => {
    if (!id) return;
    try {
      await tripApi.deleteTrip(parseInt(id, 10));
      message.success('行程已删除');
      navigate('/history');
    } catch (error) {
      console.error('Error deleting trip:', error);
      message.error('删除失败，请稍后重试');
    }
  };

  const getActivityIcon = (type: string) => {
    switch (type) {
      case 'attraction':
        return <EnvironmentOutlined style={{ color: '#1890ff' }} />;
      case 'transportation':
        return <CarOutlined style={{ color: '#faad14' }} />;
      case 'dining':
        return <MoneyCollectOutlined style={{ color: '#52c41a' }} />;
      case 'rest':
        return <StarOutlined style={{ color: '#722ed1' }} />;
      default:
        return <BulbOutlined />;
    }
  };

  const getActivityTypeColor = (type: string) => {
    switch (type) {
      case 'attraction':
        return 'blue';
      case 'transportation':
        return 'gold';
      case 'dining':
        return 'green';
      case 'rest':
        return 'purple';
      default:
        return 'default';
    }
  };

  const getActivityTypeLabel = (type: string) => {
    switch (type) {
      case 'attraction':
        return '景点';
      case 'transportation':
        return '交通';
      case 'dining':
        return '用餐';
      case 'rest':
        return '休息';
      default:
        return '其他';
    }
  };

  const formatDate = (dateStr: string) => {
    const date = new Date(dateStr);
    return date.toLocaleString('zh-CN', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const renderActivity = (activity: Activity) => (
    <div className="timeline-item">
      <div style={{ marginBottom: 8 }}>
        <Tag color={getActivityTypeColor(activity.type)}>
          {getActivityTypeLabel(activity.type)}
        </Tag>
        <Text strong style={{ fontSize: 16 }}>
          {activity.title}
        </Text>
      </div>
      {activity.description && (
        <Text type="secondary" style={{ display: 'block', marginBottom: 8 }}>
          {activity.description}
        </Text>
      )}
      <Space wrap size="middle">
        {activity.start_time && (
          <Space>
            <Text className="time-display">⏰</Text>
            <Text>
              {activity.start_time} - {activity.end_time}
            </Text>
            {activity.duration && <Text type="secondary">({activity.duration})</Text>}
          </Space>
        )}
        {activity.cost > 0 && (
          <Space>
            <Text>💰</Text>
            <Text className="cost-display">¥{activity.cost.toFixed(2)}</Text>
          </Space>
        )}
        {activity.location && (
          <Space>
            <Text>📍</Text>
            <Text>{activity.location}</Text>
          </Space>
        )}
        {activity.transportation && (
          <Space>
            <Text>🚗</Text>
            <Text>{activity.transportation}</Text>
            {activity.transport_cost > 0 && (
              <Text type="secondary">(交通 ¥{activity.transport_cost.toFixed(2)})</Text>
            )}
          </Space>
        )}
      </Space>
      {activity.notes && (
        <div style={{ marginTop: 8 }}>
          <Tag color="blue">备注</Tag>
          <Text type="secondary">{activity.notes}</Text>
        </div>
      )}
    </div>
  );

  const renderDayItinerary = (itinerary: DailyItinerary) => {
    const sortedActivities = [...itinerary.activities].sort((a, b) => a.order - b.order);

    const dayCost = sortedActivities.reduce((sum, act) => sum + act.cost + act.transport_cost, 0);

    return (
      <Card
        key={itinerary.id}
        className="daily-card"
        title={
          <Space>
            <CalendarOutlined />
            <Text strong>第 {itinerary.day_number} 天</Text>
            {itinerary.date && <Tag>{itinerary.date}</Tag>}
          </Space>
        }
        extra={
          <Text className="cost-display">
            当日花费: ¥{dayCost.toFixed(2)}
          </Text>
        }
      >
        <Timeline
          mode="left"
          items={sortedActivities.map((activity) => ({
            dot: getActivityIcon(activity.type),
            color: getActivityTypeColor(activity.type),
            children: renderActivity(activity),
          }))}
        />
      </Card>
    );
  };

  if (loading) {
    return (
      <div className="loading-container">
        <Spin size="large" tip="加载中..." />
      </div>
    );
  }

  if (!trip) {
    return (
      <div className="empty-container">
        <Divider />
        <p>行程不存在或已被删除</p>
        <Button type="primary" onClick={() => navigate('/history')}>
          返回历史记录
        </Button>
      </div>
    );
  }

  return (
    <div className="detail-container">
      <Card
        title={
          <Title level={3} style={{ margin: 0 }}>
            <EnvironmentOutlined style={{ marginRight: 8, color: '#1890ff' }} />
            {trip.destination}
          </Title>
        }
        extra={
          <Space>
            <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/history')}>
              返回
            </Button>
            <Popconfirm
              title="确定要删除这个行程吗？"
              description="删除后无法恢复"
              onConfirm={handleDelete}
              okText="删除"
              okType="danger"
              cancelText="取消"
            >
              <Button danger icon={<DeleteOutlined />}>
                删除行程
              </Button>
            </Popconfirm>
          </Space>
        }
      >
        <Card className="summary-card" title="行程概览" size="small">
          <div className="summary-row">
            <span className="summary-label">目的地</span>
            <span className="summary-value">{trip.destination}</span>
          </div>
          <div className="summary-row">
            <span className="summary-label">游玩天数</span>
            <span className="summary-value">{trip.days} 天</span>
          </div>
          <div className="summary-row">
            <span className="summary-label">出行方式</span>
            <span className="summary-value">
              <Tag color="blue">{trip.transportation}</Tag>
            </span>
          </div>
          <div className="summary-row">
            <span className="summary-label">出行喜好</span>
            <span className="summary-value">
              {trip.preferences ? (
                <Tag color="green">{trip.preferences}</Tag>
              ) : (
                <Text type="secondary">无</Text>
              )}
            </span>
          </div>
          <div className="summary-row">
            <span className="summary-label">预算金额</span>
            <span className="summary-value">¥{trip.budget.toLocaleString()}</span>
          </div>
          <div className="summary-row">
            <span className="summary-label">预估总费用</span>
            <span className="summary-value cost-display">
              ¥{trip.total_cost.toLocaleString()}
            </span>
          </div>
          <div className="summary-row">
            <span className="summary-label">创建时间</span>
            <span className="summary-value">{formatDate(trip.created_at)}</span>
          </div>
        </Card>

        <Divider>
          <Title level={4} style={{ margin: 0 }}>
            每日行程安排
          </Title>
        </Divider>

        {trip.daily_itineraries
          .sort((a, b) => a.day_number - b.day_number)
          .map((itinerary) => renderDayItinerary(itinerary))}
      </Card>
    </div>
  );
};

export default DetailPage;
