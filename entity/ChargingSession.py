class ChargingSession:

    def __init__(self, sessionID, reservationID, startTime,
                 endTime, energyConsumed):

        self.__sessionID = sessionID
        self.__reservationID = reservationID
        self.__startTime = startTime
        self.__endTime = endTime
        self.__energyConsumed = energyConsumed

    def getSessionID(self):
        return self.__sessionID

    def setSessionID(self, sessionID):
        self.__sessionID = sessionID

    def getReservationID(self):
        return self.__reservationID

    def setReservationID(self, reservationID):
        self.__reservationID = reservationID

    def getStartTime(self):
        return self.__startTime

    def setStartTime(self, startTime):
        self.__startTime = startTime

    def getEndTime(self):
        return self.__endTime

    def setEndTime(self, endTime):
        self.__endTime = endTime

    def getEnergyConsumed(self):
        return self.__energyConsumed

    def setEnergyConsumed(self, energyConsumed):
        self.__energyConsumed = energyConsumed