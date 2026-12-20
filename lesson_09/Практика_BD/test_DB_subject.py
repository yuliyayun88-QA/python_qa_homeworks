from sqlalchemy import create_engine
from sqlalchemy.sql import text


db_connection_string = "postgresql://postgres:123@localhost:5432/QA_example"
db = create_engine(db_connection_string)


def test_db_connection():
    db = create_engine(db_connection_string)
    names = db.table_names()
    assert "subject" in names


def test_select():
    db = create_engine(db_connection_string)
    rows = db.execute(text("SELECT * FROM subject")).fetchall()
    row1 = rows[-1]

    assert row1["subject_title"] == "English"


def test_insert():
    db = create_engine(db_connection_string)
    max_id = db.execute(text("SELECT MAX(\"subject_id\") FROM subject")
                        ).scalar()
    sql = text("INSERT INTO subject(subject_id, subject_title) "
               "VALUES (:new_id, :new_name)")
    db.execute(sql, {"new_id": max_id + 1, "new_name": "new_subject"})

    row1 = db.execute(
        text("SELECT subject_title FROM subject WHERE subject_id = :id"),
        {"id": max_id + 1},
    ).fetchall()
    assert row1[0][0] == "new_subject"

# SELECT MAX(subject_id) FROM subject;
# INSERT INTO subject(subject_id, subject_title) VALUES (222, 'new_name')


def test_update():
    db = create_engine(db_connection_string)
    max_id = db.execute(text("SELECT MAX(\"subject_id\") FROM subject")
                        ).scalar()
    sql = text(
        "UPDATE subject SET subject_title = 'updated' WHERE subject_id = :id")
    db.execute(sql, {"id": max_id})

    rows = db.execute(
        text("SELECT subject_title FROM subject WHERE subject_id = :id"),
        {"id": max_id},
    ).fetchall()
    assert rows[0][0] == "updated"
# UPDATE subject SET subject_title = 'updated' WHERE "
# "subject_id = (SELECT MAX(subject_id) FROM subject)


def test_delete():
    db = create_engine(db_connection_string)
    max_id = db.execute(text(
        "SELECT MAX(\"subject_id\") FROM subject")).scalar()
    sql = text("DELETE FROM subject WHERE subject_id = :id")
    result = db.execute(sql, {"id": max_id})
    assert result.rowcount == 1, f"Удалено строк: {result.rowcount}"
    # Query returned successfully
# DELETE FROM subject WHERE subject_id = 222;
