#arquitetura:
Bitcoin Core
   ↓ RPC
Python Dashboard
   ↓
Python Listener (ZMQ)

#estrutura:
C:\signet-python
│
├── app.py
├── rpc.py
├── zmq_listener.py
│
├── templates
│   └── index.html
│
├── static
│   ├── style.css
│   └── app.js
│
└── data
    └── latest_block.json

#esse é o fluxo:
Bitcoin Core
   ↓ RPC/ZMQ
Flask (Python)
   ↓
Dashboard HTML
