import pytest
import requests

url = "http://localhost:8080"

@pytest.fixture(scope="module")
def notfound_end_point():
    resp = requests.post(f"{url}/taskkk")
    yield resp
    resp.close()

@pytest.fixture(scope="module")
def notfound_task_get():
    resp = requests.get(f"{url}/task/99")
    yield resp
    resp.close()

@pytest.fixture(scope="module")
def unallowed_method_task_post():
    resp = requests.get(f"{url}/task")
    yield resp
    resp.close()

def test_notfound_end_point(notfound_end_point):
    assert notfound_end_point.status_code == 404

def test_notfound_task(notfound_task_get):
    assert "Task Not Found" in notfound_task_get.text

def test_unallowed_method_task_post(unallowed_method_task_post):
    assert unallowed_method_task_post.status_code == 405