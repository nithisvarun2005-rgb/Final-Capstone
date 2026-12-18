from decimal import Decimal, InvalidOperation

from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection


class ChargingSessionDAO:

    # Add charging session
    def addChargingSession(self, session):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                energyConsumed = Decimal(str(session.getEnergyConsumed()))

                if energyConsumed < 0:
                    print("Energy consumed cannot be negative!")
                    return False

                query = """
                    INSERT INTO ChargingSession
                    (SessionID, ReservationID, StartTime,
                     EndTime, EnergyConsumed)
                    VALUES (?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    session.getSessionID(),
                    session.getReservationID(),
                    session.getStartTime(),
                    session.getEndTime(),
                    energyConsumed
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Charging Session Created",
                    {
                        "sessionID": session.getSessionID(),
                        "reservationID": session.getReservationID(),
                        "startTime": str(session.getStartTime()),
                        "endTime": str(session.getEndTime()),
                        "energyConsumed": str(energyConsumed)
                    },
                    "Success"
                )

                print("Charging session recorded successfully!")
                return True

            except (InvalidOperation, TypeError, ValueError) as e:
                connection.rollback()
                print("Invalid energy consumption value:", e)
                return False

            except Exception as e:
                connection.rollback()
                print("Error recording charging session:", e)
                return False

            finally:
                connection.close()

        return False

    # Retrieve all charging sessions
    def getAllChargingSessions(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute("SELECT * FROM ChargingSession")

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving charging sessions:", e)
                return []

            finally:
                connection.close()

        return []

    # Search charging session by ID
    def getChargingSessionById(self, sessionID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM ChargingSession WHERE SessionID = ?",
                    sessionID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching charging session:", e)
                return None

            finally:
                connection.close()

        return None

    # Retrieve session using reservation ID
    def getSessionByReservation(self, reservationID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT * FROM ChargingSession
                    WHERE ReservationID = ?
                    """,
                    reservationID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error retrieving reservation session:", e)
                return None

            finally:
                connection.close()

        return None

    # Update energy consumption
    def updateEnergyConsumed(self, sessionID, energyConsumed):

        try:
            energyConsumed = Decimal(str(energyConsumed))

            if energyConsumed < 0:
                print("Energy consumed cannot be negative!")
                return False

        except (InvalidOperation, TypeError, ValueError):
            print("Invalid energy consumption value!")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE ChargingSession
                    SET EnergyConsumed = ?
                    WHERE SessionID = ?
                    """,
                    energyConsumed,
                    sessionID
                )

                connection.commit()

                if cursor.rowcount > 0:

                    MongoDBConnection.logActivity(
                        "Energy Consumption Updated",
                        {
                            "sessionID": sessionID,
                            "energyConsumed": str(energyConsumed)
                        },
                        "Success"
                    )

                    print("Energy consumption updated successfully!")
                    return True

                else:
                    print("Charging session not found!")
                    return False

            except Exception as e:
                connection.rollback()
                print("Error updating energy consumption:", e)
                return False

            finally:
                connection.close()

        return False
