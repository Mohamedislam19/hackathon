#!/bin/bash

echo "================================"
echo "Hospital Resource Optimization"
echo "================================"
echo ""
echo "Starting Flask server..."
echo ""

# Activate virtual environment
source hospital_env/bin/activate

# Check if .env exists
if [ ! -f .env ]; then
    echo "ERROR: .env file not found!"
    echo "Please copy env_template.txt to .env and configure it."
    exit 1
fi

# Check if database is initialized
echo "Checking database..."

# Start Flask application
python app.py

