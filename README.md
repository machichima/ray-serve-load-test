# README

Usage:

1. Install ray and locust with `uv pip install ray[serve] locust`
2. Start ray serve with `python run_local_serve.py`
    - service is at port `8000`
3. Start locust to send requset to port `8000`
    - `locust -f ./locust_example.py --host http://localhost:8000/`
4. Get into locust to perform load test
