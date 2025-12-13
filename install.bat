@echo off
echo ============================================================
echo   BINANCE FUTURES TRADING BOT - INSTALLATION SCRIPT
echo ============================================================
echo.

echo Step 1: Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from python.org
    pause
    exit /b 1
)
python --version
echo.

echo Step 2: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Step 3: Creating .env file...
if exist .env (
    echo .env file already exists, skipping...
) else (
    copy .env.example .env
    echo .env file created from template
    echo.
    echo IMPORTANT: Edit .env file and add your Binance Testnet credentials!
    echo Get them from: https://testnet.binancefuture.com
)
echo.

echo Step 4: Running setup verification...
python setup_test.py
if errorlevel 1 (
    echo.
    echo [WARNING] Setup verification found issues
    echo Please fix them before running the bot
) else (
    echo.
    echo ============================================================
    echo   INSTALLATION COMPLETE!
    echo ============================================================
    echo.
    echo To run the bot: python main.py
)
echo.
pause
