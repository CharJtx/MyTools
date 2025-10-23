@echo off
echo ========================================
echo 二维码生成器启动脚本
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python，请先安装Python 3.7+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python已安装
echo.

REM 检查依赖包
echo 检查依赖包...
python -c "import PIL, qrcode" >nul 2>&1
if errorlevel 1 (
    echo ❌ 依赖包未安装，正在尝试安装...
    echo.
    echo 方法1: 使用自动安装脚本
    python install_dependencies.py
    echo.
    echo 方法2: 手动安装
    echo pip install -r requirements.txt
    echo.
    echo 安装完成后，请重新运行此脚本
    pause
    exit /b 1
)

echo ✅ 依赖包已安装
echo.

REM 询问是否创建演示Logo
set /p create_demo="是否创建彩色演示Logo？(y/N): "
if /i "%create_demo%"=="y" (
    echo 正在创建演示Logo...
    python demo_colorful_logo.py
    echo.
)

echo 正在启动二维码生成器...
python qr_generator.py

if errorlevel 1 (
    echo.
    echo ❌ 程序运行出错，请检查错误信息
    pause
)
