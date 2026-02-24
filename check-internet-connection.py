#check internet connectivity and response 
import requests

response = requests.get("http://www.google.com")
print(response.status_code)