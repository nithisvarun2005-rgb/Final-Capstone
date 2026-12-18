class Charger:

    def __init__(self, chargerID, stationID, connectorTypeID, powerRating, chargerStatus):
        self.__chargerID = chargerID
        self.__stationID = stationID
        self.__connectorTypeID = connectorTypeID
        self.__powerRating = powerRating
        self.__chargerStatus = chargerStatus

    def getChargerID(self):
        return self.__chargerID

    def setChargerID(self, chargerID):
        self.__chargerID = chargerID

    def getStationID(self):
        return self.__stationID

    def setStationID(self, stationID):
        self.__stationID = stationID

    def getConnectorTypeID(self):
        return self.__connectorTypeID

    def setConnectorTypeID(self, connectorTypeID):
        self.__connectorTypeID = connectorTypeID

    def getPowerRating(self):
        return self.__powerRating

    def setPowerRating(self, powerRating):
        self.__powerRating = powerRating

    def getChargerStatus(self):
        return self.__chargerStatus

    def setChargerStatus(self, chargerStatus):
        self.__chargerStatus = chargerStatus
