@echo off
echo Starting Sentiment Analysis Web App...
echo.

cd /d "C:\Users\Joshua Ean\Downloads\datasets\ML_Sentiment_App"

echo Current directory: %CD%
echo.

echo Checking if model files exist...
@REM if exist "best_sentiment_model.obj" (
@REM     echo ✓ best_sentiment_model.obj found
@REM ) else (
@REM     echo ✗ best_sentiment_model.obj NOT found
@REM     pause
@REM     exit /b 1
@REM )

if exist "tfidf_vectorizer.obj" (
    echo ✓ tfidf_vectorizer.obj found
) else (
    echo ✗ tfidf_vectorizer.obj NOT found
    pause
    exit /b 1
)

echo.
echo Starting Flask application...
echo You can access the web app at: http://localhost:5000
echo Press Ctrl+C to stop the server.
echo.

"C:/Users/Joshua Ean/AppData/Local/Programs/Python/Python313/python.exe" app.py

pause
