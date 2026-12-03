# Task_List
This microservice allows a user to keep track of completed, incomplete, and upcoming tasks. They can also move and remove tasks.

The overall structure is very similar to the keyword microservice, wherein there are different actions a user can do. 
The actions:

- JSON requsts:
      - "Complete"
      - "Incomplete"
      - "Move"
      - "Remove"

There is a test that is included in the repo, all you have to do is remove the """'s before and after the request you are 
wanting to test. If the tests go accordingly, a task_list.json file will be created with whatever you had in your request.

  
How to set up the task list microservice (Python):

   1. install ZeroMQ to your system.
   2. install the microservice and run it.
      - it will run forever, once you are done using it, terminate the program
      - it will update to a new request once it is sent
   4. import ZeroMQ to the file that you wish to communicate with
      - import zmq
   6. set up the ZeroMQ context and socket:
      - context = zmq.Context()
      - socket = context.socket(zmq.REQ))
   7. set up the connection (right now the service runs locally, so "tcp://127.0.0.1:5555" will work)
      - don't worry, thats just localhost and the port 5555 is so it can communicate via your machine
   8. use one of the different requests below (if you're on python, they're plug and play)
   9. send the request over to the microservice
      - socket.send_json(request)
   10. set up a response:
      - response = socket.recv_json()
      - print(response)
   12. include socket.close() and context.term() after your print(response) in order to successfully end the connection


Setup of each of the requests:

- request = {
    "action": "Complete"
    "task": "Task I Completed"
    "description": can be blank or "This is the description"
  }

- request = {
    "action": "Incomplete"
    "task": "Task I didn't complete"
    "description": can be blank or "This is the description"
  }

- request = {
    "action": "Upcoming"
    "task": "Task that is coming up soon"
    "description": can be blank or "This is the description"
  }

- request = {
    "action": "Move"
    "task": "Task I Completed"
    "old": "Complete", "Incomplete", or "Upcoming"
    "new": "Complete", "Incomplete", or "Upcoming"
  }

- request = {
    "action": "Remove"
    "task": "Task I Completed"
  }
  


