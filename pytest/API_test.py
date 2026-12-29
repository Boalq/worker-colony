import pytest
import re


@pytest.fixture(scope="module")
def post_req_task(base_url, req_session):
    resp = req_session.post(f"{base_url}/task", data="Hello")

    match = re.search(r"ID:\s*(\d+)", resp.text)
    assert match is not None
    ID = int(match.group(1))

    yield {"resp": resp, "ID": ID}
    resp.close()

@pytest.fixture(scope="module")
def get_req_task(post_req_task, base_url, req_session):
    resp = req_session.get(f"{base_url}/task/{post_req_task["ID"]}")
    yield resp
    resp.close()

## Simple API tests
def test_post_task_empty(post_req_task):
    assert post_req_task["resp"].status_code == 202
    assert "ID:" in post_req_task["resp"].text

def test_get_task(get_req_task):
    assert get_req_task.status_code == 200
    assert '"ID":' in get_req_task.text

def test_task_desc(get_req_task):
    assert get_req_task.status_code == 200
    assert "Hello" in get_req_task.text