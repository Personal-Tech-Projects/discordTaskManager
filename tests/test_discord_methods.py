import pytest
import task_managerdb
import task_managerdb as db

class TestClass:
    def test_date_to_string(self):
        assert db.date_to_str(db.date(2025, 12, 18)) == "2025-12-18"

    def test_swap_assignments(self):
        date1= (2025, 12, 18)
        date2 = (2025, 12, 19)

        swapped_dates = db.swap_assignments(dog_walking, date1, date2)

        assert swapped_dates = (date2, date1)