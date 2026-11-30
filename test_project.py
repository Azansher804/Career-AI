# test_project.py - Test script to verify project imports and basic functionality
import sys
import os

# Add the project directory to path
sys.path.insert(0, r"D:\AI Projects\CareerAI")

# Test 1: Import database module
print("Test 1: Import database module")
try:
    import database
    database.init_db()
    print("  PASS: database module imported and init_db() works")
except Exception as e:
    print(f"  FAIL: {e}")

# Test 2: Import career_logic module
print("\nTest 2: Import career_logic module")
try:
    import career_logic
    # Test analyze_answers
    result = career_logic.analyze_answers(["cs", "cs", "both", "medical"])
    print(f"  PASS: analyze_answers() works, result: {result}")
    # Test get_career_recommendations
    recs = career_logic.get_career_recommendations(result)
    print(f"  PASS: get_career_recommendations() works, got {len(recs)} recommendations")
    # Test generate_feedback
    feedback = career_logic.generate_feedback(result)
    print(f"  PASS: generate_feedback() works: {feedback}")
except Exception as e:
    print(f"  FAIL: {e}")

# Test 3: Import university_data module
print("\nTest 3: Import university_data module")
try:
    import university_data
    print(f"  PASS: university_data module imported")
    print(f"  Universities in dataset: {len(university_data.UNIVERSITIES)}")
except Exception as e:
    print(f"  FAIL: {e}")

# Test 4: Test authenticate and register
print("\nTest 4: Test user authentication functions")
try:
    # Register a test user
    result = database.register_user("teststudent", "password123", "test@student.edu")
    if result:
        print(f"  PASS: register_user() worked, user ID: {result}")
        # Authenticate the user
        user_id = database.authenticate_user("teststudent", "password123")
        if user_id:
            print(f"  PASS: authenticate_user() worked, user ID: {user_id}")
            # Save a result
            save_id = database.save_result(user_id, "CS", {"cs": 80, "medical": 20})
            print(f"  PASS: save_result() worked, result ID: {save_id}")
            # Get results
            results = database.get_user_results(user_id)
            print(f"  PASS: get_user_results() worked, found {len(results)} results")
        else:
            print("  FAIL: authenticate_user() returned None")
    else:
        print("  FAIL: register_user() returned None")
    
    # Test authentication with wrong password
    user_id = database.authenticate_user("teststudent", "wrongpassword")
    if user_id is None:
        print("  PASS: authenticate_user() correctly rejected wrong password")
    else:
        print("  FAIL: authenticate_user() should have rejected wrong password")
    
    # Clean up test user
    import sqlite3
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username = 'teststudent'")
    conn.commit()
    conn.close()
    print("  PASS: Test user cleaned up")
except Exception as e:
    print(f"  FAIL: {e}")
    import traceback
    traceback.print_exc()

print("\n=== All tests completed ===")