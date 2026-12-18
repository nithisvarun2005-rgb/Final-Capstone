
import unittest
from unittest.mock import MagicMock, patch

from dao.VehicleDAO import VehicleDAO


class TestVehicleDAO(unittest.TestCase):

    def setUp(self):
        self.dao = VehicleDAO()

        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.VehicleDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.VehicleDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.vehicle = MagicMock()
        self.vehicle.getVehicleID.return_value = 1
        self.vehicle.getDriverID.return_value = 101
        self.vehicle.getRegistrationNumber.return_value = "TN01AB1234"
        self.vehicle.getBrand.return_value = "Tata"
        self.vehicle.getModel.return_value = "Nexon EV"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    # Test 1: Add vehicle successfully
    def test_add_vehicle_success(self):
        result = self.dao.addVehicle(self.vehicle)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 2: Handle vehicle registration database error
    def test_add_vehicle_database_error(self):
        self.cursor.execute.side_effect = Exception("Database error")

        result = self.dao.addVehicle(self.vehicle)

        self.assertFalse(result)
        self.connection.rollback.assert_called_once()

    # Test 3: Retrieve all vehicles
    def test_get_all_vehicles(self):
        expected = [(1, 101, "TN01AB1234", "Tata", "Nexon EV")]
        self.cursor.fetchall.return_value = expected

        result = self.dao.getAllVehicles()

        self.assertEqual(result, expected)

    # Test 4: Retrieve vehicle by ID
    def test_get_vehicle_by_id(self):
        expected = (1, 101, "TN01AB1234", "Tata", "Nexon EV")
        self.cursor.fetchone.return_value = expected

        result = self.dao.getVehicleById(1)

        self.assertEqual(result, expected)

    # Test 5: Retrieve vehicles belonging to a driver
    def test_get_vehicles_by_driver(self):
        expected = [(1, 101, "TN01AB1234", "Tata", "Nexon EV")]
        self.cursor.fetchall.return_value = expected

        result = self.dao.getVehiclesByDriver(101)

        self.assertEqual(result, expected)

    # Test 6: Update vehicle successfully
    def test_update_vehicle_success(self):
        self.cursor.rowcount = 1

        result = self.dao.updateVehicle(
            1,
            "TN01AB5678",
            "Tata",
            "Nexon EV Max"
        )

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 7: Update vehicle that does not exist
    def test_update_vehicle_not_found(self):
        self.cursor.rowcount = 0

        result = self.dao.updateVehicle(
            999,
            "TN01AB5678",
            "Tata",
            "Nexon EV"
        )

        self.assertFalse(result)

    # Test 8: Delete vehicle successfully
    def test_delete_vehicle_success(self):
        self.cursor.rowcount = 1

        result = self.dao.deleteVehicle(1)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 9: Add vehicle connector successfully
    def test_add_vehicle_connector_success(self):
        result = self.dao.addVehicleConnector(1, 2)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 10: Retrieve vehicle connectors
    def test_get_vehicle_connectors(self):
        expected = [(1, "CCS2")]
        self.cursor.fetchall.return_value = expected

        result = self.dao.getVehicleConnectors(1)

        self.assertEqual(result, expected)

    # Test 11: Handle database connection failure
    def test_database_connection_failure(self):
        self.mock_db.return_value = None

        result = self.dao.getAllVehicles()

        self.assertEqual(result, [])

    # Test 12: Handle connector insertion database error
    def test_add_vehicle_connector_database_error(self):
        self.cursor.execute.side_effect = Exception("Database error")

        result = self.dao.addVehicleConnector(1, 2)

        self.assertFalse(result)
        self.connection.rollback.assert_called_once()


if __name__ == "__main__":
    unittest.main()
