from flask import Flask, render_template, request
import os

# ====== IMPORT YOUR AGENT FUNCTION ======
# Make sure your agent.py has a function like:
# def run_agent(query): return result

from agent import run_agent   # modify if function name is different

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        query = request.form["query"]
        result = run_agent(query)   # call your agent

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)