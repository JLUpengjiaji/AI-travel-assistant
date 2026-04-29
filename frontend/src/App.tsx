import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { Layout, Menu } from 'antd';
import {
  HomeOutlined,
  HistoryOutlined,
  CompassOutlined,
} from '@ant-design/icons';
import { useNavigate, useLocation } from 'react-router-dom';
import PlanPage from './pages/PlanPage';
import HistoryPage from './pages/HistoryPage';
import DetailPage from './pages/DetailPage';

const { Header, Content, Sider } = Layout;

const App: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const menuItems = [
    {
      key: '/',
      icon: <HomeOutlined />,
      label: '创建行程',
    },
    {
      key: '/history',
      icon: <HistoryOutlined />,
      label: '历史记录',
    },
  ];

  const handleMenuClick = ({ key }: { key: string }) => {
    navigate(key);
  };

  const selectedKey = location.pathname === '/' ? '/' : 
                       location.pathname.startsWith('/history') ? '/history' : 
                       location.pathname;

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Header
        style={{
          display: 'flex',
          alignItems: 'center',
          background: 'linear-gradient(90deg, #1890ff 0%, #36cfc9 100%)',
        }}
      >
        <CompassOutlined style={{ fontSize: 24, color: '#fff', marginRight: 12 }} />
        <h1 style={{ color: '#fff', margin: 0, fontSize: 20 }}>AI 旅行规划助手</h1>
      </Header>
      <Layout>
        <Sider width={200} theme="light">
          <Menu
            mode="inline"
            selectedKeys={[selectedKey === '/' ? '/' : '/history']}
            items={menuItems}
            onClick={handleMenuClick}
            style={{ height: '100%', borderRight: 0 }}
          />
        </Sider>
        <Layout>
          <Content className="page-container">
            <Routes>
              <Route path="/" element={<PlanPage />} />
              <Route path="/history" element={<HistoryPage />} />
              <Route path="/trip/:id" element={<DetailPage />} />
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </Content>
        </Layout>
      </Layout>
    </Layout>
  );
};

export default App;
