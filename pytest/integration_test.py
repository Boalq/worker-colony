import pytest
import requests

url = "http://localhost:8080"

## Simple request functions towards a localhost instance
def post_req_task():
    resp = requests.post(f"{url}/task")
    return resp.status_code, resp.text

def get_req_task():
    resp = requests.get(f"{url}/task/1")
    return resp.status_code, resp.text

## Simple integration tests
def test_post_task():
    code, body = post_req_task()
    assert code == 202
    assert body.find("ID:") != -1

def test_get_task():
    code, body = get_req_task()
    assert code == 200
    assert body.find('"ID":') != -1