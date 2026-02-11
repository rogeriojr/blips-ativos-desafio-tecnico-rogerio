#!/bin/bash
echo "======================================="
echo "Starting Lead Management API (Docker)"
echo "======================================="
echo ""

echo "Stopping any existing containers..."
docker-compose down

echo ""
echo "Starting containers in detached mode..."
docker-compose up -d --build

echo ""
echo "Waiting 10 seconds for services to initialize..."
sleep 10

echo ""
echo "Check if containers are running:"
docker-compose ps

echo ""
echo "API is READY!"
echo "Access at: http://localhost:8000/docs"
echo ""
