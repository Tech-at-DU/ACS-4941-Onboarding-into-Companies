import os
import tempfile
import unittest

from hoardly import db


class FreshDatabaseTest(unittest.TestCase):
    """Gives each test its own seeded database in a temp folder."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_db = os.environ.get("HOARDLY_DB")
        os.environ["HOARDLY_DB"] = os.path.join(self._tmp.name, "test.db")
        db.init()
        db.seed()

    def tearDown(self):
        if self._old_db is None:
            os.environ.pop("HOARDLY_DB", None)
        else:
            os.environ["HOARDLY_DB"] = self._old_db
        self._tmp.cleanup()
