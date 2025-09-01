import pytest


def test_get_dashboard_apps_authenticated(authenticated_client):
    """Test getting dashboard apps when authenticated"""
    response = authenticated_client.get("/dashboard/apps")
    
    assert response.status_code == 200
    data = response.json()
    assert "apps" in data
    assert isinstance(data["apps"], list)
    assert len(data["apps"]) > 0
    
    # Check app structure
    app = data["apps"][0]
    assert "id" in app
    assert "name" in app
    assert "description" in app
    assert "icon" in app
    assert "url" in app
    assert "color" in app


def test_get_dashboard_apps_unauthenticated(client):
    """Test getting dashboard apps without authentication"""
    response = client.get("/dashboard/apps")
    
    assert response.status_code == 403  # Should require authentication


def test_get_dashboard_stats_authenticated(authenticated_client):
    """Test getting dashboard stats when authenticated"""
    response = authenticated_client.get("/dashboard/stats")
    
    assert response.status_code == 200
    data = response.json()
    assert "stats" in data
    
    stats = data["stats"]
    assert "total_users" in stats
    assert "active_sessions" in stats
    assert "revenue" in stats
    assert "growth" in stats
    
    # Check that values are numbers
    assert isinstance(stats["total_users"], int)
    assert isinstance(stats["active_sessions"], int)
    assert isinstance(stats["revenue"], (int, float))
    assert isinstance(stats["growth"], (int, float))


def test_get_dashboard_stats_unauthenticated(client):
    """Test getting dashboard stats without authentication"""
    response = client.get("/dashboard/stats")
    
    assert response.status_code == 403  # Should require authentication


def test_dashboard_apps_content(authenticated_client):
    """Test that dashboard apps contain expected content"""
    response = authenticated_client.get("/dashboard/apps")
    data = response.json()
    apps = data["apps"]
    
    # Check that we have the expected apps
    app_names = [app["name"] for app in apps]
    expected_apps = ["Analytics", "User Management", "Settings", "Reports", "Billing", "Support"]
    
    for expected_app in expected_apps:
        assert expected_app in app_names
    
    # Check that each app has valid properties
    for app in apps:
        assert len(app["name"]) > 0
        assert len(app["description"]) > 0
        assert len(app["icon"]) > 0
        assert app["url"].startswith("/")
        assert app["color"].startswith("bg-")
