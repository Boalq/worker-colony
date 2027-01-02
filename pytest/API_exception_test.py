import pytest

# Tests for non existing endpoints
@pytest.mark.parametrize("endpoint, path", [
    pytest.param("taskkk", "", id="task_endpoint_miss"),
    pytest.param("data", "", id="unknown_root_endpoint"),
    pytest.param("get_all_tasks", "database/", id="unknown_path")
])
def test_notfound_end_point(base_url, req_session, endpoint, path):
    resp = req_session.post(f"{base_url}/{path}{endpoint}")
    assert resp.status_code == 404

# Tests for invalid task id's
@pytest.mark.parametrize("task_id, status_code, expected_error", [
    pytest.param("abcsd", 400, "invalid", id="non_integer_value"), 
    pytest.param(-1, 400, "invalid", id="negative_value"),
    pytest.param(0, 400, "invalid", id="zero_value"),
    pytest.param(1.5, 400, "invalid", id="float_value"),
    pytest.param(99999999, 404, "not found", id="non_existent_task"),
    pytest.param(9223372036854775808, 400, "value out of range", id="integer_overflow")
])
def test_invalid_get_task_id(base_url, req_session, task_id, status_code, expected_error):
    resp = req_session.get(f"{base_url}/task/{task_id}")
    assert resp.status_code == status_code
    assert expected_error in resp.text.lower()

# Test invalid methods on valid endpoints
@pytest.mark.parametrize("method, path", [
    pytest.param("get", "/task", id="task_endpoint"),
    pytest.param("post", "/health", id="health_endpoint"),
    pytest.param("post", "/task/67", id="post_task_endpoint"),
])
def test_method_not_allowed(base_url, req_session, method, path):
    resp = req_session.request(method=method, url=f"{base_url}{path}")
    assert resp.status_code == 405
    assert "method not allowed" in resp.text.lower()
