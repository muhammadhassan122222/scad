from locust import HttpUser, task, between
import random


class BookingV1User(HttpUser):
    wait_time = between(1, 3)

    @task
    def create_booking_v1(self):
        self.client.post(
            "/v1/bookings",
            json={
                "student_id": random.randint(1, 600),
                "seat_id": random.randint(1, 100),
            },
        )


class BookingV2User(HttpUser):
    wait_time = between(1, 3)

    @task
    def create_booking_v2(self):
        self.client.post(
            "/v2/bookings",
            json={
                "student_id": random.randint(1, 600),
                "seat_id": random.randint(1, 100),
            },
        )
