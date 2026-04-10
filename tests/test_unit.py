"""Unit tests for business logic using AAA pattern"""


class TestDuplicateDetection:
    """Tests for duplicate participant detection"""
    
    def test_duplicate_email_detection(self, clean_activities):
        # ARRANGE
        email = "michael@mergington.edu"
        activity = clean_activities["Chess Club"]
        
        # ACT
        is_duplicate = email in activity["participants"]
        
        # ASSERT
        assert is_duplicate is True
    
    def test_new_email_not_detected_as_duplicate(self, clean_activities):
        # ARRANGE
        email = "newstudent@mergington.edu"
        activity = clean_activities["Chess Club"]
        
        # ACT
        is_duplicate = email in activity["participants"]
        
        # ASSERT
        assert is_duplicate is False
    
    def test_case_sensitive_email_comparison(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Chess Club"]
        registered_email = "michael@mergington.edu"
        uppercase_email = "MICHAEL@MERGINGTON.EDU"
        
        # ACT
        is_duplicate = uppercase_email in activity["participants"]
        
        # ASSERT
        # Should be False because Python's 'in' operator is case-sensitive
        assert is_duplicate is False


class TestParticipantManagement:
    """Tests for participant list management"""
    
    def test_add_participant_to_activity(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Programming Class"]
        email = "newstudent@mergington.edu"
        initial_count = len(activity["participants"])
        
        # ACT
        activity["participants"].append(email)
        
        # ASSERT
        assert len(activity["participants"]) == initial_count + 1
        assert email in activity["participants"]
    
    def test_remove_participant_from_activity(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Chess Club"]
        email = "michael@mergington.edu"
        initial_count = len(activity["participants"])
        
        # ACT
        activity["participants"].remove(email)
        
        # ASSERT
        assert len(activity["participants"]) == initial_count - 1
        assert email not in activity["participants"]
    
    def test_participant_list_order_preserved(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Gym Class"]
        new_email = "newstudent@mergington.edu"
        expected_order = activity["participants"] + [new_email]
        
        # ACT
        activity["participants"].append(new_email)
        
        # ASSERT
        assert activity["participants"] == expected_order
    
    def test_empty_activity_participant_list(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Programming Class"]
        
        # ACT
        participant_count = len(activity["participants"])
        
        # ASSERT
        assert participant_count == 0


class TestActivityStructure:
    """Tests for activity data structure validation"""
    
    def test_activity_has_required_fields(self, clean_activities):
        # ARRANGE
        required_fields = ["description", "schedule", "max_participants", "participants"]
        activity = clean_activities["Chess Club"]
        
        # ACT
        has_all_fields = all(field in activity for field in required_fields)
        
        # ASSERT
        assert has_all_fields is True
    
    def test_participants_is_list(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Chess Club"]
        
        # ACT
        is_list = isinstance(activity["participants"], list)
        
        # ASSERT
        assert is_list is True
    
    def test_max_participants_is_integer(self, clean_activities):
        # ARRANGE
        activity = clean_activities["Chess Club"]
        
        # ACT
        is_integer = isinstance(activity["max_participants"], int)
        
        # ASSERT
        assert is_integer is True
