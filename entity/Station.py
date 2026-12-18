
class Station:

    def __init__(self, stationID, stationName, city, address, status):
        self.__stationID = stationID
        self.__stationName = stationName
        self.__city = city
        self.__address = address
        self.__status = status

    def getStationID(self):
        return self.__stationID

    def setStationID(self, stationID):
        self.__stationID = stationID

    def getStationName(self):
        return self.__stationName

    def setStationName(self, stationName):
        self.__stationName = stationName

    def getCity(self):
        return self.__city

    def setCity(self, city):
        self.__city = city

    def getAddress(self):
        return self.__address

    def setAddress(self, address):
        self.__address = address

    def getStatus(self):
        return self.__status

    def setStatus(self, status):
        self.__status = status
