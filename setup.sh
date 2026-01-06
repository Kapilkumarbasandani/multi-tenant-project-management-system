#!/bin/bash

echo "========================================"
echo "Project Management System Setup"
echo "========================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed"
    echo "Please install Docker from https://www.docker.com/get-started"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "ERROR: Docker Compose is not installed"
    echo "Please install Docker Compose"
    exit 1
fi

echo "Step 1: Building Docker containers..."
echo ""
docker-compose build

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build Docker containers"
    exit 1
fi

echo ""
echo "Step 2: Starting services..."
echo ""
docker-compose up -d

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to start services"
    exit 1
fi

echo ""
echo "Step 3: Waiting for database to be ready..."
sleep 10

echo ""
echo "Step 4: Running database migrations..."
docker-compose exec -T backend python manage.py migrate

echo ""
echo "Step 5: Creating sample data..."
docker-compose exec -T backend python create_sample_data.py

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Your Project Management System is ready!"
echo ""
echo "Frontend:  http://localhost:3000"
echo "Backend:   http://localhost:8000"
echo "GraphQL:   http://localhost:8000/graphql/"
echo ""
echo "Organization slugs to use:"
echo "  - tech-innovations"
echo "  - creative-studios"
echo ""
echo "To create a superuser for admin access, run:"
echo "  docker-compose exec backend python manage.py createsuperuser"
echo ""
echo "To stop the application:"
echo "  docker-compose down"
echo ""

# Try to open browser (works on macOS and most Linux)
if command -v open &> /dev/null; then
    echo "Opening frontend in browser..."
    sleep 3
    open http://localhost:3000
elif command -v xdg-open &> /dev/null; then
    echo "Opening frontend in browser..."
    sleep 3
    xdg-open http://localhost:3000
fi
