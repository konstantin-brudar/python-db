class TestUsers:

    def test_empty_table(self, db_users):
        rows_number = db_users.count_rows()

        assert rows_number == 0, "Таблица users не пустая"

    def test_not_empty_table(self, db_users):
        db_users.create_user(username="Alice", email="alice@mail.com")
        db_users.create_user(username="Bob", email="bob@mail.com")

        rows_number = db_users.count_rows()

        assert rows_number == 2, "Таблица users не заполнена"
