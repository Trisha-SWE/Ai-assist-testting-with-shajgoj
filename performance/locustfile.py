"""Bounded read-only workload for the approved VAmPI loopback instance."""
import os

from locust import HttpUser, LoadTestShape, between, task

from automation.local_api import ORIGIN, valid_payload


class VAmPIUser(HttpUser):
    host = ORIGIN
    wait_time = between(1, 2)

    def on_start(self):
        if self.host != ORIGIN:
            raise RuntimeError("Expected the fixed VAmPI loopback origin")
        self.client.trust_env = False

    @task
    def home(self):
        with self.client.get("/", timeout=3, allow_redirects=False, catch_response=True) as response:
            mime = response.headers.get("Content-Type", "").split(";", 1)[0].strip()
            if response.status_code != 200 or mime != "application/json":
                response.failure("Expected HTTP 200 and application/json")
                return
            try:
                payload = response.json()
            except ValueError:
                response.failure("Expected valid JSON")
                return
            if not valid_payload(payload):
                response.failure("Unexpected VAmPI home payload")


class LocalProfile(LoadTestShape):
    def tick(self):
        elapsed = self.get_run_time()
        if os.getenv("SHAJGOJ_LOCUST_PROFILE", "formal") == "smoke":
            return (1, 1) if elapsed < 8 else None
        if elapsed >= 30:
            return None
        return (1 if elapsed < 5 else 2), 1
