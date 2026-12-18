from pymongo import MongoClient

class MongoDBConnection:

    @staticmethod
    def getConnection():

        try:
            client = MongoClient(
                "mongodb://localhost:27017/",
                serverSelectionTimeoutMS=5000
            )

            # Verify MongoDB connection
            client.admin.command("ping")

            database = client["SmartEVChargingDB"]

            # print("MongoDB Connected Successfully!")

            return database

        except Exception as e:
            print("MongoDB Connection Failed!", e)
            return None

    @staticmethod
    def logActivity(activity, details, status="Success"):

        try:
            database = MongoDBConnection.getConnection()

            if database is not None:

                collection = database["ActivityLogs"]

                log = {
                    "activity": activity,
                    "details": details,
                    "status": status
                }

                collection.insert_one(log)

                # print("Activity Logged Successfully!")

        except Exception as e:
            print("Activity Logging Failed!", e)

