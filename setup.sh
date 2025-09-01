#!/bin/bash

# Next Python Application Setup Script
# This script sets up both frontend and backend for development

echo "🚀 Setting up Next Python Full-Stack Application..."
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo -e "${RED}❌ UV is not installed. Please install it first:${NC}"
    echo "curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js is not installed. Please install Node.js 18+ first.${NC}"
    exit 1
fi

echo -e "${BLUE}📦 Setting up Backend...${NC}"
cd backend

# Create virtual environment and install dependencies
echo "Creating Python virtual environment..."
uv venv
source .venv/bin/activate

echo "Installing Python dependencies..."
uv sync

# Create database
echo "Setting up database..."
python create_database.py

echo -e "${GREEN}✅ Backend setup complete!${NC}"
echo ""

# Setup Frontend
echo -e "${BLUE}📦 Setting up Frontend...${NC}"
cd ../frontend

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install

echo -e "${GREEN}✅ Frontend setup complete!${NC}"
echo ""

# Back to root directory
cd ..

echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo ""
echo -e "${YELLOW}To start the application:${NC}"
echo ""
echo -e "${BLUE}Backend (Terminal 1):${NC}"
echo "cd backend"
echo "source .venv/bin/activate  # On Windows: .venv\\Scripts\\activate"
echo "python run.py"
echo ""
echo -e "${BLUE}Frontend (Terminal 2):${NC}"
echo "cd frontend"
echo "npm run dev"
echo ""
echo -e "${YELLOW}Then visit:${NC}"
echo "Frontend: http://localhost:3000"
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo -e "${GREEN}Happy coding! 🚀${NC}"
