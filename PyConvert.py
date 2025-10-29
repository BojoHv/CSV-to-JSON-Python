import csv, json

csvFilePath = "test-csv.csv"
jsonFilePath = "test-json.json"

wanted_values = ("time","open","high")
# Read the CSV and add the data to dictionary ...
with open(csvFilePath) as f:
    reader = csv.DictReader(f, wanted_values)
    rows = list(filter(Null, reader))

# Write data to a JSON file ...
with open(jsonFilePath, "w") as f:
    json.dump(rows, f, indent=4)



