import pytest
import requests
import dotenv
import os
import time

dotenv.load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    url = os.getenv("TEST_URL")
    
    if url is None:
        url = "http://localhost:8080"

    return url

@pytest.fixture(scope="session")
def check_health(base_url):
    deadline = time.monotonic() + 5

    while time.monotonic() < deadline: 
        try:
            resp = requests.get(f"{base_url}/health", timeout=1)
            if resp.status_code == 200:
                return
        except requests.RequestException:
            pass

        time.sleep(0.2)
    
    pytest.fail(f"{base_url}: Server is not running!")
    

@pytest.fixture(scope="session")
def req_session(check_health):
    req_session = requests.Session()
    yield req_session
    req_session.close()