
import unittest
from unittest.mock import MagicMock, patch

from dao.ConnectorTypeDAO import ConnectorTypeDAO


class TestConnectorTypeDAO(unittest.TestCase):

    def setUp(self):
        self.dao = ConnectorTypeDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.ConnectorTypeDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.ConnectorTypeDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.connector = MagicMock()
        self.connector.getConnectorTypeID.return_value = 1
        self.connector.getConnectorName.return_value = "CCS2"
        self.connector.getDescription.return_value = "Fast charging"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_connector_type_success(self):
        result = self.dao.addConnectorType(self.connector)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_get_all_connector_types(self):
        expected = [(1, "CCS2")]
        self.cursor.fetchall.return_value = expected
        self.assertEqual(self.dao.getAllConnectorTypes(), expected)

    def test_get_connector_type_by_id(self):
        expected = (1, "CCS2")
        self.cursor.fetchone.return_value = expected
        self.assertEqual(self.dao.getConnectorTypeById(1), expected)

    def test_update_connector_type_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updateConnectorType(
            1, "CHAdeMO", "Updated description"
        )
        self.assertTrue(result)

    def test_delete_connector_type_success(self):
        self.cursor.rowcount = 1
        self.assertTrue(self.dao.deleteConnectorType(1))

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        self.assertEqual(self.dao.getAllConnectorTypes(), [])


if __name__ == "__main__":
    unittest.main()
