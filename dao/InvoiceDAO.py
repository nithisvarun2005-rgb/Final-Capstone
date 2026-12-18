from decimal import Decimal, InvalidOperation

from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class InvoiceDAO:

    # Generate invoice
    def addInvoice(self, invoice):
        connection = DBConnection.getConnection()

        if connection:
            try:
                amount = Decimal(str(invoice.getAmount()))

                if amount < 0:
                    print("Invoice amount cannot be negative!")
                    return False

                cursor = connection.cursor()

                query = """
                    INSERT INTO Invoice
                    (InvoiceID, SessionID, Amount, InvoiceDate, PaymentStatus)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    invoice.getInvoiceID(),
                    invoice.getSessionID(),
                    amount,
                    invoice.getInvoiceDate(),
                    invoice.getPaymentStatus()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Invoice Generated",
                    {
                        "invoiceID": invoice.getInvoiceID(),
                        "sessionID": invoice.getSessionID(),
                        "amount": str(amount),
                        "invoiceDate": str(invoice.getInvoiceDate()),
                        "paymentStatus": invoice.getPaymentStatus()
                    },
                    "Success"
                )

                print("Invoice generated successfully!")
                return True

            except (InvalidOperation, TypeError, ValueError) as e:
                connection.rollback()
                print("Invalid invoice amount:", e)
                return False

            except Exception as e:
                connection.rollback()
                print("Error generating invoice:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all invoices
    def getAllInvoices(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Invoice")
                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving invoices:", e)
                return []

            finally:
                connection.close()

        return []

    # Search invoice by ID
    def getInvoiceById(self, invoiceID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Invoice WHERE InvoiceID = ?",
                    invoiceID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching invoice:", e)
                return None

            finally:
                connection.close()

        return None

    # Retrieve invoice using session ID
    def getInvoiceBySession(self, sessionID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Invoice WHERE SessionID = ?",
                    sessionID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error retrieving session invoice:", e)
                return None

            finally:
                connection.close()

        return None

    # Update payment status (Paid is handled only by payInvoice)
    def updatePaymentStatus(self, invoiceID, paymentStatus):

        validStatuses = ["Pending", "Failed"]

        if paymentStatus not in validStatuses:
            print("Invalid payment status!")
            print("Use payInvoice() to mark an invoice as Paid.")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE Invoice
                    SET PaymentStatus = ?
                    WHERE InvoiceID = ?
                    """,
                    paymentStatus,
                    invoiceID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Invoice Payment Status Updated",
                        {
                            "invoiceID": invoiceID,
                            "paymentStatus": paymentStatus
                        },
                        "Success"
                    )

                    print("Payment status updated successfully!")
                    return True

                print("Invoice not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error updating payment status:", e)
                return False

            finally:
                connection.close()

        return False

    # Pay invoice using driver's wallet
    def payInvoice(self, invoiceID):

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                # Retrieve invoice details
                cursor.execute(
                    """
                    SELECT Amount, PaymentStatus, SessionID
                    FROM Invoice
                    WHERE InvoiceID = ?
                    """,
                    invoiceID
                )

                invoice = cursor.fetchone()

                if invoice is None:
                    print("Invoice not found!")
                    return False

                amount = Decimal(str(invoice[0]))
                paymentStatus = invoice[1]
                sessionID = invoice[2]

                if paymentStatus == "Paid":
                    print("Invoice is already paid!")
                    return False

                # Retrieve driver and wallet balance
                cursor.execute(
                    """
                    SELECT R.DriverID, D.WalletBalance
                    FROM ChargingSession CS
                    INNER JOIN Reservation R
                        ON CS.ReservationID = R.ReservationID
                    INNER JOIN Driver D
                        ON R.DriverID = D.DriverID
                    WHERE CS.SessionID = ?
                    """,
                    sessionID
                )

                driver = cursor.fetchone()

                if driver is None:
                    print("Driver information not found!")
                    return False

                driverID = driver[0]
                walletBalance = Decimal(str(driver[1]))

                # Check wallet balance
                if walletBalance < amount:
                    print("Insufficient wallet balance!")
                    return False

                # Calculate remaining balance
                newBalance = walletBalance - amount

                # Deduct wallet balance
                cursor.execute(
                    """
                    UPDATE Driver
                    SET WalletBalance = ?
                    WHERE DriverID = ?
                    """,
                    newBalance,
                    driverID
                )

                # Update invoice payment status
                cursor.execute(
                    """
                    UPDATE Invoice
                    SET PaymentStatus = 'Paid'
                    WHERE InvoiceID = ?
                    AND PaymentStatus <> 'Paid'
                    """,
                    invoiceID
                )

                if cursor.rowcount != 1:
                    raise Exception("Invoice payment update failed!")

                # Commit both updates together
                connection.commit()

                # Record payment in MongoDB
                MongoDBConnection.logActivity(
                    "Invoice Payment Successful",
                    {
                        "invoiceID": invoiceID,
                        "driverID": driverID,
                        "amount": str(amount),
                        "previousBalance": str(walletBalance),
                        "remainingBalance": str(newBalance)
                    },
                    "Success"
                )

                print("Payment successful!")
                print("Remaining Wallet Balance:", newBalance)

                return True

            except Exception as e:
                connection.rollback()
                print("Invoice payment failed:", e)
                return False

            finally:
                connection.close()

        return False
