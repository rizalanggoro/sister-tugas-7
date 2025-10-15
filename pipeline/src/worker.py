import zmq, pickle, time, os, random

def worker(id):
  host = os.getenv("ZMQ_HOST", "localhost")
  port = os.getenv("ZMQ_PORT", "12345")

  context = zmq.Context()
  socket = context.socket(zmq.PULL)       # create a pull socket
  socket.connect(f"tcp://{host}:{port}")  # connect to the producer

  while True:
    work = pickle.loads(socket.recv())    # receive work from a source
    print(f"Worker {id} received: {work}")
    
    time.sleep(work)                      # pretend to work

if __name__ == "__main__":
  id = random.randint(1000, 9999)
  worker(id)                              # use ID as worker ID