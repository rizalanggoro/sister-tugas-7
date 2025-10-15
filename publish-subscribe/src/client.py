import zmq, os

def client():
  host = os.getenv("ZMQ_HOST", "localhost")
  port = os.getenv("ZMQ_PORT", "12345")

  context = zmq.Context()
  socket = context.socket(zmq.SUB)          # create a subscriber socket
  socket.connect(f"tcp://{host}:{port}")   # connect to the server
  socket.setsockopt(zmq.SUBSCRIBE, b"TIME") # subscribe to TIME messages

  for i in range(5):                        # Five iterations
    time = socket.recv()                    # receive a message related to subscription
    print(time.decode())                    # print the result

if __name__ == "__main__":
  client()