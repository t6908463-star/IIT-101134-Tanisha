#Q1: Fetch posts data from JSONPlaceholder API and save to a file. Refer the slides.

import requests
import json

try:
    posts_url="https://jsonplaceholder.typicode.com/posts"
    
    resp=requests.get(posts_url)
    resp.raise_for_status()
    result=resp.json()
    print("Total posts: ",len(result))

    with open("posts.json","w") as f:
        json.dump(result,f,indent=4)

    print("Posts data saved successfully")

except Exception as err:
    print("Error: ",err)