import requests

base_url = "http://139.100.217.192:8000"


def get_company_list(params_to_add=None):
    resp = requests.get(base_url + '/company/list', params=params_to_add)
    return resp.json()


def get_token(user='harrypotter', password='expelliarmus'):
    creds = {
        'username': user,
        'password': password
    }
    resp = requests.post(base_url + '/auth/login', json=creds)
    return resp.json()["user_token"]


def create_company(name, description=""):
    company = {
        "name": name,
        "description": description
    }
    resp = requests.post(base_url + '/company/create', json=company)
    return resp.json()


def test_simple_req():
    resp = requests.get(base_url+'/company/list')
    response_body = resp.json()
    first_company = response_body[0]
    assert first_company["name"] == "QA Студия 'ТестировщикЪ'"
    assert resp.status_code == 200
    assert resp.headers["Content-Type"] == "application/json"


def test_auth():
    token = get_token()
    assert token is not None


def test_get_companies():
    body = get_company_list()
    assert len(body) > 0


def test_get_active_companies():
    full_list = get_company_list()
    filtered_list = get_company_list(params_to_add={'active': 'true'})
    assert len(full_list) > len(filtered_list)


def test_add_new():
    # получить количество компаний до
    body = get_company_list()
    len_before = len(body)
    # создать новую компанию
    name = "AutoTEST"
    descr = "DESCR"
    response = (name, descr)
    # получить количество компаний после
    body = get_company_list()
    len_after = len(body)
    # проверить что кол-во компаний увеличилось на 1
    assert len_after - len_before == 1
    # проверить название и описание
    # assert body[-1]["name"] == name
    # assert body[-1]["description"] == descr
    # Найти добавленную компанию по id
    created_company_id = response.get('id')

    if created_company_id is None:
        print("ID не найден в ответе от сервера")
    else:
        print(f"ID созданной компании: {created_company_id}")
    added_company = next((company for company in body if company[
        "name"] == name and company["description"] == descr), None)

    # Проверить, что компания найдена и данные совпадают
    assert added_company is not None
    assert added_company["name"] == name
    assert added_company["description"] == descr
