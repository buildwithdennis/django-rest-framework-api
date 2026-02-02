import requests


# endpoint = "http://httpbin.org/status/200/"
# endpoint = "http://httpbin.org/anything"
endpoint = "http://localhost:8000/api/"  ## Localhost endpoint for Django REST Framework API
get_response = requests.get(endpoint, json={"query": "Hello world"})  ## HETTP GET Request 

print(get_response.json()['message'])  # Print the response text