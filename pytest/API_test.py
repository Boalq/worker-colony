import pytest
import requests

url = "http://localhost:8080"

@pytest.fixture(scope="module")
def post_req_task():
    resp = requests.post(f"{url}/task", data="Hello")

    global ID
    ID = resp.text[-2]
    
    yield resp
    resp.close()

@pytest.fixture(scope="module")
def get_req_task(post_req_task):
    resp = requests.get(f"{url}/task/{ID}")
    yield resp
    resp.close()

## Simple API tests
def test_post_task_empty(post_req_task):
    print(post_req_task.text[-2])
    assert post_req_task.status_code == 202
    assert "ID:" in post_req_task.text

def test_get_task(get_req_task):
    assert get_req_task.status_code == 200
    assert '"ID":' in get_req_task.text

def test_task_desc(get_req_task):
    assert get_req_task.status_code == 200
    assert "Hello" in get_req_task.text