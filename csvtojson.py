import csv
import json

class CSVtoJSON:

    def convert(self):
        data = []

        # Read CSV file
        with open("input.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                data.append(row)

        # Convert into JSON file
        with open("output.json", "w") as file:
            json.dump(data, file, indent=4)

        print("CSV converted into JSON successfully!")


obj = CSVtoJSON()
obj.convert()