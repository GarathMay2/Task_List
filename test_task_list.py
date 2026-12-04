import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:5555")

# REMOVE THE QUOTES BOTH BEFORE AND AFTER A SINGLE REQUEST TO TEST IT,
# REPLACE THE QUOTES AFTERWARDS

# COMPLETED
"""
request = {
    "action": "Completed",
    "task": "Figured Out Lists"
}
"""

# INCOMPLETE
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

# MOVE
"""
request = {
    "action": "Move",
    "task": "Figured Out Lists",
    "old": "Incomplete",
    "new": "Upcoming"
}
"""

# REMOVE
"""
request = {
    "action": "Remove",
    "task": "Figured Out Lists"
}
"""

# LIST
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
