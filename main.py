from datetime import datetime

import requests

pixela_endpoint = "https://pixe.la/v1/users"

USERNAME = ""
TOKEN = ""

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# Seting up user account:
# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

GRAPH_ID = "graph1"
graph_config = {
    "id": GRAPH_ID,
    "name": "Flexibility Graph",
    "unit": "min",
    "type": "int",
    "color": "momiji"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# Create graph
# response = requests.post(url=f"{pixela_endpoint}/{USERNAME}/graphs", json=graph_config, headers=headers)
# print(response.text)



today = datetime.now()

pixel_config = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many minutes did you spent on flexibility excercises today? ")
}

# Post a pixel on a graph
response = requests.post(url=f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}", json=pixel_config, headers=headers)
print(response.text)

# Update a pixel on the graph
# response = requests.put(
#     url=f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime("%Y%m%d")}",
#     json={"quantity":"7"},
#     headers=headers
# )
# print(response.text)

# # Delete a pixel on the graph
# response = requests.delete(
#     url=f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime("%Y%m%d")}",
#     headers=headers
# )
# print(response.text)