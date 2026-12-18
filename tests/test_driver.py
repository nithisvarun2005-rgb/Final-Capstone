
import unittest
from decimal import Decimal
from unittest.mock import MagicMock, patch

from dao.DriverDAO import DriverDAO


class TestDriverDAO(unittest.TestCase):

    def setUp(self):
        self.dao = DriverDAO()

        self.connection = MagicMock()
        self.cursor = MagicMock()

        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.DriverDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.DriverDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.driver = MagicMock()

        self.driver.getDriverID.return_value = 1
        self.driver.getDriverName.return_value = "Arun"
        self.driver.getEmail.return_value = "arun@gmail.com"
        self.driver.getPhone.return_value = "9876543210"
        self.driver.getWalletBalance.return_value = "500.00"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    # Test 1: Add driver successfully
    def test_add_driver_success(self):
        result = self.dao.addDriver(self.driver)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 2: Reject negative wallet balance
    def test_add_driver_negative_wallet(self):
        self.driver.getWalletBalance.return_value = "-100"

        result = self.dao.addDriver(self.driver)

        self.assertFalse(result)
        self.cursor.execute.assert_not_called()
        self.connection.commit.assert_not_called()

    # Test 3: Reject invalid wallet balance
    def test_add_driver_invalid_wallet(self):
        self.driver.getWalletBalance.return_value = "invalid"

        result = self.dao.addDriver(self.driver)

        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    # Test 4: Retrieve all drivers
    def test_get_all_drivers(self):
        expected = [(1, "Arun"), (2, "Kumar")]
        self.cursor.fetchall.return_value = expected

        result = self.dao.getAllDrivers()

        self.assertEqual(result, expected)
        self.cursor.execute.assert_called_once_with(
            "SELECT * FROM Driver"
        )

    # Test 5: Retrieve driver by ID
    def test_get_driver_by_id(self):
        expected = (1, "Arun", "arun@gmail.com")
        self.cursor.fetchone.return_value = expected

        result = self.dao.getDriverById(1)

        self.assertEqual(result, expected)
        self.cursor.execute.assert_called_once_with(
            "SELECT * FROM Driver WHERE DriverID = ?",
            1
        )

    # Test 6: Update wallet balance successfully
    def test_update_wallet_success(self):
        self.cursor.rowcount = 1

        result = self.dao.updateWalletBalance(
            1,
            Decimal("750.00")
        )

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 7: Reject negative wallet update
    def test_update_wallet_negative(self):
        result = self.dao.updateWalletBalance(1, -100)

        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    # Test 8: Delete driver successfully
    def test_delete_driver_success(self):
        self.cursor.rowcount = 1

        result = self.dao.deleteDriver(1)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    # Test 9: Handle database connection failure
    def test_database_connection_failure(self):
        self.mock_db.return_value = None

        result = self.dao.getAllDrivers()

        self.assertEqual(result, [])

    # Test 10: Handle SQL execution failure
    def test_add_driver_database_error(self):
        self.cursor.execute.side_effect = Exception(
            "Database error"
        )

        result = self.dao.addDriver(self.driver)

        self.assertFalse(result)
        self.connection.rollback.assert_called_once()


if __name__ == "__main__":
    unittest.main()
