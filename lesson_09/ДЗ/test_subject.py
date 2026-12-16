from subject_table import SubjectTable

db_connection_string = "postgresql://postgres:123@localhost:5432/QA_example"

db = SubjectTable(db_connection_string)


def test_get_subject():
    # Получаем список предметов из БД
    db_result = db.get_subject()
    assert len(db_result) > 0
    assert "subject_title" in db_result[0].keys()


def test__create_subject():
    # создаём предмет в БД
    max_id = db.get_max_id()
    new_name = "new_subject"
    new_id = max_id + 1
    db.create(new_id, new_name)
    row1 = db.get_subject_by_id(new_id)
    assert row1[0][0] == "new_subject"
    db.delete_subject(new_id)


def test__update_subject():
    # Меняем название и описание
    max_id = db.get_max_id()
    new_name = "new_subject"
    new_id = max_id + 1
    db.create(new_id, new_name)
    new_update_name = "Updated_subject"
    new_update_id = new_id
    db.get_update(new_update_id, new_update_name)
    updated = db.get_subject_by_id(new_update_id)
    assert updated[0][0] == "Updated_subject"
    db.delete_subject(new_update_id)


def test_delete():
    max_id = db.get_max_id()
    new_name = "new_subject"
    new_id = max_id + 1
    db.create(new_id, new_name)
    db.delete_subject(new_id)
    # Проверяем, что предмета нет в БД
    rows = db.get_subject_by_id(new_id)
    assert len(rows) == 0
