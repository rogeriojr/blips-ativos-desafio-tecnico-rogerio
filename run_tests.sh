#!/bin/bash

echo "========================================="
echo "Lead Management API - Test Runner"
echo "========================================="
echo ""

echo "Installing test dependencies..."
pip install -r requirements-dev.txt

echo ""
echo "Running tests with coverage..."
pytest --cov=app --cov-report=term-missing --cov-report=html -v

echo ""
echo "========================================="
echo "Test execution completed!"
echo "Coverage report generated in htmlcov/"
echo "========================================="
