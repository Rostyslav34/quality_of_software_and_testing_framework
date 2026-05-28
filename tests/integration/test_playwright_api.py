import pytest

def test_playwright_builtin_api_get(api_request_context):

    response = api_request_context.get("/users/2")
    assert response.ok
    
    json_data = response.json()
    assert json_data["id"] == 2
    assert "name" in json_data