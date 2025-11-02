#!/bin/bash

# Quick start script for running the API with uv

# Check if .env exists
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  Please edit .env and add your OPENAI_API_KEY"
    echo ""
    exit 1
fi

# Check if OPENAI_API_KEY is set
source .env
if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "your_openai_api_key_here" ]; then
    echo "⚠️  Please set your OPENAI_API_KEY in .env file"
    exit 1
fi

echo "Starting Podcast Clip Generator API..."
echo "API will be available at http://localhost:8000"
echo "Docs available at http://localhost:8000/docs"
echo ""

uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
