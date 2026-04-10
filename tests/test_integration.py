"""Integration tests for FastAPI endpoints using AAA pattern"""

from src import app as app_module


class TestGetActivities:
    """Tests for GET /activities endpoint"""
    
    def test_get_activities_returns_all_activities(self, client, clean_activities):
        # ARRANGE - setup is handled by fixtures
        
        # ACT
        response = client.get("/activities")
        
        # ASSERT
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        assert "Chess Club" in data
        assert "Programming Class" in data
        assert "Gym Class" in data
    
    def test_get_activities_includes_activity_details(self, client, clean_activities):
        # ARRANGE
        expected_activity = "Chess Club"
        
        # ACT
        response = client.get("/activities")
        data = response.json()
        
        # ASSERT
        assert expected_activity in data
        activity = data[expected_activity]
        assert "description" in activity
        assert "schedule" in activity
        assert "max_participants" in activity
        assert "participants" in activity


class TestSignupForActivity:
    """Tests for POST /activities/{activity_name}/signup endpoint"""
    
    def test_signup_success_adds_participant(self, client, clean_activities):
        # ARRANGE
        activity_name = "Programming Class"
        email = "newstudent@mergington.edu"
        
        # ACT
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 200
        assert response.json()["message"] == f"Signed up {email} for {activity_name}"
        # Verify participant was added to the activity
        assert email in app_module.activities[activity_name]["participants"]
    
    def test_signup_duplicate_email_returns_400(self, client, clean_activities):
        # ARRANGE
        activity_name = "Chess Club"
        email = "michael@mergington.edu"  # Already registered
        
        # ACT
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 400
        assert response.json()["detail"] == "Student already signed up"
    
    def test_signup_nonexistent_activity_returns_404(self, client, clean_activities):
        # ARRANGE
        activity_name = "Nonexistent Club"
        email = "student@mergington.edu"
        
        # ACT
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 404
        assert response.json()["detail"] == "Activity not found"
    
    def test_signup_multiple_students_same_activity(self, client, clean_activities):
        # ARRANGE
        activity_name = "Programming Class"
        email1 = "student1@mergington.edu"
        email2 = "student2@mergington.edu"
        
        # ACT
        response1 = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email1}
        )
        response2 = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email2}
        )
        
        # ASSERT
        assert response1.status_code == 200
        assert response2.status_code == 200
        assert email1 in app_module.activities[activity_name]["participants"]
        assert email2 in app_module.activities[activity_name]["participants"]


class TestUnregisterFromActivity:
    """Tests for DELETE /activities/{activity_name}/unregister endpoint"""
    
    def test_unregister_success_removes_participant(self, client, clean_activities):
        # ARRANGE
        activity_name = "Chess Club"
        email = "michael@mergington.edu"
        assert email in app_module.activities[activity_name]["participants"]
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 200
        assert response.json()["message"] == f"Unregistered {email} from {activity_name}"
        assert email not in app_module.activities[activity_name]["participants"]
    
    def test_unregister_nonexistent_participant_returns_400(self, client, clean_activities):
        # ARRANGE
        activity_name = "Programming Class"
        email = "notregistered@mergington.edu"
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 400
        assert response.json()["detail"] == "Student not signed up"
    
    def test_unregister_nonexistent_activity_returns_404(self, client, clean_activities):
        # ARRANGE
        activity_name = "Nonexistent Club"
        email = "student@mergington.edu"
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 404
        assert response.json()["detail"] == "Activity not found"
    
    def test_unregister_leaves_other_participants(self, client, clean_activities):
        # ARRANGE
        activity_name = "Gym Class"
        email_to_remove = "john@mergington.edu"
        email_to_keep = "olivia@mergington.edu"
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email_to_remove}
        )
        
        # ASSERT
        assert response.status_code == 200
        assert email_to_remove not in app_module.activities[activity_name]["participants"]
        assert email_to_keep in app_module.activities[activity_name]["participants"]
