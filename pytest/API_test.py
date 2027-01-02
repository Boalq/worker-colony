import pytest
import re
import json

# Post task with different payloads
@pytest.fixture(scope="module", params=[
    pytest.param("Hello", id="ascii_string"), 
    pytest.param("", id="empty_string"), 
    pytest.param("hä hallöle", id="umlaut_string"),
    pytest.param('Hello "people" \n ngl', id="escape_char_string")
])
def post_req_task(base_url, req_session, request):
    resp = req_session.post(f"{base_url}/task", data=request.param.encode("utf-8"))

    match = re.search(r"ID:\s*(\d+)", resp.text)
    assert match is not None
    ID = int(match.group(1))

    yield {"resp": resp, "ID": ID, "Payload": request.param}
    resp.close()

@pytest.fixture(scope="module")
def get_req_task(post_req_task, base_url, req_session):
    resp = req_session.get(f"{base_url}/task/{post_req_task["ID"]}")
    yield resp
    resp.close()

## Simple API tests
def test_post_task(post_req_task):
    assert post_req_task["resp"].status_code == 202
    assert "ID:" in post_req_task["resp"].text

def test_get_task(get_req_task, post_req_task):
    assert get_req_task.status_code == 200
    
    data = json.loads(get_req_task.text)
    assert data["ID"] == post_req_task["ID"]

def test_check_task_description(get_req_task, post_req_task):
    assert get_req_task.status_code == 200

    data = json.loads(get_req_task.text)
    assert data["Description"] == post_req_task["Payload"]

## Other foundational Endpoints
def test_health_endpoint(base_url, req_session):
    resp = req_session.get(f"{base_url}/health")
    assert resp.status_code == 200