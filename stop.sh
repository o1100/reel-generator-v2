#!/bin/bash

# Podcast Clip Generator - Stop Script
# Gracefully stops both backend and frontend services

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PID_FILE="$PROJECT_ROOT/.pids"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}   Podcast Clip Generator - Shutdown                    ${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

# Check if PID file exists
if [ ! -f "$PID_FILE" ]; then
    print_error "No PID file found. Services may not be running."
    print_info "Searching for running processes..."

    # Try to find processes by name
    BACKEND_PIDS=$(pgrep -f "uvicorn main:app")
    FRONTEND_PIDS=$(pgrep -f "next dev")

    if [ -n "$BACKEND_PIDS" ] || [ -n "$FRONTEND_PIDS" ]; then
        print_info "Found running processes. Attempting to stop..."

        if [ -n "$BACKEND_PIDS" ]; then
            echo "$BACKEND_PIDS" | xargs kill 2>/dev/null
            print_success "Stopped backend processes"
        fi

        if [ -n "$FRONTEND_PIDS" ]; then
            echo "$FRONTEND_PIDS" | xargs kill 2>/dev/null
            print_success "Stopped frontend processes"
        fi
    else
        print_info "No running processes found."
    fi

    exit 0
fi

# Read PIDs from file
source "$PID_FILE"

STOPPED=0

# Stop backend
if [ -n "$BACKEND_PID" ]; then
    if ps -p $BACKEND_PID > /dev/null 2>&1; then
        print_info "Stopping backend (PID: $BACKEND_PID)..."
        kill $BACKEND_PID 2>/dev/null

        # Wait for graceful shutdown
        sleep 2

        # Force kill if still running
        if ps -p $BACKEND_PID > /dev/null 2>&1; then
            print_info "Force stopping backend..."
            kill -9 $BACKEND_PID 2>/dev/null
        fi

        print_success "Backend stopped"
        STOPPED=$((STOPPED + 1))
    else
        print_info "Backend not running (PID: $BACKEND_PID)"
    fi
fi

# Stop frontend
if [ -n "$FRONTEND_PID" ]; then
    if ps -p $FRONTEND_PID > /dev/null 2>&1; then
        print_info "Stopping frontend (PID: $FRONTEND_PID)..."
        kill $FRONTEND_PID 2>/dev/null

        # Wait for graceful shutdown
        sleep 2

        # Force kill if still running
        if ps -p $FRONTEND_PID > /dev/null 2>&1; then
            print_info "Force stopping frontend..."
            kill -9 $FRONTEND_PID 2>/dev/null
        fi

        print_success "Frontend stopped"
        STOPPED=$((STOPPED + 1))
    else
        print_info "Frontend not running (PID: $FRONTEND_PID)"
    fi
fi

# Also try to kill any remaining processes
print_info "Cleaning up any remaining processes..."
pkill -f "uvicorn main:app" 2>/dev/null || true
pkill -f "next dev" 2>/dev/null || true

# Remove PID file
rm -f "$PID_FILE"

echo ""
if [ $STOPPED -gt 0 ]; then
    print_success "All services stopped successfully!"
else
    print_info "No services were running."
fi

echo ""
