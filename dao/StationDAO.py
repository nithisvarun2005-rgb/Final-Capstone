from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class StationDAO:

    # Add station
    def addStation(self, station):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                query = """
                    INSERT INTO Station
                    (StationID, StationName, City, Address, Status)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    station.getStationID(),
                    station.getStationName(),
                    station.getCity(),
                    station.getAddress(),
                    station.getStatus()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Station Added",
                    {
                        "stationID": station.getStationID(),
                        "stationName": station.getStationName(),
                        "city": station.getCity(),
                        "address": station.getAddress(),
                        "status": station.getStatus()
                    },
                    "Success"
                )

                print("Station added successfully!")
                return True

            except Exception as e:
                connection.rollback()
                print("Error adding station:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all stations
    def getAllStations(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Station")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving stations:", e)
                return []

            finally:
                connection.close()

        return []

    # Search station by ID
    def getStationById(self, stationID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Station WHERE StationID = ?",
                    stationID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching station:", e)
                return None

            finally:
                connection.close()

        return None

    # Update station
    def updateStation(self, stationID, stationName, city, address, status):

        if status not in ["Active", "Inactive"]:
            print("Invalid station status!")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                query = """
                    UPDATE Station
                    SET StationName = ?,
                        City = ?,
                        Address = ?,
                        Status = ?
                    WHERE StationID = ?
                """

                cursor.execute(
                    query,
                    stationName,
                    city,
                    address,
                    status,
                    stationID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Station Updated",
                        {
                            "stationID": stationID,
                            "stationName": stationName,
                            "city": city,
                            "address": address,
                            "status": status
                        },
                        "Success"
                    )

                    print("Station updated successfully!")
                    return True

                print("Station not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error updating station:", e)
                return False

            finally:
                connection.close()

        return False

    # Delete station
    def deleteStation(self, stationID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM Station WHERE StationID = ?",
                    stationID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Station Deleted",
                        {
                            "stationID": stationID
                        },
                        "Success"
                    )

                    print("Station deleted successfully!")
                    return True

                print("Station not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error deleting station:", e)
                return False

            finally:
                connection.close()

        return False
