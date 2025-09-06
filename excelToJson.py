import pandas as pd
import json

# get inputs
fileName = input('Enter excel file name: ')
sheetName = input('Enter Sheet name: ')
outputName = input('Enter Output name: ')

# Load Excel to DataFrame
# path_excel = 'saac-school.xlsx'
df = pd.read_excel(fileName, sheet_name=sheetName, engine='openpyxl')

# Convert DataFrame to JSON
json_data = df.to_json(orient='records', indent=4)
getArr = json.loads(json_data)
print("Total records of {0} in {1}: {2}".format(sheetName, fileName, len(getArr)))

# Write JSON data to a file
# path_json = 'classes_result.json'
with open(outputName, 'w') as json_file:
    json_file.write(json_data)