import zmq
import json
import hashlib
from datetime import datetime

context = zmq.Context()

socket = context.socket(zmq.SUB)

socket.connect("tcp://127.0.0.1:28332")

socket.setsockopt_string(zmq.SUBSCRIBE, "rawblock")

print("Escutando blocos Signet...")

while True:

    topic, body = socket.recv_multipart()

    block_hash = hashlib.sha256(body).hexdigest()

    data = {

        "topic": topic.decode(),

        "hash": block_hash,

        "timestamp": str(datetime.now())
    }

    with open("data/latest_block.json", "w") as f:

        json.dump(data, f, indent=4)

    print("Novo bloco recebido")