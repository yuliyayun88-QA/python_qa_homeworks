from config import base_url
from project_api import ProjectApi

api = ProjectApi(base_url)


# Позитивный тест: получаем существующий проект по id
def test_get_project_positive(project):
    resp = api.get_project(project["id"])

    assert resp.status_code == 200
    assert "title" in resp.json()


# Негативный тест: проект с несуществующим id не находится
def test_get_project_negative():
    resp = api.get_project("00000000-0000-0000-0000-000000000000")

    assert resp.status_code == 404
    assert resp.text, "Проект не найден"
