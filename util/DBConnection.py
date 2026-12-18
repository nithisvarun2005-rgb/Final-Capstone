import pyodbc

class DBConnection:

    @staticmethod
    def getConnection():

        try:
            connection=pyodbc.connect(
                "DRIVER={ODBC Driver 18 for SQL Server};"
                "SERVER=localhost;"
                "DATABASE=SmartEVChargingDB;"
                "Trusted_Connection=yes;"
                "TrustServerCertificate=yes;"
            )
            # print("Database Connected Successfully!")
            return connection

        except pyodbc.Error as e:
            print("Database Connection Failed!",e)
            return None

