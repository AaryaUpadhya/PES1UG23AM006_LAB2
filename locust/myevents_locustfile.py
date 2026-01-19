from locust import HttpUser, task, constant

class MyEventsUser(HttpUser):
    wait_time = constant(1,4)
    myevents_url = "/my-events?user=locust_user"  
    
    @task(3)
    def view_my_events(self):
        """View user's events with timeout"""
        self.client.get(self.myevents_url, timeout=5)
