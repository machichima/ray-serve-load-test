import ray
from ray import serve
from starlette.requests import Request

@serve.deployment(num_replicas=1, max_ongoing_requests=1500)
class SimpleDeployment:
    def __init__(self):
        self.counter = 0

    async def __call__(self, request: Request):
        self.counter += 1
        return {
            "status": "ok",
            "counter": self.counter,
            "message": "processed"
        }

app = SimpleDeployment.options(ray_actor_options={"num_cpus": 6}).bind()
