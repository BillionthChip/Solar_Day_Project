import requests

import time



# ask for address 
userInput = input("Enter in the : ")

url = f"https://solar.googleapis.com/v1/buildingInsights:findClosest{userInput}" # first URL to have 

#video = https://youtu.be/2IIhGA1cfmc 

response = requests.get(url)

data = response.json()

#display loading page
print(f"We are now loading {userInput}")
time.sleep(3)



# load image of house roof with default amount of solar panels 

print(data)