from config import base_url
from project_api import ProjectApi

api = ProjectApi(base_url)


# Позитивный тест: создание проекта
def test_create_project_positive():
    resp = api.create_project("Тестовый проект")

    assert resp.status_code == 201
    assert "id" in resp.json()

    # Удаляем проект, чтобы не оставлять тестовые данные
    api.delete_project(resp.json()["id"])


# Негативный тест: без названия проект не создаётся
def test_create_project_negative():
    resp = api.create_project()

    assert resp.status_code == 400
    assert resp.text, "title should not be empty"
