import requests 

data ={
    "Name":"Teja",
    "Age":18,
    "City":"Guntakal"
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=data
)

print(response.json())
print(response.status_code)