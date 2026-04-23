import requests

url = "https://official-joke-api.appspot.com/jokes/random"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    
    setup = data["setup"]
    punchline = data["punchline"]
    
    print("Joke:")
    print(setup)
    print(punchline)
else:
    print("Помилка при отриманні даних")