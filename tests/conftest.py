import pytest
from fastapi.testclient import TestClient
from src import app as app_module
from src.app import app


@pytest.fixture
def client():
    """Provide a TestClient for API testing"""
    return TestClient(app)


@pytest.fixture
def clean_activities(monkeypatch):
    """
    Fixture that provides clean test activities data.
    Isolates each test from others by replacing the global activities dict.
    """
    test_activities = {
        "Chess Club": {
            "description": "Learn strategies and compete in chess tournaments",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["michael@mergington.edu"]
        },
        "Programming Class": {
            "description": "Learn programming fundamentals and build software projects",
            "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
            "max_participants": 20,
            "participants": []
        },
        "Gym Class": {
            "description": "Physical education and sports activities",
            "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
            "max_participants": 30,
            "participants": ["john@mergington.edu", "olivia@mergington.edu"]
        }
    }
    
    # Replace the activities dict in the app module
    monkeypatch.setattr(app_module, "activities", test_activities)
    
    return test_activities
