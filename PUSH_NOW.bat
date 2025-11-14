@echo off
echo ========================================
echo Push to GitHub - Personal Access Token
echo ========================================
echo.
echo This script will push all files to GitHub
echo (serviceAccountKey.json is excluded)
echo.
echo You need a GitHub Personal Access Token.
echo Get one at: https://github.com/settings/tokens
echo.
set /p TOKEN="Enter your Personal Access Token: "
echo.
echo Pushing to GitHub...
git push https://%TOKEN%@github.com/ajayyyy12/ainiform-thesiss.git main
echo.
if %ERRORLEVEL% EQU 0 (
    echo ✅ Successfully pushed to GitHub!
) else (
    echo ❌ Push failed. Check your token and try again.
)
pause

