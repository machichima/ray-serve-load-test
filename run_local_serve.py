#!/usr/bin/env python3
"""
Run Ray Serve locally without Kubernetes
"""
import ray
from ray import serve
from local_serve_app import app

# Start Ray locally
# Adjust num_cpus based on your machine (default is to use all available)
ray.init(num_cpus=6)  # Adjust this based on your machine

# Deploy the application
serve.run(app, name="stress_test_app", route_prefix="/")

print("Ray Serve is running!")
print("Access your service at: http://localhost:8000")
print("Dashboard available at: http://localhost:8265")
print("Press Ctrl+C to stop...")

# Keep the script running
import time
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping Ray Serve...")
    serve.shutdown()
    ray.shutdown()
