@echo off
echo ============================================
echo 启动 AI 旅行规划助手 - 后端服务
echo ============================================
echo.

cd /d "%~dp0backend"

if not exist "venv" (
    echo 正在创建虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo 错误: 无法创建虚拟环境，请确保已安装 Python
        pause
        exit /b 1
    )
)

echo 正在激活虚拟环境...
call venv\Scripts\activate.bat

echo 正在安装依赖...
pip install -r requirements.txt -q
if errorlevel 1 (
    echo 错误: 依赖安装失败
    pause
    exit /b 1
)

echo.
echo ============================================
echo 后端服务正在启动...
echo 访问地址: http://127.0.0.1:8000
echo API文档:   http://127.0.0.1:8000/docs
echo ============================================
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
