import pandas as pd
import json

# Read Excel file
df = pd.read_excel('Period.xlsx')

# Convert to JSON
json_data = df.to_json(orient='records', indent=2, date_format='iso')

# Save to file
with open('Period.json', 'w') as f:
    f.write(json_data)

print("JSON exported successfully!")