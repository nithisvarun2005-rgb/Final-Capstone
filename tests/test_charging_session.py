
import unittest
from unittest.mock import MagicMock, patch

from dao.ChargingSessionDAO import ChargingSessionDAO


class TestChargingSessionDAO(unittest.TestCase):

    def setUp(self):
        self.dao = ChargingSessionDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.ChargingSessionDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.ChargingSessionDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.session = MagicMock()
        self.session.getSessionID.return_value = 1
        self.session.getReservationID.return_value = 10
        self.session.getStartTime.return_value = "2026-12-20 10:00"
        self.session.getEndTime.return_value = "2026-12-20 11:00"
        self.session.getEnergyConsumed.return_value = "25.5"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_session_success(self):
        result = self.dao.addChargingSession(self.session)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_add_session_negative_energy(self):
        self.session.getEnergyConsumed.return_value = "-5"
        result = self.dao.addChargingSession(self.session)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_add_session_invalid_energy(self):
        self.session.getEnergyConsumed.return_value = "invalid"
        result = self.dao.addChargingSession(self.session)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_get_all_sessions(self):
        expected = [(1, 10, "2026-12-20", "2026-12-20", 25.5)]
        self.cursor.fetchall.return_value = expected
        self.assertEqual(self.dao.getAllChargingSessions(), expected)

    def test_get_session_by_id(self):
        expected = (1, 10, 25.5)
        self.cursor.fetchone.return_value = expected
        self.assertEqual(self.dao.getChargingSessionById(1), expected)

    def test_update_energy_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updateEnergyConsumed(1, "40.5")
        self.assertTrue(result)
        self.mock_mongo.assert_called_once()

    def test_update_energy_negative(self):
        result = self.dao.updateEnergyConsumed(1, "-10")
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        result = self.dao.getAllChargingSessions()
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
