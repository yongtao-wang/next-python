from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Dict

from ..database import get_db, User
from .auth import get_current_user

router = APIRouter()


@router.get("/apps")
async def get_dashboard_apps(current_user: User = Depends(get_current_user)):
    # Mock data for dashboard apps
    apps = [
        {
            "id": 1,
            "name": "Analytics",
            "description": "View your website analytics",
            "icon": "📊",
            "url": "/analytics",
            "color": "bg-blue-500"
        },
        {
            "id": 2,
            "name": "User Management",
            "description": "Manage your users",
            "icon": "👥",
            "url": "/users",
            "color": "bg-green-500"
        },
        {
            "id": 3,
            "name": "Settings",
            "description": "Configure your account",
            "icon": "⚙️",
            "url": "/settings",
            "color": "bg-purple-500"
        },
        {
            "id": 4,
            "name": "Reports",
            "description": "Generate reports",
            "icon": "📄",
            "url": "/reports",
            "color": "bg-orange-500"
        },
        {
            "id": 5,
            "name": "Billing",
            "description": "Manage your subscription",
            "icon": "💳",
            "url": "/billing",
            "color": "bg-red-500"
        },
        {
            "id": 6,
            "name": "Support",
            "description": "Get help and support",
            "icon": "🎧",
            "url": "/support",
            "color": "bg-indigo-500"
        }
    ]

    return {"apps": apps}


@router.get("/stats")
async def get_dashboard_stats(current_user: User = Depends(get_current_user)):
    # Mock dashboard statistics
    stats = {
        "total_users": 1247,
        "active_sessions": 89,
        "revenue": 15420.50,
        "growth": 12.5
    }

    return {"stats": stats}
