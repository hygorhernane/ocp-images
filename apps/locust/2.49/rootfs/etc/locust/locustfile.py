from locust import HttpUser, between, task


class Visitor(HttpUser):
    """Example: opens the first page, waits one to three seconds, again."""
    wait_time = between(1, 3)

    @task
    def first_page(self):
        self.client.get("/")
