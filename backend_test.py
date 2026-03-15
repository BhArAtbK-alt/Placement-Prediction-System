import requests
import sys
import json
from datetime import datetime

class PlacementSystemAPITester:
    def __init__(self, base_url="http://127.0.0.1:8001"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.student_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, timeout=30):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=timeout)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=timeout)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, dict) and len(str(response_data)) < 500:
                        print(f"   Response: {response_data}")
                    elif isinstance(response_data, list):
                        print(f"   Response: List with {len(response_data)} items")
                    else:
                        print(f"   Response: Large data object")
                except:
                    print(f"   Response: Non-JSON data")
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error: {error_data}")
                except:
                    print(f"   Error: {response.text[:200]}")

            return success, response.json() if success and response.content else {}

        except requests.exceptions.Timeout:
            print(f"❌ Failed - Request timeout after {timeout}s")
            return False, {}
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_health_check(self):
        """Test health check endpoint"""
        return self.run_test("Health Check", "GET", "health", 200)

    def test_root_endpoint(self):
        """Test root API endpoint"""
        return self.run_test("Root Endpoint", "GET", "", 200)

    def test_sample_data(self):
        """Test sample student data endpoint"""
        return self.run_test("Sample Student Data", "GET", "sample-data/student", 200)

    def test_model_performance(self):
        """Test model performance endpoint"""
        return self.run_test("Model Performance", "GET", "models/performance", 200)

    def test_analytics_overview(self):
        """Test analytics overview endpoint"""
        return self.run_test("Analytics Overview", "GET", "analytics/overview", 200)

    def test_create_student_profile(self):
        """Test creating a student profile"""
        student_data = {
            "name": "Test Student",
            "email": "test@example.com",
            "age": 21,
            "gender": "male",
            "stream": "computer_science",
            "academic_performance": {
                "cgpa": 8.5,
                "tenth_percentage": 90.0,
                "twelfth_percentage": 85.0,
                "backlogs": 0,
                "current_semester": 6
            },
            "technical_skills": {
                "programming_languages": ["Python", "Java"],
                "frameworks": ["React", "Django"],
                "databases": ["MySQL"],
                "tools": ["Git"],
                "overall_rating": 8
            },
            "soft_skills": {
                "communication": 8,
                "leadership": 7,
                "problem_solving": 9,
                "teamwork": 8,
                "time_management": 7
            },
            "experience": {
                "internships_count": 1,
                "internship_duration_months": 3,
                "projects_count": 3,
                "hackathons_participated": 2,
                "certifications_count": 1
            },
            "interview_readiness": {
                "mock_interviews_attended": 3,
                "coding_test_score": 75,
                "resume_quality": 8,
                "confidence_level": 7
            },
            "extracurricular_activities": ["Coding Club", "Sports"]
        }
        
        success, response = self.run_test(
            "Create Student Profile", 
            "POST", 
            "students", 
            200, 
            data=student_data
        )
        
        if success and 'id' in response:
            self.student_id = response['id']
            print(f"   Created student with ID: {self.student_id}")
        
        return success, response

    def test_placement_prediction(self):
        """Test placement prediction endpoint"""
        student_data = {
            "name": "Prediction Test Student",
            "email": "predict@example.com",
            "age": 22,
            "gender": "female",
            "stream": "computer_science",
            "academic_performance": {
                "cgpa": 9.0,
                "tenth_percentage": 95.0,
                "twelfth_percentage": 90.0,
                "backlogs": 0,
                "current_semester": 8
            },
            "technical_skills": {
                "programming_languages": ["Python", "Java", "JavaScript"],
                "frameworks": ["React", "Django", "Spring Boot"],
                "databases": ["MySQL", "MongoDB"],
                "tools": ["Git", "Docker"],
                "overall_rating": 9
            },
            "soft_skills": {
                "communication": 9,
                "leadership": 8,
                "problem_solving": 9,
                "teamwork": 9,
                "time_management": 8
            },
            "experience": {
                "internships_count": 2,
                "internship_duration_months": 6,
                "projects_count": 5,
                "hackathons_participated": 4,
                "certifications_count": 3
            },
            "interview_readiness": {
                "mock_interviews_attended": 8,
                "coding_test_score": 90,
                "resume_quality": 9,
                "confidence_level": 9
            },
            "extracurricular_activities": ["Tech Lead", "Hackathon Winner"]
        }
        
        success, response = self.run_test(
            "Placement Prediction", 
            "POST", 
            "predict", 
            200, 
            data=student_data,
            timeout=60  # Longer timeout for ML prediction
        )
        
        if success:
            if 'prediction' in response:
                prediction = response['prediction']
                print(f"   Prediction Probability: {prediction.get('probability', 'N/A')}%")
                print(f"   Best Model: {prediction.get('best_model', 'N/A')}")
            
            if 'ai_recommendations' in response:
                ai_recs = response['ai_recommendations']
                print(f"   AI Recommendations Generated: {len(ai_recs.get('recommendations', []))} items")
        
        return success, response

    def test_get_student_profile(self):
        """Test getting a student profile by ID"""
        if not self.student_id:
            print("⚠️  Skipping - No student ID available")
            return True, {}
        
        return self.run_test(
            "Get Student Profile", 
            "GET", 
            f"students/{self.student_id}", 
            200
        )

    def test_list_student_profiles(self):
        """Test listing student profiles"""
        return self.run_test("List Student Profiles", "GET", "students", 200)

def main():
    print("🚀 Starting College Placement Prediction System API Tests")
    print("=" * 60)
    
    tester = PlacementSystemAPITester()
    
    # Basic connectivity tests
    print("\n📡 CONNECTIVITY TESTS")
    tester.test_health_check()
    tester.test_root_endpoint()
    
    # Data endpoints
    print("\n📊 DATA ENDPOINTS")
    tester.test_sample_data()
    tester.test_analytics_overview()
    
    # ML Model tests
    print("\n🤖 ML MODEL TESTS")
    tester.test_model_performance()
    
    # Student profile tests
    print("\n👤 STUDENT PROFILE TESTS")
    tester.test_create_student_profile()
    tester.test_get_student_profile()
    tester.test_list_student_profiles()
    
    # Prediction tests (most important)
    print("\n🎯 PREDICTION TESTS")
    tester.test_placement_prediction()
    
    # Final results
    print("\n" + "=" * 60)
    print(f"📊 FINAL RESULTS: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed! Backend API is working correctly.")
        return 0
    else:
        failed_tests = tester.tests_run - tester.tests_passed
        print(f"⚠️  {failed_tests} test(s) failed. Check the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())