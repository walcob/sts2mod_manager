import json


class Mod:
    def __init__(self, jsonFile):
        with open(jsonFile) as file:
            dict = json.load(file)
            for key in dict:
                setattr(self, key, dict[key])
