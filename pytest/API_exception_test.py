def test_notfound_end_point(base_url, req_session):
    resp = req_session.post(f"{base_url}/taskkk")
    assert resp.status_code == 404

def test_notfound_task(base_url, req_session):
    resp = req_session.get(f"{base_url}/task/99999999")
    assert "Task Not Found" in resp.text
    assert resp.status_code == 404

def test_invalid_get_task_input(base_url, req_session):
    resp = req_session.get(f"{base_url}/task/abcsd")
    assert resp.status_code == 400

def test_negative_num_get_task_index(base_url, req_session):
    resp = req_session.get(f"{base_url}/task/-1")
    assert resp.status_code == 400

def test_zero_num_get_task_index(base_url, req_session):
    resp = req_session.get(f"{base_url}/task/0")
    assert resp.status_code == 400

def test_unallowed_method_task_post(base_url, req_session):
    resp = req_session.get(f"{base_url}/task")
    assert resp.status_code == 405