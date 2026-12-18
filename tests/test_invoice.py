
import unittest
from unittest.mock import MagicMock, patch

from dao.InvoiceDAO import InvoiceDAO


class TestInvoiceDAO(unittest.TestCase):

    def setUp(self):
        self.dao = InvoiceDAO()
        self.connection = MagicMock()
        self.cursor = MagicMock()
        self.connection.cursor.return_value = self.cursor

        self.db_patch = patch(
            "dao.InvoiceDAO.DBConnection.getConnection",
            return_value=self.connection
        )
        self.mongo_patch = patch(
            "dao.InvoiceDAO.MongoDBConnection.logActivity"
        )

        self.mock_db = self.db_patch.start()
        self.mock_mongo = self.mongo_patch.start()

        self.invoice = MagicMock()
        self.invoice.getInvoiceID.return_value = 1
        self.invoice.getSessionID.return_value = 10
        self.invoice.getAmount.return_value = "500.00"
        self.invoice.getInvoiceDate.return_value = "2026-12-20"
        self.invoice.getPaymentStatus.return_value = "Pending"

    def tearDown(self):
        self.db_patch.stop()
        self.mongo_patch.stop()

    def test_add_invoice_success(self):
        result = self.dao.addInvoice(self.invoice)
        self.assertTrue(result)
        self.connection.commit.assert_called_once()

    def test_add_invoice_negative_amount(self):
        self.invoice.getAmount.return_value = "-100"
        result = self.dao.addInvoice(self.invoice)
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_get_all_invoices(self):
        expected = [(1, 10, 500, "Pending")]
        self.cursor.fetchall.return_value = expected
        self.assertEqual(self.dao.getAllInvoices(), expected)

    def test_get_invoice_by_id(self):
        expected = (1, 10, 500, "Pending")
        self.cursor.fetchone.return_value = expected
        self.assertEqual(self.dao.getInvoiceById(1), expected)

    def test_update_payment_status_rejects_paid(self):
        result = self.dao.updatePaymentStatus(1, "Paid")
        self.assertFalse(result)
        self.cursor.execute.assert_not_called()

    def test_update_payment_status_success(self):
        self.cursor.rowcount = 1
        result = self.dao.updatePaymentStatus(1, "Pending")
        self.assertTrue(result)

    def test_pay_invoice_insufficient_balance(self):
        self.cursor.fetchone.side_effect = [
            (500, "Pending", 10),
            (101, 100)
        ]

        result = self.dao.payInvoice(1)

        self.assertFalse(result)
        self.connection.commit.assert_not_called()

    def test_pay_invoice_success(self):
        self.cursor.fetchone.side_effect = [
            (500, "Pending", 10),
            (101, 1000)
        ]
        self.cursor.rowcount = 1

        result = self.dao.payInvoice(1)

        self.assertTrue(result)
        self.connection.commit.assert_called_once()
        self.mock_mongo.assert_called_once()

    def test_pay_missing_invoice(self):
        self.cursor.fetchone.return_value = None
        result = self.dao.payInvoice(999)
        self.assertFalse(result)

    def test_database_connection_failure(self):
        self.mock_db.return_value = None
        result = self.dao.getAllInvoices()
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
