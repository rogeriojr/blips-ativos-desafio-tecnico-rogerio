@echo off
echo =======================================
echo Starting Lead Management API (Docker)
echo =======================================
echo.

echo Stopping any existing containers...
docker-compose down

echo.
echo Starting containers in detached mode...
docker-compose up -d --build

echo.
echo Waiting 10 seconds for services to initialize...
timeout /t 10

echo.
echo Check if containers are running:
docker-compose ps

echo.
echo Opening API Documentation (Swagger UI)...
start http://localhost:8000/docs

echo.
echo =======================================
echo API is READY! 
echo Access at: http://localhost:8000/docs
echo =======================================
pause
