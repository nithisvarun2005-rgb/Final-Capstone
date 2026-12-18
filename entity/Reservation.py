class Reservation:

    def __init__(self, reservationID, driverID, vehicleID, chargerID,
                 startTime, endTime, reservationStatus):

        self.__reservationID = reservationID
        self.__driverID = driverID
        self.__vehicleID = vehicleID
        self.__chargerID = chargerID
        self.__startTime = startTime
        self.__endTime = endTime
        self.__reservationStatus = reservationStatus

    def getReservationID(self):
        return self.__reservationID

    def setReservationID(self, reservationID):
        self.__reservationID = reservationID

    def getDriverID(self):
        return self.__driverID

    def setDriverID(self, driverID):
        self.__driverID = driverID

    def getVehicleID(self):
        return self.__vehicleID

    def setVehicleID(self, vehicleID):
        self.__vehicleID = vehicleID

    def getChargerID(self):
        return self.__chargerID

    def setChargerID(self, chargerID):
        self.__chargerID = chargerID

    def getStartTime(self):
        return self.__startTime

    def setStartTime(self, startTime):
        self.__startTime = startTime

    def getEndTime(self):
        return self.__endTime

    def setEndTime(self, endTime):
        self.__endTime = endTime

    def getReservationStatus(self):
        return self.__reservationStatus

    def setReservationStatus(self, reservationStatus):
        self.__reservationStatus = reservationStatus