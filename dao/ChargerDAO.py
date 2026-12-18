from decimal import Decimal, InvalidOperation

from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class ChargerDAO:

    # Add charger
    def addCharger(self, charger):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                powerRating = Decimal(str(charger.getPowerRating()))

                if powerRating <= 0:
                    print("Power rating must be greater than zero!")
                    return False

                query = """
                    INSERT INTO Charger
                    (ChargerID, StationID, ConnectorTypeID,
                     PowerRating, ChargerStatus)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    charger.getChargerID(),
                    charger.getStationID(),
                    charger.getConnectorTypeID(),
                    powerRating,
                    charger.getChargerStatus()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Charger Added",
                    {
                        "chargerID": charger.getChargerID(),
                        "stationID": charger.getStationID(),
                        "connectorTypeID": charger.getConnectorTypeID(),
                        "powerRating": str(powerRating),
                        "chargerStatus": charger.getChargerStatus()
                    },
                    "Success"
                )

                print("Charger added successfully!")
                return True

            except (InvalidOperation, TypeError, ValueError) as e:
                connection.rollback()
                print("Invalid power rating:", e)
                return False

            except Exception as e:
                connection.rollback()
                print("Error adding charger:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all chargers
    def getAllChargers(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute("SELECT * FROM Charger")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving chargers:", e)
                return []

            finally:
                connection.close()

        return []

    # Search charger by ID
    def getChargerById(self, chargerID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Charger WHERE ChargerID = ?",
                    chargerID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching charger:", e)
                return None

            finally:
                connection.close()

        return None

    # Update charger status
    def updateChargerStatus(self, chargerID, status):

        if status not in ["Available", "In Use", "Maintenance"]:
            print("Invalid charger status!")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE Charger
                    SET ChargerStatus = ?
                    WHERE ChargerID = ?
                    """,
                    status,
                    chargerID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Charger Status Updated",
                        {
                            "chargerID": chargerID,
                            "newStatus": status
                        },
                        "Success"
                    )

                    print("Charger status updated successfully!")
                    return True

                else:
                    print("Charger not found!")
                    return False

            except Exception as e:
                connection.rollback()
                print("Error updating charger:", e)
                return False

            finally:
                connection.close()

        return False

    # Delete charger
    def deleteCharger(self, chargerID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM Charger WHERE ChargerID = ?",
                    chargerID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Charger Deleted",
                        {
                            "chargerID": chargerID
                        },
                        "Success"
                    )

                    print("Charger deleted successfully!")
                    return True

                else:
                    print("Charger not found!")
                    return False

            except Exception as e:
                connection.rollback()
                print("Error deleting charger:", e)
                return False

            finally:
                connection.close()

        return False
