from locust import HttpUser, task, constant
import random

class MyEventsUser(HttpUser):
    wait_time = constant(1)

    def on_start(self):
        # Simulate multiple distinct users
        self.user = f"locust_user_{random.randint(1, 1000)}"

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            params={"user": self.user},
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Failed to load my events")