import React, { useState, useEffect } from 'react';
import {
  Card,
  List,
  Tag,
  Button,
  message,
  Spin,
  Empty,
  Popconfirm,
  Typography,
  Space,
  Pagination,
} from 'antd';
import {
  HistoryOutlined,
  DeleteOutlined,
  EyeOutlined,
  EnvironmentOutlined,
  CalendarOutlined,
  MoneyCollectOutlined,
  CarOutlined,
  ClockCircleOutlined,
} from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import type { TripListItem } from '@/types';
import { tripApi } from '@/services/api';

const { Title, Text } = Typography;

const HistoryPage: React.FC = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [trips, setTrips] = useState<TripListItem[]>([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [pageSize] = useState(10);

  const fetchTrips = async () => {
    setLoading(true);
    try {
      const response = await tripApi.getTrips(page, pageSize);
      setTrips(response.trips);
      setTotal(response.total);
    } catch (error) {
      console.error('Error fetching trips:', error);
      message.error('获取历史记录失败');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTrips();
  }, [page]);

  const handleDelete = async (id: number) => {
    try {
      await tripApi.deleteTrip(id);
      message.success('行程已删除');
      fetchTrips();
    } catch (error) {
      console.error('Error deleting trip:', error);
      message.error('删除失败，请稍后重试');
    }
  };

  const handleViewDetail = (id: number) => {
    navigate(`/trip/${id}`);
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

  return (
    <div className="card-container">
      <Card
        title={
          <Title level={4} style={{ margin: 0 }}>
            <HistoryOutlined style={{ marginRight: 8 }} />
            历史行程记录
          </Title>
        }
        extra={
          <Button onClick={fetchTrips} loading={loading}>
            刷新
          </Button>
        }
      >
        {loading && trips.length === 0 && (
          <div className="loading-container">
            <Spin size="large" />
          </div>
        )}

        {!loading && trips.length === 0 && (
          <div className="empty-container">
            <Empty
              image={Empty.PRESENTED_IMAGE_SIMPLE}
              description="暂无历史行程"
            >
              <Button type="primary" onClick={() => navigate('/')}>
                去创建行程
              </Button>
            </Empty>
          </div>
        )}

        {!loading && trips.length > 0 && (
          <>
            <List
              dataSource={trips}
              renderItem={(trip) => (
                <List.Item
                  className="history-card"
                  onClick={() => handleViewDetail(trip.id)}
                  actions={[
                    <Popconfirm
                      key="delete"
                      title="确定要删除这个行程吗？"
                      description="删除后无法恢复"
                      onConfirm={(e) => {
                        e?.stopPropagation();
                        handleDelete(trip.id);
                      }}
                      onCancel={(e) => e?.stopPropagation()}
                      okText="删除"
                      okType="danger"
                      cancelText="取消"
                    >
                      <Button
                        type="text"
                        danger
                        icon={<DeleteOutlined />}
                        onClick={(e) => e.stopPropagation()}
                      >
                        删除
                      </Button>
                    </Popconfirm>,
                    <Button
                      key="view"
                      type="link"
                      icon={<EyeOutlined />}
                      onClick={(e) => {
                        e.stopPropagation();
                        handleViewDetail(trip.id);
                      }}
                    >
                      查看详情
                    </Button>,
                  ]}
                >
                  <List.Item.Meta
                    title={
                      <Space size="middle">
                        <EnvironmentOutlined style={{ fontSize: 18, color: '#1890ff' }} />
                        <Text strong style={{ fontSize: 18 }}>
                          {trip.destination}
                        </Text>
                        <Tag color="blue">{trip.transportation}</Tag>
                      </Space>
                    }
                    description={
                      <Space wrap size="large" style={{ marginTop: 8 }}>
                        <Space>
                          <CalendarOutlined />
                          <Text type="secondary">{trip.days} 天</Text>
                        </Space>
                        <Space>
                          <MoneyCollectOutlined />
                          <Text type="secondary">预算 ¥{trip.budget.toLocaleString()}</Text>
                        </Space>
                        <Space>
                          <MoneyCollectOutlined style={{ color: '#ff4d4f' }} />
                          <Text type="secondary" style={{ color: '#ff4d4f' }}>
                            预估 ¥{trip.total_cost.toLocaleString()}
                          </Text>
                        </Space>
                        <Space>
                          <ClockCircleOutlined />
                          <Text type="secondary">{formatDate(trip.created_at)}</Text>
                        </Space>
                      </Space>
                    }
                  />
                </List.Item>
              )}
            />

            {total > pageSize && (
              <div style={{ textAlign: 'center', marginTop: 24 }}>
                <Pagination
                  current={page}
                  pageSize={pageSize}
                  total={total}
                  showSizeChanger={false}
                  showQuickJumper
                  showTotal={(totalNum) => `共 ${totalNum} 条记录`}
                  onChange={(newPage) => setPage(newPage)}
                />
              </div>
            )}
          </>
        )}
      </Card>
    </div>
  );
};

export default HistoryPage;
