@echo off
echo ============================================
echo    Product Launch Agent - INSTALLER
echo ============================================
echo.

echo Step 1: Installing Python packages...
pip install playwright
if %errorlevel% neq 0 (
    echo ERROR: pip failed. Make sure Python is installed and added to PATH.
    pause
    exit /b 1
)

echo.
echo Step 2: Installing browser for automation...
playwright install chromium

echo.
echo ============================================
echo    INSTALLATION COMPLETE!
echo ============================================
echo.
echo Next steps:
echo 1. Edit "my_product.json" with your product info
echo 2. Double-click "RUN_AUTOFILL.bat" to start
echo.
pause
