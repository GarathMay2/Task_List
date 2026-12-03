VIEW IN CODE FORMAT TO SEE CODING CHUNKS CORRECTLY 

# Task_List
This microservice allows a user to keep track of completed, incomplete, and upcoming tasks. They can also move and remove tasks, as well as show the whole task list. 


!!! IMPORTANT !!!


When implementing these in your own main program, you will need to create new endpoints for the microservice. Something like:

TICKET_ENDPOINT = "tcp://127.0.0.1:5555" #port number should increment by 1 base on how many ports you have

# endpoint is the various microservices you connect to, the request is the
# associated request that microservice accepts. 
def call_service(endpoint, request):
    # creates the contexts and sockets and timings of them
    with zmq.Context.instance().socket(zmq.REQ) as client:
        client.setsockopt(zmq.LINGER, 0)
        client.setsockopt(zmq.SNDTIMEO, 1000) 
        client.setsockopt(zmq.RCVTIMEO, 1000)
        client.connect(endpoint) 
        
        # when your program uses the call_service function,
        # it will attempt to send a json request. 
        try:
            client.send_json(request)
            return client.recv_json()
        except zmq.Again:
            return {
                "success": False, "error": "Request failure"
            }

And then further down when you are calling the microservice, 

call_service(TICKET_ENDPOINT, {
      "action" = ...
      ...
}

and so on, whatever your main program uses will use the call_service definition whenever you want 
to make a task_list item. 


!!! END IMPORTANT STUFF !!!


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

- request = {
    "action": "List"
  


