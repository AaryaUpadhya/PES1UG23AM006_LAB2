from locust import HttpUser, task, constant

class CheckoutUser(HttpUser):
    wait_time = constant(1)
    checkout_url = "/checkout"  # Precompute URL
    
    @task(5)
    def checkout(self):
        """Checkout operation with timeout"""
        self.client.get(self.checkout_url, timeout=5)
