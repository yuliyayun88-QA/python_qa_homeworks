import requests

base_url = "http://139.100.217.192:8000"


def test_simple_req():
    resp = requests.get(base_url+'/company/list')
    response_body = resp.json()
    first_company = response_body[0]
    assert first_company["name"] == "QA Студия 'ТестировщикЪ'"
    assert resp.status_code == 200
    assert resp.headers["Content-Type"] == "application/json"


def test_auth():  # авторизация
    creds = {
        'username': 'harrypotter',
        'password': 'expelliarmus'
    }
    resp = requests.post(base_url+'/auth/login', json=creds)
    assert resp.json()["user_token"] is not None
    assert resp.status_code == 200


def test_create_company():  # Создание
    company = {
        "name": "Компания Копытца",
        "description": "Танки грязи не боятся",
        "is_active": True
        }
    resp = requests.post(base_url+'/company/create', json=company)
    assert resp.status_code == 201


def test_get_companies():
    resp = requests.get(base_url + '/company/list')
    body = resp.json()

    assert resp.status_code == 200
    assert len(body) > 0


def test_get_active_companies():
    # Получить список всех компаний
    resp = requests.get(base_url + '/company/list')
    full_list = resp.json()

    # Получить список активных компаний
    resp = requests.get(base_url + '/company/list?active=true')
    filtered_list = resp.json()

    # Проверить, что список всех компаний больше списка активных
    assert len(full_list) > len(filtered_list)
