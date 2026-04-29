@echo off
echo ============================================
echo 启动 AI 旅行规划助手 - 前端服务
echo ============================================
echo.

cd /d "%~dp0frontend"

echo 正在检查 Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Node.js，请先安装 Node.js
    echo 下载地址: https://nodejs.org/
    pause
    exit /b 1
)

echo Node.js 版本:
node --version
echo.

if not exist "node_modules" (
    echo 正在安装依赖...
    npm install
    if errorlevel 1 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo ============================================
echo 前端服务正在启动...
echo 访问地址: http://localhost:3000
echo ============================================
echo.

npm run dev

pause
