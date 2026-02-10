#!/bin/bash

echo "🚀 Starting PowerPoint Generator Application"
echo "=============================================="
echo ""

# Check if we're in the right directory
if [ ! -f "fastapi_server.py" ]; then
    echo "❌ Error: Please run this script from the fastapi_ppt_gen directory"
    exit 1
fi

# Start backend server
echo "📦 Starting FastAPI Backend Server..."
python3 fastapi_server.py &
BACKEND_PID=$!
echo "✅ Backend server started (PID: $BACKEND_PID)"
echo "   API: http://localhost:8000"
echo "   Docs: http://localhost:8000/docs"
echo ""

# Wait a moment for backend to initialize
sleep 2

# Start frontend
echo "🎨 Starting React Frontend..."
cd frontend
npm start &
FRONTEND_PID=$!
echo "✅ Frontend starting (PID: $FRONTEND_PID)"
echo "   UI will open at: http://localhost:3000"
echo ""
echo "=============================================="
echo "✨ Application is running!"
echo ""
echo "Press Ctrl+C to stop both servers"
echo "=============================================="

# Wait for user interrupt
wait
