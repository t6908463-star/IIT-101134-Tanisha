import requests

try:
    books_url="https://nilesh-g.github.io/learn-web/data/novels.json"
    resp=requests.get(books_url)
    resp.raise_for_status()
    result=resp.text
    print(result)
    result=resp.json()
    print("Result type: ",type(result))
    for item in result:
        print(item)
except Exception as err:
    print("Error: ",err)