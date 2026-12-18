import configparser
import os


class DBPropertyUtil:

    @staticmethod
    def getConnectionString():

        config = configparser.ConfigParser()

        file_path = os.path.join(
            os.path.dirname(__file__),
            "database.properties"
        )

        config.read(file_path)

        if "database" not in config:
            raise Exception("Database configuration not found!")

        return config["database"]
