from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class VehicleDAO:

    # Register a new vehicle
    def addVehicle(self, vehicle):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                query = """
                    INSERT INTO Vehicle
                    (VehicleID, DriverID, RegistrationNumber, Brand, Model)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    vehicle.getVehicleID(),
                    vehicle.getDriverID(),
                    vehicle.getRegistrationNumber(),
                    vehicle.getBrand(),
                    vehicle.getModel()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Vehicle Registered",
                    {
                        "vehicleID": vehicle.getVehicleID(),
                        "driverID": vehicle.getDriverID(),
                        "registrationNumber": vehicle.getRegistrationNumber(),
                        "brand": vehicle.getBrand(),
                        "model": vehicle.getModel()
                    },
                    "Success"
                )

                print("Vehicle registered successfully!")
                return True

            except Exception as e:
                connection.rollback()
                print("Error registering vehicle:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all vehicles
    def getAllVehicles(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Vehicle")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving vehicles:", e)
                return []

            finally:
                connection.close()

        return []

    # Search vehicle by ID
    def getVehicleById(self, vehicleID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Vehicle WHERE VehicleID = ?",
                    vehicleID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching vehicle:", e)
                return None

            finally:
                connection.close()

        return None

    # Retrieve vehicles by driver
    def getVehiclesByDriver(self, driverID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Vehicle WHERE DriverID = ?",
                    driverID
                )

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving driver's vehicles:", e)
                return []

            finally:
                connection.close()

        return []

    # Update vehicle
    def updateVehicle(self, vehicleID, registrationNumber, brand, model):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE Vehicle
                    SET RegistrationNumber = ?,
                        Brand = ?,
                        Model = ?
                    WHERE VehicleID = ?
                    """,
                    registrationNumber,
                    brand,
                    model,
                    vehicleID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Vehicle Updated",
                        {
                            "vehicleID": vehicleID,
                            "registrationNumber": registrationNumber,
                            "brand": brand,
                            "model": model
                        },
                        "Success"
                    )

                    print("Vehicle updated successfully!")
                    return True

                print("Vehicle not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error updating vehicle:", e)
                return False

            finally:
                connection.close()

        return False

    # Delete vehicle
    def deleteVehicle(self, vehicleID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM Vehicle WHERE VehicleID = ?",
                    vehicleID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Vehicle Deleted",
                        {
                            "vehicleID": vehicleID
                        },
                        "Success"
                    )

                    print("Vehicle deleted successfully!")
                    return True

                print("Vehicle not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error deleting vehicle:", e)
                return False

            finally:
                connection.close()

        return False

    # Add supported connector type to a vehicle
    def addVehicleConnector(self, vehicleID, connectorTypeID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    INSERT INTO VehicleConnector
                    (VehicleID, ConnectorTypeID)
                    VALUES (?, ?)
                    """,
                    vehicleID,
                    connectorTypeID
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Vehicle Connector Added",
                    {
                        "vehicleID": vehicleID,
                        "connectorTypeID": connectorTypeID
                    },
                    "Success"
                )

                print("Vehicle connector added successfully!")
                return True

            except Exception as e:
                connection.rollback()
                print("Error adding vehicle connector:", e)
                return False

            finally:
                connection.close()

        return False

    # Get connector types supported by a vehicle
    def getVehicleConnectors(self, vehicleID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT CT.ConnectorTypeID, CT.ConnectorName
                    FROM VehicleConnector VC
                    JOIN ConnectorType CT
                    ON VC.ConnectorTypeID = CT.ConnectorTypeID
                    WHERE VC.VehicleID = ?
                    """,
                    vehicleID
                )

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving vehicle connectors:", e)
                return []

            finally:
                connection.close()

        return []
