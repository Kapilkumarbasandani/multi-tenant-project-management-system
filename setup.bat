@echo off
echo ========================================
echo Project Management System Setup
echo ========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker Desktop from https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo Step 1: Building Docker containers...
echo.
docker-compose build

if %errorlevel% neq 0 (
    echo ERROR: Failed to build Docker containers
    pause
    exit /b 1
)

echo.
echo Step 2: Starting services...
echo.
docker-compose up -d

if %errorlevel% neq 0 (
    echo ERROR: Failed to start services
    pause
    exit /b 1
)

echo.
echo Step 3: Waiting for database to be ready...
timeout /t 10 /nobreak

echo.
echo Step 4: Running database migrations...
docker-compose exec -T backend python manage.py migrate

echo.
echo Step 5: Creating sample data...
docker-compose exec -T backend python create_sample_data.py

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Your Project Management System is ready!
echo.
echo Frontend:  http://localhost:3000
echo Backend:   http://localhost:8000
echo GraphQL:   http://localhost:8000/graphql/
echo.
echo Organization slugs to use:
echo   - tech-innovations
echo   - creative-studios
echo.
echo To create a superuser for admin access, run:
echo   docker-compose exec backend python manage.py createsuperuser
echo.
echo To stop the application:
echo   docker-compose down
echo.
echo Opening frontend in browser...
timeout /t 3 /nobreak
start http://localhost:3000

pause
