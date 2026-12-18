from decimal import Decimal, InvalidOperation

from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class DriverDAO:

    # Register a new driver
    def addDriver(self, driver):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                walletBalance = Decimal(str(driver.getWalletBalance()))

                if walletBalance < 0:
                    print("Wallet balance cannot be negative!")
                    return False

                query = """
                    INSERT INTO Driver
                    (DriverID, DriverName, Email, Phone, WalletBalance)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    driver.getDriverID(),
                    driver.getDriverName(),
                    driver.getEmail(),
                    driver.getPhone(),
                    walletBalance
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Driver Registered",
                    {
                        "driverID": driver.getDriverID(),
                        "driverName": driver.getDriverName(),
                        "email": driver.getEmail()
                    },
                    "Success"
                )

                print("Driver registered successfully!")
                return True

            except (InvalidOperation, TypeError, ValueError) as e:
                connection.rollback()
                print("Invalid wallet balance:", e)
                return False

            except Exception as e:
                connection.rollback()
                print("Error registering driver:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all drivers
    def getAllDrivers(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute("SELECT * FROM Driver")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving drivers:", e)
                return []

            finally:
                connection.close()

        return []

    # Search driver by ID
    def getDriverById(self, driverID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Driver WHERE DriverID = ?",
                    driverID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching driver:", e)
                return None

            finally:
                connection.close()

        return None

    # Update driver wallet balance
    def updateWalletBalance(self, driverID, amount):

        try:
            amount = Decimal(str(amount))

            if amount < 0:
                print("Wallet balance cannot be negative!")
                return False

        except (InvalidOperation, TypeError, ValueError):
            print("Invalid wallet amount!")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE Driver
                    SET WalletBalance = ?
                    WHERE DriverID = ?
                    """,
                    amount,
                    driverID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Wallet Balance Updated",
                        {
                            "driverID": driverID,
                            "newWalletBalance": str(amount)
                        },
                        "Success"
                    )

                    print("Wallet balance updated successfully!")
                    return True

                print("Driver not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error updating wallet balance:", e)
                return False

            finally:
                connection.close()

        return False

    # Delete driver
    def deleteDriver(self, driverID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM Driver WHERE DriverID = ?",
                    driverID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Driver Deleted",
                        {
                            "driverID": driverID
                        },
                        "Success"
                    )

                    print("Driver deleted successfully!")
                    return True

                print("Driver not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error deleting driver:", e)
                return False

            finally:
                connection.close()

        return False
