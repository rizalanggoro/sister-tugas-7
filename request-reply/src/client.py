import zmq
import os

def client():
  host = os.getenv("ZMQ_HOST", "localhost")
  port = os.getenv("ZMQ_PORT", "12345")

  print(f"Connecting to server at {host}:{port}...")
  
  context = zmq.Context()
  socket = context.socket(zmq.REQ)          # create request socket
  socket.connect(f"tcp://{host}:{port}")    # block until connected
  socket.send(b"Hello world")               # send message
  message = socket.recv()                   # block until response
  socket.send(b"STOP")                      # tell server to stop
  print(message.decode())                   # print result

if __name__ == "__main__":
  client()