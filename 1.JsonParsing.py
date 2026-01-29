import requests

url= "https://fake-json-api.mock.beeceptor.com/users"

response = requests.get(url)

print(response)

data = response.json() 

print(type(data))
print(data[1]['name'])
