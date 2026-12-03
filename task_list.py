# Uses a ZeroMQ socket to create a json file with all the tasks a user inputs.
#
# The idea behind this microservice is to allow a developer to input and track their
# completed, incomplete, and upcoming tasks. They can also move tasks between categories,
# as well as remove tasks altogether.

import zmq
import json
import os

# this is either the re-initialization of a previous tasks json file,
# or it will create an entirely new tasks json file if there is not one
if os.path.exists("task_list.json"):
    with open("task_list.json", "r") as file:
        task_list = json.load(file)
else:
    task_list = {}

# creates the basic organization for requests
completed = task_list.setdefault("Completed", [])
incomplete = task_list.setdefault("Incomplete", [])
upcoming = task_list.setdefault("Upcoming", [])

# creates the socket and the environment for said socket
context  = zmq.Context()
socket   = context.socket(zmq.REP)

# this is the socket the microservice will receive connections with
socket.bind("tcp://127.0.0.1:5555")

# this is what allows the microservice to wait for incoming requests,
# when it receives JSON data, it will print Received and send a success
# back
while True:
    request = socket.recv_json()
    print("Received: ", request)

    action = request.get("action")

    # three actions: complete, incomplete, upcoming

    #
    # COMPLETE
    #

    if action == "Completed":
        # auto-enters the type
        type = completed
        task = request.get("task")
        description = request.get("description")

        # no task input
        if task is None:
            socket.send_json({
                "success": False, "error": "Missing Entry: task"
            })
            continue

        # tasks not string
        if not isinstance(task, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: task must be a string"
            })
            continue

        # tasks is empty string
        if len(task) == 0:
            socket.send_json({
                "success": False, "error": "Invalid Input: task cannot be empty"
            })
            continue

        # descriptions can be empty or blank, but they must be a string
        if description is None:
            description = "None"

        if len(description) == 0:
            description = "None"

        if not isinstance(description, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: description must be a string"
            })
            continue

        # when the description doesn't exist, it will be omitted from the json
        if description is None or len(description) == 0:
            completed.append({"task": task})
        else:
            completed.append({"task": task, "description": description})

        with open("task_list.json", "w") as file:
            json.dump(task_list, file, indent = 4)

        socket.send_json({
            "success": True, "Confirmed": " Your Completed Task has been added"
        })

    #
    # INCOMPLETE
    #

    elif action == "Incomplete":
        type = incomplete
        task = request.get("task")
        description = request.get("description")

        # no task input
        if task is None:
            socket.send_json({
                "success": False, "error": "Missing Entry: task"
            })
            continue

        # task not string
        if not isinstance(task, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: task must be a string"
            })
            continue

        # tasks is empty string
        if len(task) == 0:
            socket.send_json({
                "success": False, "error": "Invalid Input: task cannot be empty"
            })
            continue

        # descriptions can be empty or blank, but they must be a string
        if description is None:
            description = "None"

        if len(description) == 0:
            description = "None"

        if not isinstance(description, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: description must be a string"
            })
            continue

        if description is not None or len(description) == 0:
            incomplete.append({"task": task})
        else:
            incomplete.append({"task": task, "description": description})

        with open("task_list.json", "w") as file:
            json.dump(task_list, file, indent=4)

        socket.send_json({
            "success": True, "Confirmed": " Your Incomplete Task has been added"
        })


    #
    # UPCOMING
    #

    elif action == "Upcoming":
        type = upcoming
        task = request.get("task")
        description = request.get("description")

        # no task input
        if task is None:
            socket.send_json({
                "success": False, "error": "Missing Entry: task"
            })
            continue

        # task not string
        if not isinstance(task, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: task must be a string"
            })
            continue

        # task is empty string
        if len(task) == 0:
            socket.send_json({
                "success": False, "error": "Invalid Input: task cannot be empty"
            })
            continue

        # descriptions can be empty or blank, but they must be a string
        if description is None:
            description = "None"

        if len(description) == 0:
            description = "None"

        if not isinstance(description, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: description must be a string"
            })
            continue

        if description is not None or len(description) == 0:
            upcoming.append({"task": task})
        else:
            upcoming.append({"task": task, "description": description})

        with open("task_list.json", "w") as file:
            json.dump(task_list, file, indent=4)

        socket.send_json({
            "success": True, "Confirmed": " Your Upcoming Task has been added"
        })

    #
    # MOVE
    #

    elif action == "Move":

        task = request.get("task")
        old = request.get("old")
        new = request.get("new")
        types = ("Completed", "Incomplete", "Upcoming")

        # catch if the location exists
        if old not in types or new not in types:
            socket.send_json({
                "success": False, "error": "Location does not exist"
            })
            continue

        if old == new:
            socket.send_json({
                "success": False, "error": "Locations are matching"
            })
            continue

        old_location = task_list[old]
        new_location = task_list[new]
        matches = [entry for entry in old_location if entry["task"] == task]

        if len(matches) == 0:
            socket.send_json({
                "success": False, "error": "Task not found"
            })
            continue

        entry = matches[0]
        old_location.remove(entry)
        new_location.append(entry)

        with open("task_list.json", "w") as file:
            json.dump(task_list, file, indent=4)

        socket.send_json({"success": True, "Confirmed": "Your task has been moved"})


    #
    # REMOVE
    #

    elif action == "Remove":
        task = request.get("task")

        # no task input
        if task is None:
            socket.send_json({
                "success": False, "error": "Missing Entry: task"
            })
            continue

        # task not string
        if not isinstance(task, str):
            socket.send_json({
                "success": False, "error": "Invalid Type: task must be a string"
            })
            continue

        # task is empty string
        if len(task) == 0:
            socket.send_json({
                "success": False, "error": "Invalid Input: task cannot be empty"
            })
            continue

        # matches the input task with those in the .json file
        matches = [(type, entry)
                    for type in (completed, incomplete, upcoming)
                    for entry in type
                    if entry["task"] == task
        ]

        if not matches:
            socket.send_json({
                "success": False, "error": "Task does not exist"
            })
            continue

        type, entry = matches[0]
        type.remove(entry)

        with open("task_list.json", "w") as file:
            json.dump(task_list, file, indent = 4)
        socket.send_json({
            "success": True, "Confirmed": "Your Task has been removed"
        })

    # lists out the tasks saved in task_list
    elif action == "List":
        socket.send_json({
            "success": True, "tasks": task_list
        })

    else:
        socket.send_json({
            "success": False, "error": "Invalid Action: Expected 'Complete', 'Incomplete', 'Move', or 'Remove'"
        })