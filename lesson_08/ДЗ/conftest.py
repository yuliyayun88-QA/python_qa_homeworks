import pytest

from config import base_url
from project_api import ProjectApi

api = ProjectApi(base_url)
counter = 0


@pytest.fixture()
def project():
    global counter
    counter += 1

    title = "Проект " + str(counter)
    resp = api.create_project(title)
    new_id = resp.json()["id"]

    yield {"id": new_id, "title": title}

    api.delete_project(new_id)
