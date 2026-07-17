import json
import os


class FileManager:

    @staticmethod
    def save(filename, data):

        os.makedirs("data", exist_ok=True)

        with open(f"data/{filename}", "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load(filename):

        try:

            with open(f"data/{filename}", "r") as file:
                return json.load(file)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            return []