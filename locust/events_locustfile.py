from locust import HttpUser, task, constant

class EventsUser(HttpUser):
    wait_time = constant(1,4)
    events_url = "/events?user=locust_user" 
    
    @task(3)  
    def view_events(self):
        self.client.get(self.events_url, timeout=5)
