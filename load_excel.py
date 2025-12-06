import pandas as pd
import requests

# Path to your Excel file
file_path = "/Users/matthew.grabiak/Library/CloudStorage/OneDrive-CoxAutomotive/Documents/keywords.xlsx"

# Load the Excel file
try:
    data = pd.read_excel(file_path)
    print("Excel file loaded successfully!")
    
    # Display column names and the first few rows
    print("Column Names:", data.columns)
    print("Sample Data:")
    print(data.head())
    
    # Function to fetch Google autocomplete suggestions
    def get_google_suggestions(keyword):
        url = f"https://suggestqueries.google.com/complete/search?client=firefox&q={keyword}"
        response = requests.get(url)
        if response.status_code == 200:
            suggestions = response.json()[1]
            return suggestions
        else:
            return []

    # Iterate through keywords and generate query fanout
    expanded_queries = {}
    for keyword in data['Keyword']:
        suggestions = get_google_suggestions(keyword)
        expanded_queries[keyword] = suggestions

    # Display expanded queries
    for keyword, queries in expanded_queries.items():
        print(f"Keyword: {keyword}")
        print("Suggestions:")
        for query in queries:
            print(f" - {query}")
        print()

except Exception as e:
    print(f"Error: {e}")