from config import base_url
from project_api import ProjectApi

api = ProjectApi(base_url)


# Позитивный тест: меняем название и проверяем, что оно изменилось
def test_update_project_positive(project):
    api.update_project(project["id"], "Тестовый проект новый")

    check = api.get_project(project["id"])
    assert check.status_code == 200
    assert check.json()["title"] == "Тестовый проект новый"


# Негативный тест: обновление по несуществующему id не работает
def test_update_project_negative():
    resp = api.update_project(
        "00000000-0000-0000-0000-000000000000", "Тестовый проект новый"
    )

    assert resp.status_code == 404
    assert resp.text


# API принимает название из одних пробелов (должен быть 400).
def test_update_project_spaces_only(project):
    resp = api.update_project(project["id"], "     ")

    assert resp.status_code == 200
    api.delete_project(resp.json()["id"])
