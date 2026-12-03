import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:5555")

"""
request = {
    "action": "Completed",
    "task": "Figured Out Lists"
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

"""
request = {
    "action": "Move",
    "task": "Figured Out Lists",
    "old": "Incomplete",
    "new": "Upcoming"
}
"""

"""
request = {
    "action": "Remove",
    "task": "Figured Out Lists"
}
"""

"""
request = {
    "action": "List"
}
"""

socket.send_json(request)

response = socket.recv_json()

print(response)

socket.close()
context.term()