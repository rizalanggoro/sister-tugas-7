import zmq, pickle, random, time, os

def producer():
  NWORKERS = os.getenv("NWORKERS", 1)

  context = zmq.Context()
  socket = context.socket(zmq.PUSH)     # create a push socket
  socket.bind("tcp://*:12345")          # bind socket to address

  while True:
    workload = random.randint(1, 10)   # compute workload
    print(f"Sent workload: {workload}")

    socket.send(pickle.dumps(workload)) # send workload to worker
    time.sleep(workload/int(NWORKERS))       # balance production by waiting

if __name__ == "__main__":
  producer()