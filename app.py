from flask import Flask, request, jsonify, render_template
from datetime import datetime
from models import insert_event, get_latest_events

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/events")
def events():
    return jsonify(get_latest_events())

@app.route("/webhook/github", methods=["POST"])
def github_webhook():
    payload = request.json
    event = request.headers.get("X-GitHub-Event")

    if event == "push":
        data = {
            "request_id": payload["after"],
            "author": payload["pusher"]["name"],
            "action": "PUSH",
            "from_branch": payload["ref"].split("/")[-1],
            "to_branch": payload["ref"].split("/")[-1],
            "timestamp": datetime.utcnow().strftime("%d %B %Y - %I:%M %p UTC")
        }
        insert_event(data)

    elif event == "pull_request":
        pr = payload["pull_request"]
        action_type = payload["action"]

        if action_type == "opened":
            data = {
                "request_id": str(pr["id"]),
                "author": pr["user"]["login"],
                "action": "PULL_REQUEST",
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": datetime.utcnow().strftime("%d %B %Y - %I:%M %p UTC")
            }
            insert_event(data)

        if action_type == "closed" and pr["merged"]:
            data = {
                "request_id": str(pr["id"]),
                "author": pr["merged_by"]["login"],
                "action": "MERGE",
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": datetime.utcnow().strftime("%d %B %Y - %I:%M %p UTC")
            }
            insert_event(data)

    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
