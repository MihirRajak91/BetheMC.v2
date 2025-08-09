import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "Pokemon" in data["message"]

def test_docs_endpoint():
    """Test that API docs are accessible in development"""
    response = client.get("/docs")
    # Should return 200 in development mode
    assert response.status_code in [200, 404]  # 404 if DEBUG=False

class TestAuthentication:
    """Test authentication endpoints"""
    
    def test_register_endpoint_exists(self):
        """Test that register endpoint exists"""
        response = client.post("/api/auth/register", json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword123",
            "profile": {
                "trainer_name": "TestTrainer"
            }
        })
        # Should fail due to missing database, but endpoint should exist
        assert response.status_code in [422, 500, 503]  # Various expected errors without DB
    
    def test_login_endpoint_exists(self):
        """Test that login endpoint exists"""
        response = client.post("/api/auth/login", data={
            "email": "test@example.com", 
            "password": "testpassword123"
        })
        # Should fail due to missing database, but endpoint should exist
        assert response.status_code in [422, 500, 503]  # Various expected errors without DB

class TestGameEndpoints:
    """Test game-related endpoints"""
    
    def test_session_endpoint_requires_auth(self):
        """Test that session creation requires authentication"""
        response = client.post("/api/game/session")
        assert response.status_code == 401  # Unauthorized
    
    def test_sessions_endpoint_requires_auth(self):
        """Test that getting sessions requires authentication"""
        response = client.get("/api/game/sessions")
        assert response.status_code == 401  # Unauthorized

class TestStoryEndpoints:
    """Test story-related endpoints"""
    
    def test_generate_endpoint_requires_auth(self):
        """Test that story generation requires authentication"""
        response = client.post("/api/story/generate", json={
            "user_id": "test",
            "session_id": "test", 
            "current_context": {}
        })
        assert response.status_code == 401  # Unauthorized
    
    def test_choice_endpoint_requires_auth(self):
        """Test that choice submission requires authentication"""
        response = client.post("/api/story/choice", json={
            "chapter_number": 1,
            "choice_data": {
                "scene_id": "test",
                "scene_name": "test",
                "prompt": "test",
                "available_choices": ["choice1"],
                "selected_choice": "choice1", 
                "choice_index": 0
            }
        })
        assert response.status_code == 401  # Unauthorized

if __name__ == "__main__":
    pytest.main([__file__])
