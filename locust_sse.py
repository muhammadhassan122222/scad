from locust import HttpUser, task, between
import random


class SSEUser(HttpUser):
    wait_time = between(2, 3)

    @task
    def receive_order_update(self):
        order_id = random.randint(1, 50)
        with self.client.get(
            f"/stream/{order_id}",
            stream=True,
            catch_response=True,
            timeout=10,
        ) as response:
            try:
                for line in response.iter_lines():
                    if line and line.startswith(b"data:"):
                        response.success()
                        break
                else:
                    response.failure("No SSE event received")
            except Exception as error:
                response.failure(str(error))
