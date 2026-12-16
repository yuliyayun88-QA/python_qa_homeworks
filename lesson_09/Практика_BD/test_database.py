from sqlalchemy import create_engine

from sqlalchemy.sql import text


db_connection_string = "postgresql://qa:skyqa@139.100.217.192:5432/x_clients"
db = create_engine(db_connection_string)


def test_db_connection():
    db = create_engine(db_connection_string)
    names = db.table_names()
    assert names[1] == 'app_users'
    # assert "app_users" in names


def test_select():
    db = create_engine(db_connection_string)
    rows = db.execute("SELECT * FROM company").fetchall()
    row1 = rows[-1]

    # assert row1[0] == 841
    assert row1["name"] == "SQL School"


def test_select_1_row():
    db = create_engine(db_connection_string)
    sql_statement = text("SELECT * FROM company WHERE id =  :company_id")
    rows = db.execute(sql_statement, {"company_id": 1}).fetchall()

    assert len(rows) == 1
    assert rows[0]["name"] == "QA Студия 'ТестировщикЪ'"


def test_select_1_row_with_2_filters():
    db = create_engine(db_connection_string)
    sql_statement = text("SELECT * FROM company "
                         "WHERE \"is_active\" = :is_active AND id >= :id")
    my_params = {
        'id': 113,
        'is_active': True
    }
    rows = db.execute(
        sql_statement, my_params).fetchall()
    # {"id": 113, "is_active": True}).fetchall()

    #assert len(rows) == 345


def test_insert():
    db = create_engine(db_connection_string)
    sql = text("INSERT INTO company(\"name\") VALUES (:new_name)")
    db.execute(sql, {"new_name": "Skypro123"})


def test_update():
    db = create_engine(db_connection_string)
    sql = text("UPDATE company SET description = :descr WHERE id = :id")
    params = {
        'descr': 'New descr123',
        'id': 852
    }
    db.execute(sql, params)


def test_delete():
    db = create_engine(db_connection_string)
    sql = text("DELETE FROM company WHERE id = :id")
    db.execute(sql, {"id": 852})
