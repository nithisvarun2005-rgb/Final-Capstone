class ConnectorType:

    def __init__(self, connectorTypeID, connectorName, description):
        self.__connectorTypeID = connectorTypeID
        self.__connectorName = connectorName
        self.__description = description

    def getConnectorTypeID(self):
        return self.__connectorTypeID

    def setConnectorTypeID(self, connectorTypeID):
        self.__connectorTypeID = connectorTypeID

    def getConnectorName(self):
        return self.__connectorName

    def setConnectorName(self, connectorName):
        self.__connectorName = connectorName

    def getDescription(self):
        return self.__description

    def setDescription(self, description):
        self.__description = description