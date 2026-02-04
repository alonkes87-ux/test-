@echo off
echo ============================================
echo    Product Launch Agent - AUTO-FILLER
echo ============================================
echo.
echo This will open a browser and auto-fill your
echo product info on each platform.
echo.
echo Make sure you edited "my_product.json" first!
echo.

python -m product_launch_agent.automation.autofill

if %errorlevel% neq 0 (
    echo.
    echo ERROR: Something went wrong.
    echo Make sure you ran INSTALL_WINDOWS.bat first.
)

echo.
pause
