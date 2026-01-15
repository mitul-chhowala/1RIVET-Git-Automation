from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import subprocess

app = Flask(__name__)
CORS(app)

# Root project directory (IMPORTANT)
PROJECT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def run_git_command(command):
    try:
        result = subprocess.check_output(
            command, cwd=PROJECT_PATH, shell=True, stderr=subprocess.STDOUT
        )
        return True, result.decode()
    except subprocess.CalledProcessError as e:
        return False, e.output.decode()

@app.route("/save", methods=["POST"])
def save_version():
    run_git_command("git add .")
    success, output = run_git_command("git commit -m 'Auto commit by 1RIVET'")
    if not success:
        return jsonify({"status": "error", "message": output})
    return jsonify({"status": "success", "message": "✅ Version saved successfully"})

@app.route("/push", methods=["POST"])
def push_cloud():
    success, output = run_git_command("git push origin main")
    if not success:
        return jsonify({"status": "error", "message": output})
    return jsonify({"status": "success", "message": "☁️ Uploaded to cloud"})

@app.route("/branch", methods=["POST"])
def create_branch():
    data = request.json
    branch_name = data.get("branch")

    if not branch_name:
        return jsonify({"status": "error", "message": "Branch name missing"})

    success, output = run_git_command(f"git checkout -b feature-{branch_name}")
    if not success:
        return jsonify({"status": "error", "message": output})

    return jsonify({
        "status": "success",
        "message": f"🌱 Feature '{branch_name}' created"
    })

@app.route("/undo", methods=["POST"])
def undo_change():
    success, output = run_git_command("git revert HEAD --no-edit")
    if not success:
        return jsonify({"status": "error", "message": output})
    return jsonify({"status": "success", "message": "⏪ Last change undone safely"})

if __name__ == "__main__":
    app.run(debug=True)
