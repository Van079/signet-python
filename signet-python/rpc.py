import requests

RPC_USER="teste"
RPC_PASSWORD="teste"

URL = "http://127.0.0.1:38332"

def rpc_call(method, params=[]):

    payload = {
        "jsonrpc":"1.0",
        "id":"python",
        "method":"getblockchaininfo",
        "params":[]
    }

    response = requests.post(
        URL,
        auth=(RPC_USER, RPC_PASSWORD),
        json=payload
    )

    data = response.json()

    return data["result"]