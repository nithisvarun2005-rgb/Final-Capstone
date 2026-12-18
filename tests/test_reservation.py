
import unittest
from unittest.mock import MagicMock, patch
from datetime import datetime, timedelta

from dao.ReservationDAO import ReservationDAO


class TestReservationDAO(unittest.TestCase):

    def setUp(self):
        self.dao = ReservationDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.ReservationDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.ReservationDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.reservation = MagicMock()

        start = datetime(2026, 12, 20, 10, 0)
        end = start + timedelta(hours=1)

        self.reservation.getReservationID.return_value = 1
        self.reservation.getDriverID.return_value = 101
        self.reservation.getVehicleID.return_value = 201
        self.reservation.getChargerID.return_value = 301
        self.reservation.getStartTime.return_value = start
        self.reservation.getEndTime.return_value = end
        self.reservation.getReservationStatus.return_value = "Confirmed"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_reservation_success(self):
        self.cursor.fetchone.side_effect = [("Available",), (0,)]
        result = self.dao.addReservation(self.reservation)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_reject_overlapping_reservation(self):
        self.cursor.fetchone.side_effect = [("Available",), (1,)]
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)
        self.connection.commit.assert_not_called()

    def test_reject_maintenance_charger(self):
        self.cursor.fetchone.return_value = ("Maintenance",)
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)

    def test_reject_missing_charger(self):
        self.cursor.fetchone.return_value = None
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)

    def test_reject_invalid_time_range(self):
        self.reservation.getEndTime.return_value = (
            self.reservation.getStartTime.return_value
        )
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_reject_invalid_reservation_status(self):
        self.reservation.getReservationStatus.return_value = "Unknown"
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)

    def test_update_reservation_status_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updateReservationStatus(1, "Completed")
        self.assertTrue(result)

    def test_cancel_reservation(self):
        self.cursor.rowcount = 1
        result = self.dao.cancelReservation(1)
        self.assertTrue(result)

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        result = self.dao.addReservation(self.reservation)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
