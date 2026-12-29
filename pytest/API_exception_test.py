import pytest
import requests

@pytest.fixture()
def notfound_end_point(base_url, req_session):
    resp = req_session.post(f"{base_url}/taskkk")
    yield resp
    resp.close()

@pytest.fixture()
def notfound_task_get(base_url, req_session):
    resp = req_session.get(f"{base_url}/task/99")
    yield resp
    resp.close()

@pytest.fixture()
def unallowed_method_task_post(base_url, req_session):
    resp = req_session.get(f"{base_url}/task")
    yield resp
    resp.close()

def test_notfound_end_point(notfound_end_point):
    assert notfound_end_point.status_code == 404

def test_notfound_task(notfound_task_get):
    assert "Task Not Found" in notfound_task_get.text

def test_unallowed_method_task_post(unallowed_method_task_post):
    assert unallowed_method_task_post.status_code == 405