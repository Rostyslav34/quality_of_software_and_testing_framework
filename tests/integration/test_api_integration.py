import pytest

def test_user_data_verification_integration(api_client):
    """Інтеграційний тест: Отворення профілю користувача та перевірка полей"""
    
    response = api_client.get("/users/2")
    
    # Перевіряємо статус успішності
    assert response.status_code == 200
    
    json_data = response.json()
    assert "id" in json_data
    assert json_data["id"] == 2
    assert "email" in json_data
    assert "username" in json_data