from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class ConnectorTypeDAO:

    # Add connector type
    def addConnectorType(self, connectorType):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                query = """
                    INSERT INTO ConnectorType
                    (ConnectorTypeID, ConnectorName, Description)
                    VALUES (?, ?, ?)
                """

                cursor.execute(
                    query,
                    connectorType.getConnectorTypeID(),
                    connectorType.getConnectorName(),
                    connectorType.getDescription()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Connector Type Added",
                    {
                        "connectorTypeID": connectorType.getConnectorTypeID(),
                        "connectorName": connectorType.getConnectorName(),
                        "description": connectorType.getDescription()
                    },
                    "Success"
                )

                print("Connector type added successfully!")
                return True

            except Exception as e:
                connection.rollback()
                print("Error adding connector type:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all connector types
    def getAllConnectorTypes(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute("SELECT * FROM ConnectorType")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving connector types:", e)
                return []

            finally:
                connection.close()

        return []

    # Search connector type by ID
    def getConnectorTypeById(self, connectorTypeID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM ConnectorType WHERE ConnectorTypeID = ?",
                    connectorTypeID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching connector type:", e)
                return None

            finally:
                connection.close()

        return None

    # Update connector type
    def updateConnectorType(self, connectorTypeID, connectorName, description):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE ConnectorType
                    SET ConnectorName = ?, Description = ?
                    WHERE ConnectorTypeID = ?
                    """,
                    connectorName,
                    description,
                    connectorTypeID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Connector Type Updated",
                        {
                            "connectorTypeID": connectorTypeID,
                            "connectorName": connectorName,
                            "description": description
                        },
                        "Success"
                    )

                    print("Connector type updated successfully!")
                    return True

                else:
                    print("Connector type not found!")
                    return False

            except Exception as e:
                connection.rollback()
                print("Error updating connector type:", e)
                return False

            finally:
                connection.close()

        return False

    # Delete connector type
    def deleteConnectorType(self, connectorTypeID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "DELETE FROM ConnectorType WHERE ConnectorTypeID = ?",
                    connectorTypeID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Connector Type Deleted",
                        {
                            "connectorTypeID": connectorTypeID
                        },
                        "Success"
                    )

                    print("Connector type deleted successfully!")
                    return True

                else:
                    print("Connector type not found!")
                    return False

            except Exception as e:
                connection.rollback()
                print("Error deleting connector type:", e)
                return False

            finally:
                connection.close()

        return False
