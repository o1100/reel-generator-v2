#!/bin/bash

# Podcast Clip Generator - Startup Script
# Starts both backend (FastAPI) and frontend (Next.js)

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$PROJECT_ROOT/backend"
FRONTEND_DIR="$PROJECT_ROOT/frontend"
PID_FILE="$PROJECT_ROOT/.pids"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print colored output
print_info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# Print header
echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}   Podcast Clip Generator - Startup                     ${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

# Check if already running
if [ -f "$PID_FILE" ]; then
    print_warning "Services may already be running. Run ./stop.sh first if you want to restart."
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
    rm -f "$PID_FILE"
fi

# Check directories exist
print_info "Checking project structure..."

if [ ! -d "$BACKEND_DIR" ]; then
    print_error "Backend directory not found: $BACKEND_DIR"
    exit 1
fi

if [ ! -d "$FRONTEND_DIR" ]; then
    print_error "Frontend directory not found: $FRONTEND_DIR"
    exit 1
fi

print_success "Project structure verified"

# Check backend dependencies
print_info "Checking backend dependencies..."

if [ ! -d "$BACKEND_DIR/.venv" ]; then
    print_warning "Backend virtual environment not found. Running uv sync..."
    cd "$BACKEND_DIR"
    uv sync
    cd "$PROJECT_ROOT"
fi

# Check if .env exists
if [ ! -f "$BACKEND_DIR/.env" ]; then
    print_error "Backend .env file not found!"
    print_info "Please create $BACKEND_DIR/.env with your OPENAI_API_KEY"
    print_info "Example: cp $BACKEND_DIR/.env.example $BACKEND_DIR/.env"
    exit 1
fi

# Check OPENAI_API_KEY
source "$BACKEND_DIR/.env"
if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "your_openai_api_key_here" ]; then
    print_error "OPENAI_API_KEY not set in $BACKEND_DIR/.env"
    exit 1
fi

print_success "Backend dependencies verified"

# Check frontend dependencies
print_info "Checking frontend dependencies..."

if [ ! -d "$FRONTEND_DIR/node_modules" ]; then
    print_warning "Frontend dependencies not installed. Running npm install..."
    cd "$FRONTEND_DIR"
    npm install
    cd "$PROJECT_ROOT"
fi

# Check if frontend .env.local exists
if [ ! -f "$FRONTEND_DIR/.env.local" ]; then
    print_warning "Frontend .env.local not found. Creating from example..."
    cp "$FRONTEND_DIR/.env.example" "$FRONTEND_DIR/.env.local"
fi

print_success "Frontend dependencies verified"

# Check for FFmpeg
print_info "Checking for FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    print_warning "FFmpeg not found. Video processing may not work."
    print_info "Install with: brew install ffmpeg (macOS) or apt install ffmpeg (Linux)"
else
    print_success "FFmpeg found"
fi

echo ""
print_info "Starting services..."
echo ""

# Start backend
print_info "Starting backend API (FastAPI)..."
cd "$BACKEND_DIR"

# Create log directory
mkdir -p "$PROJECT_ROOT/logs"

# Start backend with uv in background
uv run uvicorn main:app --host 0.0.0.0 --port 8000 > "$PROJECT_ROOT/logs/backend.log" 2>&1 &
BACKEND_PID=$!
echo "BACKEND_PID=$BACKEND_PID" > "$PID_FILE"

# Wait a moment and check if backend started
sleep 2

if ps -p $BACKEND_PID > /dev/null; then
    print_success "Backend started (PID: $BACKEND_PID)"
    print_info "Backend URL: http://localhost:8000"
    print_info "Backend Docs: http://localhost:8000/docs"
else
    print_error "Backend failed to start. Check logs/backend.log"
    exit 1
fi

# Start frontend
cd "$FRONTEND_DIR"
print_info "Starting frontend (Next.js)..."

npm run dev > "$PROJECT_ROOT/logs/frontend.log" 2>&1 &
FRONTEND_PID=$!
echo "FRONTEND_PID=$FRONTEND_PID" >> "$PID_FILE"

# Wait a moment and check if frontend started
sleep 3

if ps -p $FRONTEND_PID > /dev/null; then
    print_success "Frontend started (PID: $FRONTEND_PID)"
    print_info "Frontend URL: http://localhost:3000"
else
    print_error "Frontend failed to start. Check logs/frontend.log"
    # Kill backend if frontend fails
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   All services started successfully!                   ${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${BLUE}URLs:${NC}"
echo -e "  Frontend:    ${GREEN}http://localhost:3000${NC}"
echo -e "  Backend API: ${GREEN}http://localhost:8000${NC}"
echo -e "  API Docs:    ${GREEN}http://localhost:8000/docs${NC}"
echo ""
echo -e "${BLUE}Logs:${NC}"
echo -e "  Backend:  tail -f logs/backend.log"
echo -e "  Frontend: tail -f logs/frontend.log"
echo ""
echo -e "${BLUE}Process IDs saved to:${NC} .pids"
echo ""
echo -e "${YELLOW}To stop all services:${NC} ./stop.sh"
echo -e "${YELLOW}To view logs:${NC} ./logs.sh"
echo ""
print_warning "Press Ctrl+C to stop monitoring (services will continue running)"
echo ""

# Follow logs
tail -f "$PROJECT_ROOT/logs/backend.log" "$PROJECT_ROOT/logs/frontend.log"
