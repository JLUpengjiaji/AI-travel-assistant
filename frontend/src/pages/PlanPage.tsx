import React, { useState } from 'react';
import {
  Card,
  Form,
  Input,
  InputNumber,
  Select,
  Button,
  message,
  Spin,
  Divider,
  Tag,
  Typography,
  Space,
  Timeline,
} from 'antd';
import {
  BulbOutlined,
  EnvironmentOutlined,
  CalendarOutlined,
  MoneyCollectOutlined,
  StarOutlined,
  CarOutlined,
  SendOutlined,
} from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import type { Trip, TripPlanRequest, DailyItinerary } from '@/types';
import { tripApi } from '@/services/api';

const { Title, Text } = Typography;
const { Option } = Select;
const { TextArea } = Input;

const PlanPage: React.FC = () => {
  const [form] = Form.useForm();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [plannedTrip, setPlannedTrip] = useState<Trip | null>(null);

  const transportationOptions = [
    { label: '飞机', value: '飞机' },
    { label: '高铁', value: '高铁' },
    { label: '自驾', value: '自驾' },
    { label: '公交', value: '公交' },
  ];

  const preferenceOptions = [
    { label: '自然风光', value: '自然风光' },
    { label: '历史古迹', value: '历史古迹' },
    { label: '美食', value: '美食' },
    { label: '购物', value: '购物' },
    { label: '文化体验', value: '文化体验' },
  ];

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

  const handleSubmit = async (values: TripPlanRequest) => {
    setLoading(true);
    try {
      const result = await tripApi.createPlan(values);
      setPlannedTrip(result);
      message.success('旅行规划生成成功！');
    } catch (error) {
      console.error('Error creating plan:', error);
      message.error('生成规划失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  const handleViewDetail = () => {
    if (plannedTrip) {
      navigate(`/trip/${plannedTrip.id}`);
    }
  };

  const renderDayItinerary = (itinerary: DailyItinerary) => {
    const sortedActivities = [...itinerary.activities].sort((a, b) => a.order - b.order);
    
    return (
      <Card
        key={itinerary.id}
        className="daily-card"
        title={
          <Space>
            <CalendarOutlined />
            <span>第 {itinerary.day_number} 天</span>
          </Space>
        }
      >
        <Timeline
          mode="left"
          items={sortedActivities.map((activity) => ({
            dot: getActivityIcon(activity.type),
            color: getActivityTypeColor(activity.type),
            children: (
              <div className="timeline-item">
                <div style={{ marginBottom: 4 }}>
                  <Tag color={getActivityTypeColor(activity.type)}>
                    {getActivityTypeLabel(activity.type)}
                  </Tag>
                  <Text strong style={{ fontSize: 16 }}>
                    {activity.title}
                  </Text>
                </div>
                {activity.description && (
                  <Text type="secondary" style={{ display: 'block', marginBottom: 4 }}>
                    {activity.description}
                  </Text>
                )}
                <Space size="middle">
                  {activity.start_time && (
                    <Text className="time-display">
                      ⏰ {activity.start_time} - {activity.end_time}
                    </Text>
                  )}
                  {activity.cost > 0 && (
                    <Text className="cost-display">
                      💰 ¥{activity.cost.toFixed(2)}
                    </Text>
                  )}
                  {activity.location && (
                    <Text type="secondary">📍 {activity.location}</Text>
                  )}
                </Space>
                {activity.notes && (
                  <Text type="secondary" style={{ display: 'block', marginTop: 4, fontSize: 12 }}>
                    💡 {activity.notes}
                  </Text>
                )}
              </div>
            ),
          }))}
        />
      </Card>
    );
  };

  return (
    <div className="card-container">
      <Card
        title={
          <Title level={4} style={{ margin: 0 }}>
            <BulbOutlined style={{ marginRight: 8 }} />
            智能规划您的旅行
          </Title>
        }
      >
        <Form
          form={form}
          layout="vertical"
          onFinish={handleSubmit}
          initialValues={{
            days: 3,
            budget: 2000,
            transportation: '高铁',
          }}
        >
          <Form.Item
            name="destination"
            label={
              <Space>
                <EnvironmentOutlined />
                目的地
              </Space>
            }
            rules={[{ required: true, message: '请输入目的地' }]}
          >
            <Input
              placeholder="例如：北京、上海、成都、西安、杭州、厦门、三亚、丽江"
              size="large"
            />
          </Form.Item>

          <Form.Item
            name="days"
            label={
              <Space>
                <CalendarOutlined />
                游玩天数
              </Space>
            }
            rules={[{ required: true, message: '请输入游玩天数' }]}
          >
            <InputNumber
              min={1}
              max={30}
              placeholder="请输入游玩天数（1-30天）"
              size="large"
              style={{ width: '100%' }}
              addonAfter="天"
            />
          </Form.Item>

          <Form.Item
            name="budget"
            label={
              <Space>
                <MoneyCollectOutlined />
                预算（元）
              </Space>
            }
            rules={[{ required: true, message: '请输入预算' }]}
          >
            <InputNumber
              min={100}
              max={100000}
              placeholder="请输入预算金额"
              size="large"
              style={{ width: '100%' }}
              prefix="¥"
              formatter={(value) => `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
              parser={(value) => value?.replace(/\$\s?|(,*)/g, '') as unknown as number}
            />
          </Form.Item>

          <Form.Item
            name="preferences"
            label={
              <Space>
                <StarOutlined />
                出行喜好（可多选）
              </Space>
            }
          >
            <Select
              mode="multiple"
              placeholder="请选择您的出行喜好"
              size="large"
              allowClear
            >
              {preferenceOptions.map((opt) => (
                <Option key={opt.value} value={opt.value}>
                  {opt.label}
                </Option>
              ))}
            </Select>
          </Form.Item>

          <Form.Item
            name="transportation"
            label={
              <Space>
                <CarOutlined />
                出行方式
              </Space>
            }
            rules={[{ required: true, message: '请选择出行方式' }]}
          >
            <Select placeholder="请选择出行方式" size="large">
              {transportationOptions.map((opt) => (
                <Option key={opt.value} value={opt.value}>
                  {opt.label}
                </Option>
              ))}
            </Select>
          </Form.Item>

          <Form.Item>
            <Button
              type="primary"
              htmlType="submit"
              size="large"
              icon={<SendOutlined />}
              loading={loading}
              style={{ width: '100%', height: 48, fontSize: 16 }}
            >
              生成旅行规划
            </Button>
          </Form.Item>
        </Form>
      </Card>

      {loading && (
        <div className="loading-container" style={{ marginTop: 40 }}>
          <Spin size="large" tip="AI 正在为您规划旅行方案，请稍候..." />
        </div>
      )}

      {plannedTrip && !loading && (
        <div className="plan-result">
          <Divider>
            <Title level={4} style={{ margin: 0 }}>
              ✨ 您的专属旅行规划
            </Title>
          </Divider>

          <Card
            style={{ marginBottom: 24 }}
            title={
              <Space>
                <EnvironmentOutlined />
                {plannedTrip.destination}
              </Space>
            }
            extra={
              <Button type="primary" onClick={handleViewDetail}>
                查看完整详情
              </Button>
            }
          >
            <Space wrap size="large">
              <div>
                <Text type="secondary">游玩天数</Text>
                <div style={{ fontSize: 18, fontWeight: 600 }}>
                  {plannedTrip.days} 天
                </div>
              </div>
              <div>
                <Text type="secondary">预算金额</Text>
                <div style={{ fontSize: 18, fontWeight: 600 }}>
                  ¥{plannedTrip.budget.toLocaleString()}
                </div>
              </div>
              <div>
                <Text type="secondary">预估总费用</Text>
                <div style={{ fontSize: 18, fontWeight: 600, color: '#ff4d4f' }}>
                  ¥{plannedTrip.total_cost.toLocaleString()}
                </div>
              </div>
              <div>
                <Text type="secondary">出行方式</Text>
                <div style={{ fontSize: 18, fontWeight: 600 }}>
                  {plannedTrip.transportation}
                </div>
              </div>
              {plannedTrip.preferences && (
                <div>
                  <Text type="secondary">出行喜好</Text>
                  <div>
                    <Tag color="blue">{plannedTrip.preferences}</Tag>
                  </div>
                </div>
              )}
            </Space>
          </Card>

          {plannedTrip.daily_itineraries
            .sort((a, b) => a.day_number - b.day_number)
            .map((itinerary) => renderDayItinerary(itinerary))}
        </div>
      )}
    </div>
  );
};

export default PlanPage;
