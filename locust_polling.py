from locust import HttpUser, task, between
import random


class PollingUser(HttpUser):
    wait_time = between(2, 3)

    @task
    def check_order_status(self):
        order_id = random.randint(1, 50)
        self.client.get(f"/status/{order_id}")
