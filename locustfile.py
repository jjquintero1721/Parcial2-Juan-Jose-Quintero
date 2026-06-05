from locust import HttpUser, task, between


class RechargeUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(3)
    def recharge_standard(self):
        self.client.post(
            "/recharge",
            json={"amount": 15000, "premium": False},
        )

    @task(2)
    def recharge_premium(self):
        self.client.post(
            "/recharge",
            json={"amount": 30000, "premium": True},
        )

    @task(1)
    def recharge_invalid(self):
        with self.client.post(
            "/recharge",
            json={"amount": 500},
            name="/recharge [invalid]",
            catch_response=True,
        ) as response:
            if response.status_code == 422:
                response.success()
