import json
import requests
from random import randint
from time import sleep


from channels.generic.websocket import WebsocketConsumer


class WSConsumer(WebsocketConsumer):
    def connect(self):
        self.accept()

        for i in range(10):
            url = "https://timopassociates.com.ng/"
            if is_website_live(url):
                print(f"{url} is live ✅")
                self.send(json.dumps({'message':"https://timopassociates.com.ng/ is live ✅"}))
            else:
                print(f"{url} is not reachable ❌")
                self.send(json.dumps({'message':"https://timopassociates.com.ng/ is not reachable ❌"}))       
            sleep(1)

            self.send(json.dumps({'message':"Checking..."})) 


        # for i in range(1000):
        #     self.send(json.dumps({'message':randint(1, 100)}))
        #     sleep(1)



# Define the function to check if a website is live
def is_website_live(url, timeout=5):
    try:
        response = requests.get(url, timeout=timeout)
        return response.status_code == 200
    except requests.RequestException:
        return False


# def test_func(self):
#     #Operations
#     url = "https://timopassociates.com.ng/"
#     if is_website_live(url):
#         print(f"{url} is live ✅")
#     else:
#         print(f"{url} is not reachable ❌")
#     return "Done"