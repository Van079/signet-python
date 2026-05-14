from flask import Flask, jsonify, render_template
from rpc import rpc_call

app = Flask(__name__)

@app.route("/")
def home():

    return render_template("index.html")

@app.route("/api/blockchain")
def blockchain():

    try:

        data = rpc_call(
            "getblockchaininfo"
        )

        return jsonify(data)

    except Exception as e:

        return jsonify({
            "error": str(e)
        })

if __name__ == "__main__":

    app.run(debug=True)