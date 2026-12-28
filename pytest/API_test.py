import pytest
import requests

url = "http://localhost:8080"

@pytest.fixture(scope="module")
def post_req_task():
    resp = requests.post(f"{url}/task")
    yield resp
    resp.close()

@pytest.fixture(scope="module")
def get_req_task(post_req_task):
    resp = requests.get(f"{url}/task/1")
    yield resp
    resp.close()

## Simple API tests
def test_post_task(post_req_task):
    assert post_req_task.status_code == 202
    assert "ID:" in post_req_task.text

def test_get_task(get_req_task):
    assert get_req_task.status_code == 200
    assert '"ID":' in get_req_task.text