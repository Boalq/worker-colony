import pytest
import requests


@pytest.fixture(scope="module")
def post_req_task(base_url, req_session):
    resp = req_session.post(f"{base_url}/task", data="Hello")

    global ID
    ID = resp.text[-2]
    
    yield resp
    resp.close()

@pytest.fixture(scope="module")
def get_req_task(post_req_task, base_url, req_session):
    resp = req_session.get(f"{base_url}/task/{ID}")
    yield resp
    resp.close()

## Simple API tests
def test_post_task_empty(post_req_task):
    assert post_req_task.status_code == 202
    assert "ID:" in post_req_task.text

def test_get_task(get_req_task):
    assert get_req_task.status_code == 200
    assert '"ID":' in get_req_task.text

def test_task_desc(get_req_task):
    assert get_req_task.status_code == 200
    assert "Hello" in get_req_task.text