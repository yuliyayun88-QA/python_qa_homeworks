import allure
from company_api import CompanyApi
from company_table import CompanyTable

api = CompanyApi("http://139.100.217.192:8000")
db = CompanyTable("postgresql://qa:skyqa@139.100.217.192:5432/x_clients")

@allure.epic("Компании")
@allure.title("Получение полного списка компаний")
@allure.feature("READ")
@allure.id("SkyPro-1")
@allure.story("Получение списка компаний")
@allure.suite("Тесты на работу с организациями")
def test_get_companies():
    # шаг 1 - получить список через api
    with allure.step("получить список через api"):
        api_result = api.get_company_list()

    # шаг 2 - получить список из БД
    with allure.step("получить список через DB"):
        db_result = db.get_companies()

    # проверить, что списки равны
    with allure.step("проверить что списк равныi"):
        assert len(api_result) == len(db_result)


# Проверка получения активных компаний
@allure.id("SkyPro-2")
@allure.story("Получение списка компаний")
@allure.feature("READ")
@allure.title("Получение  списка активных компаний")
@allure.description("Запрос омпании с параметром active = True")
def test_get_active_companies():
    filtered_list = api.get_company_list(params_to_add={"active": "true"})
    db_list = db.get_active_companies()

    assert len(filtered_list) == len(db_list)


@allure.id("SkyPro-3")
@allure.feature("CREATE")
@allure.story("Создание компании")
@allure.title("Создание компаний")
# Проверка добавления новой компании
def test_add_new():
    with allure.step("получить кол-во организаций ДО"):
        body = api.get_company_list()
        print(body[0])
        len_before = len(body)

    with allure.step("сОЗДАТЬ ОРГАНИЗАЦИЮ"):
        with allure.step("СГЕНЕРИРОВАТЬ НАЗВАНИЕ"):
            name = "Autotest"
            descr = "Descr"
        with allure.step("вызвать api метод для создания"):
            result = api.create_company(name, descr)
            print("Create result:", result)
            new_id = result["id"]

    with allure.step("получить кол-во организаций ПОСЛЕ"):
        body = api.get_company_list()
        print(body[0])
        len_after = len(body)

    with allure.step("удалить из БД"):
        db.delete(new_id)

    with allure.step("провееить что список ДО меньше списка ПОСЛЕ на 1"):
        assert len_after - len_before == 1

    found = False
    for company in body:
        # if company["id"] == new_id: - id при запросе через api нет
        if company["name"] == name and company["description"] == descr:
            found = True
            break

    assert found is True


@allure.id("SkyPro-4")
@allure.feature("READ")
@allure.story("Получение компании по id")
@allure.title("Получение  компаний по id")
def test_get_one_company():
    # подготовка
    name = "Skypro123"
    description = "descr123"
    db.create(name, description)
    max_id = db.get_max_id()

    # Получение компании
    new_company = api.get_company(max_id)

    # Удаление
    db.delete(max_id)

    # Проверим название, описание и статус новой компании
    assert new_company["name"] == name
    assert new_company["description"] == description
    assert new_company["is_active"] is True


@allure.id("SkyPro-5")
@allure.story("Доавляем в базу компаню Х")
@allure.feature("CREATE")
def test_edit():
    # Добавляем в бaзу компанию с названием Skypro123
    name = "Skypro123"
    db.create(name)
    max_id = db.get_max_id()

    # Меняем название и опсание компании
    new_name = "Updated123"
    new_descr = "_upd_123"
    edited = api.edit_company(max_id, new_name, new_descr)

    db.delete(max_id)

    # Проверяем, что название компании поменялось
    assert edited["name"] == new_name
    # Проверяем, что описание компании поменялось
    assert edited["description"] == new_descr


@allure.id("SkyPro-6")
@allure.feature("DELETE")
@allure.story("Удаляем компанию")
def test_delete():
    # добавили компанию через базу
    name = "Skypro_to_del"
    descr = "Delete me"
    db.create(name, descr)
    max_id = db.get_max_id()

    # Обращаемся к компании
    deleted = api.delete_company(max_id)

    assert deleted["company_id"] == max_id
    assert deleted["detail"] == "Компания успешно удалена"

    # проверили по ID, что компании нет в базе
    rows = db.get_company_by_id(max_id)
    assert len(rows) == 0


@allure.id("SkyPro-7")
@allure.story("Деактивируем компанию")
def test_deactivate():
    # Создаем компанию
    name = "Company to be deactivated"
    db.create(name)
    max_id = db.get_max_id()

    body = api.set_active_state(max_id, False)

    db.delete(max_id)
    # Проверяем, что у компании статус «неактивная»
    assert body["is_active"] is False


@allure.id("SkyPro-8")
@allure.story("Активируем компанию")
def test_deactivate_and_activate_back():
    name = "Company to be deactivated"
    db.create(name)
    max_id = db.get_max_id()

    # Деактивируем компанию с помощью параметра False
    api.set_active_state(max_id, False)
    # Активируем компанию с помощью параметра True
    body_a = api.set_active_state(max_id, True)
    db.delete(max_id)
    # Проверяем, что компания активная
    assert body_a["is_active"] is True
