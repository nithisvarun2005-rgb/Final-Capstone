
import unittest
from unittest.mock import MagicMock, patch

from dao.ChargerDAO import ChargerDAO


class TestChargerDAO(unittest.TestCase):

    def setUp(self):
        self.dao = ChargerDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.ChargerDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.ChargerDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.charger = MagicMock()
        self.charger.getChargerID.return_value = 1
        self.charger.getStationID.return_value = 1
        self.charger.getConnectorTypeID.return_value = 1
        self.charger.getPowerRating.return_value = "50"
        self.charger.getChargerStatus.return_value = "Available"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_charger_success(self):
        result = self.dao.addCharger(self.charger)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_add_charger_negative_power(self):
        self.charger.getPowerRating.return_value = "-10"
        result = self.dao.addCharger(self.charger)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_add_charger_invalid_power(self):
        self.charger.getPowerRating.return_value = "invalid"
        result = self.dao.addCharger(self.charger)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_get_all_chargers(self):
        expected = [(1, 1, 1, 50, "Available")]
        self.cursor.fetchall.return_value = expected
        self.assertEqual(self.dao.getAllChargers(), expected)

    def test_get_charger_by_id(self):
        expected = (1, 1, 1, 50, "Available")
        self.cursor.fetchone.return_value = expected
        self.assertEqual(self.dao.getChargerById(1), expected)

    def test_update_charger_status_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updateChargerStatus(1, "Maintenance")
        self.assertTrue(result)
        self.mock_mongo.assert_called_once()

    def test_update_charger_invalid_status(self):
        result = self.dao.updateChargerStatus(1, "Broken")
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_delete_charger_success(self):
        self.cursor.rowcount = 1
        self.assertTrue(self.dao.deleteCharger(1))

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        self.assertEqual(self.dao.getAllChargers(), [])


if __name__ == "__main__":
    unittest.main()
