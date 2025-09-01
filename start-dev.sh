#!/bin/bash

# Development start script
# Run this to start both backend and frontend in development mode

echo "🚀 Starting Next Python Application in Development Mode..."

# Function to cleanup background processes
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Start backend
echo "📱 Starting Backend (FastAPI)..."
cd backend
source .venv/bin/activate 2>/dev/null || echo "Virtual environment not found. Run setup.sh first."
python run.py &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start frontend
echo "🌐 Starting Frontend (Next.js)..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Both services are starting up..."
echo ""
echo "🌐 Frontend: http://localhost:3000"
echo "📱 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both services"

# Wait for background processes
wait
