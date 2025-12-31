#!/bin/bash
# Deployment script for M6r Portfolio

echo "🚀 M6r Portfolio Deployment"
echo "============================"

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f .env ]; then
    echo "⚠️  Creating .env file..."
    echo "FLASK_ENV=production" > .env
    echo "DEBUG=False" >> .env
fi

# Run migrations if needed (future use)
# echo "🗄️  Running database migrations..."
# flask db upgrade

# Start the application
echo "✅ Starting M6r Portfolio..."
gunicorn -w 4 -b 0.0.0.0:5000 app:app
