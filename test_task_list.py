import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:5555")
"""
request = {
    "action": "Completed",
    "task": "Figured Out Lists",
    "description": "Successful microservice addition"
}
"""

"""
request = {
    "action": "Incomplete",
    "task": "LINK WITH MAIN PROGRAM"
}
"""

"""
request = {
    "action": "Upcoming",
    "task": "Beginning of Winter"
}
"""

request = {
    "action": "Move",
    "task": "giggity",
    "old": "Incomplete",
    "new": "Upcoming"

}



socket.send_json(request)

response = socket.recv_json()

print(response)

socket.close()
context.term()