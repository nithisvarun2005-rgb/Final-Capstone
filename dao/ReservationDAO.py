from util.DBConnection import DBConnection
from util.MongoDBConnection import MongoDBConnection

class ReservationDAO:

    def addReservation(self, reservation):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                startTime = reservation.getStartTime()
                endTime = reservation.getEndTime()

                validStatuses = [
                    "Requested",
                    "Confirmed",
                    "Completed",
                    "Cancelled"
                ]

                if endTime <= startTime:
                    print("End time must be later than start time!")
                    return False

                if reservation.getReservationStatus() not in validStatuses:
                    print("Invalid reservation status!")
                    return False

                # Check whether charger exists and is available
                cursor.execute(
                    """
                    SELECT ChargerStatus
                    FROM Charger
                    WHERE ChargerID = ?
                    """,
                    reservation.getChargerID()
                )

                charger = cursor.fetchone()

                if charger is None:
                    print("Charger not found!")
                    return False

                if charger[0] == "Maintenance":
                    print("Charger is under maintenance!")
                    return False

                # Check overlapping reservations
                cursor.execute(
                    """
                    SELECT COUNT(*)
                    FROM Reservation
                    WHERE ChargerID = ?
                    AND ReservationStatus IN ('Requested', 'Confirmed')
                    AND StartTime < ?
                    AND EndTime > ?
                    """,
                    reservation.getChargerID(),
                    endTime,
                    startTime
                )

                overlappingReservations = cursor.fetchone()[0]

                if overlappingReservations > 0:
                    print("This charger is already reserved during that time!")
                    return False

                query = """
                    INSERT INTO Reservation
                    (ReservationID, DriverID, VehicleID, ChargerID,
                     StartTime, EndTime, ReservationStatus)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """

                cursor.execute(
                    query,
                    reservation.getReservationID(),
                    reservation.getDriverID(),
                    reservation.getVehicleID(),
                    reservation.getChargerID(),
                    startTime,
                    endTime,
                    reservation.getReservationStatus()
                )

                connection.commit()

                MongoDBConnection.logActivity(
                    "Reservation Created",
                    {
                        "reservationID": reservation.getReservationID(),
                        "driverID": reservation.getDriverID(),
                        "vehicleID": reservation.getVehicleID(),
                        "chargerID": reservation.getChargerID(),
                        "startTime": str(startTime),
                        "endTime": str(endTime)
                    },
                    "Success"
                )

                print("Reservation created successfully!")
                return True

            except Exception as e:
                connection.rollback()
                print("Error creating reservation:", e)
                return False

            finally:
                connection.close()

        return False

    def getAllReservations(self):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("SELECT * FROM Reservation")
                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving reservations:", e)
                return []

            finally:
                connection.close()

        return []

    def getReservationById(self, reservationID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Reservation WHERE ReservationID = ?",
                    reservationID
                )

                return cursor.fetchone()

            except Exception as e:
                print("Error searching reservation:", e)
                return None

            finally:
                connection.close()

        return None

    def getReservationsByDriver(self, driverID):
        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    "SELECT * FROM Reservation WHERE DriverID = ?",
                    driverID
                )

                return cursor.fetchall()

            except Exception as e:
                print("Error retrieving driver reservations:", e)
                return []

            finally:
                connection.close()

        return []

    def updateReservationStatus(self, reservationID, status):

        validStatuses = [
            "Requested",
            "Confirmed",
            "Completed",
            "Cancelled"
        ]

        if status not in validStatuses:
            print("Invalid reservation status!")
            return False

        connection = DBConnection.getConnection()

        if connection:
            try:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    UPDATE Reservation
                    SET ReservationStatus = ?
                    WHERE ReservationID = ?
                    """,
                    status,
                    reservationID
                )

                connection.commit()

                connection.commit()

                if cursor.rowcount > 0:
                    MongoDBConnection.logActivity(
                        "Reservation Status Updated",
                        {
                            "reservationID": reservationID,
                            "newStatus": status
                        },
                        "Success"
                    )

                    print("Reservation status updated successfully!")
                    return True

                print("Reservation not found!")
                return False

            except Exception as e:
                connection.rollback()
                print("Error updating reservation:", e)
                return False

            finally:
                connection.close()

        return False

    def cancelReservation(self, reservationID):
        return self.updateReservationStatus(
            reservationID,
            "Cancelled"
        )
