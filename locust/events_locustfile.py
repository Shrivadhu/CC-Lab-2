from locust import HttpUser, task, constant
import random

class EventsUser(HttpUser):
    # Constant wait gives more predictable load
    wait_time = constant(1)

    def on_start(self):
        # Reuse user instead of hardcoding every request
        self.user = f"locust_user_{random.randint(1, 1000)}"

    @task
    def view_events(self):
        with self.client.get(
            "/events",
            params={"user": self.user},
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Failed to load events")