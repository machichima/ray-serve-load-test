from locust import HttpUser, task, constant

class AppUser(HttpUser):
    wait_time = constant(0.1)  # 100ms wait between requests to prevent overwhelming Ray
    
    def on_start(self):
        """Called when a user starts"""
        self.client.verify = False  # Disable SSL verification if needed
    
    @task
    def test_endpoint(self):
        """Test the main fruit endpoint"""
        response = self.client.get("/")
        if response.status_code != 200:
            print(f"Error: {response.status_code} - {response.text}")
