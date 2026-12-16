from sqlalchemy import create_engine
from sqlalchemy.sql import text


class SubjectTable:
    __scripts = {
        "select": text("SELECT * FROM subject"),
        "delete_by_id": text(
            "DELETE FROM subject WHERE subject_id = :id_to_delete"),
        "insert_new": text(
            "INSERT INTO subject(\"subject_id\", \"subject_title\") "
            "VALUES (:ins_id, :ins_title)"),
        "get_max_id": text(
            "SELECT MAX(\"subject_id\") FROM subject"),
        "select_by_id": text(
            "SELECT subject_title FROM subject WHERE subject_id = :id"),
        "update": text(
            "UPDATE subject SET subject_title = :new_name WHERE "
            "subject_id = :id")
            }

    def __init__(self, connection_string):
        self.db = create_engine(connection_string)

    def get_subject(self):
        return self.db.execute(self.__scripts["select"]).fetchall()

    def delete_subject(self, id):
        self.db.execute(self.__scripts["delete_by_id"], id_to_delete=id)

    def create(self, new_id, new_name=""):
        self.db.execute(
            self.__scripts["insert_new"],
            ins_id=new_id,
            ins_title=new_name)

    def get_max_id(self):
        return self.db.execute(self.__scripts["get_max_id"]).scalar()

    def get_subject_by_id(self, id):
        return self.db.execute(
            self.__scripts["select_by_id"], id=id).fetchall()

    def get_update(self, id, new_name):
        self.db.execute(self.__scripts["update"], id=id, new_name=new_name)
        return self.get_subject_by_id(id)
