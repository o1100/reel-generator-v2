#!/bin/bash

# Podcast Clip Generator - Logs Viewer
# View logs from backend and/or frontend

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_LOG="$PROJECT_ROOT/logs/backend.log"
FRONTEND_LOG="$PROJECT_ROOT/logs/frontend.log"

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
NC='\033[0m'

show_usage() {
    echo "Usage: ./logs.sh [backend|frontend|both]"
    echo ""
    echo "Options:"
    echo "  backend   - Show backend logs only"
    echo "  frontend  - Show frontend logs only"
    echo "  both      - Show both logs (default)"
    echo ""
    echo "Examples:"
    echo "  ./logs.sh           # Show both logs"
    echo "  ./logs.sh backend   # Show backend only"
    echo "  ./logs.sh frontend  # Show frontend only"
}

if [ "$1" == "-h" ] || [ "$1" == "--help" ]; then
    show_usage
    exit 0
fi

MODE="${1:-both}"

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}   Podcast Clip Generator - Logs                        ${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

case $MODE in
    backend)
        if [ -f "$BACKEND_LOG" ]; then
            echo -e "${GREEN}Backend logs:${NC}"
            echo ""
            tail -f "$BACKEND_LOG"
        else
            echo "Backend log file not found: $BACKEND_LOG"
            exit 1
        fi
        ;;
    frontend)
        if [ -f "$FRONTEND_LOG" ]; then
            echo -e "${GREEN}Frontend logs:${NC}"
            echo ""
            tail -f "$FRONTEND_LOG"
        else
            echo "Frontend log file not found: $FRONTEND_LOG"
            exit 1
        fi
        ;;
    both)
        if [ -f "$BACKEND_LOG" ] && [ -f "$FRONTEND_LOG" ]; then
            echo -e "${GREEN}Following both logs (Ctrl+C to stop):${NC}"
            echo ""
            tail -f "$BACKEND_LOG" "$FRONTEND_LOG"
        elif [ -f "$BACKEND_LOG" ]; then
            echo "Frontend log not found, showing backend only..."
            echo ""
            tail -f "$BACKEND_LOG"
        elif [ -f "$FRONTEND_LOG" ]; then
            echo "Backend log not found, showing frontend only..."
            echo ""
            tail -f "$FRONTEND_LOG"
        else
            echo "No log files found. Have you started the services?"
            exit 1
        fi
        ;;
    *)
        echo "Invalid option: $MODE"
        echo ""
        show_usage
        exit 1
        ;;
esac
