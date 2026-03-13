import requests

url = "http://prod.publicdata.landregistry.gov.uk.s3-website-eu-west-1.amazonaws.com/land_registry_2025.csv"

response = requests.get(url)

with open("C:/Data_Analyst_Project/Housing_project/data/raw/land_registry_2025.csv", "wb") as file:
    file.write(response.content)

print("Dataset downloaded successfully")
