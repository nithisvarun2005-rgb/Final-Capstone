
import unittest
from unittest.mock import MagicMock, patch

from dao.StationDAO import StationDAO


class TestStationDAO(unittest.TestCase):

    def setUp(self):
        self.dao = StationDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.StationDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.StationDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.station = MagicMock()
        self.station.getStationID.return_value = 1
        self.station.getStationName.return_value = "EV Station"
        self.station.getCity.return_value = "Coimbatore"
        self.station.getAddress.return_value = "Gandhipuram"
        self.station.getStatus.return_value = "Active"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_station_success(self):
        result = self.dao.addStation(self.station)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_add_station_database_error(self):
        self.cursor.execute.side_effect = Exception("Database error")
        result = self.dao.addStation(self.station)
        self.assertFalse(result)
        self.connection.rollback.assert_called_once()

    def test_get_all_stations(self):
        expected = [(1, "EV Station", "Coimbatore")]
        self.cursor.fetchall.return_value = expected
        self.assertEqual(self.dao.getAllStations(), expected)

    def test_get_station_by_id(self):
        expected = (1, "EV Station", "Coimbatore")
        self.cursor.fetchone.return_value = expected
        self.assertEqual(self.dao.getStationById(1), expected)

    def test_update_station_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updateStation(
            1, "Updated Station", "Chennai", "Anna Nagar", "Active"
        )
        self.assertTrue(result)
        self.mock_mongo.assert_called_once()

    def test_update_station_invalid_status(self):
        result = self.dao.updateStation(
            1, "Station", "Chennai", "Address", "Closed"
        )
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_delete_station_success(self):
        self.cursor.rowcount = 1
        result = self.dao.deleteStation(1)
        self.assertTrue(result)

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        self.assertEqual(self.dao.getAllStations(), [])


if __name__ == "__main__":
    unittest.main()
