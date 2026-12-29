import pytest
import requests
import dotenv
import os

dotenv.load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    url = os.getenv("TEST_URL")
    
    if url is None:
        url = "http://localhost:8080"

    return url

@pytest.fixture(scope="session")
def req_session():
    req_session = requests.Session()
    yield req_session
    req_session.close()