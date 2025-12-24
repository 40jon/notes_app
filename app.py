from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)  # create the app FIRST

NOTES_FILE = "notes.json"

# load notes from file if it exists
if os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, "r") as f:
        notes = json.load(f)
else:
    notes = []


@app.route("/", methods=["GET", "POST"])
def index():
    global notes

    if request.method == "POST":
        if "add" in request.form:
            note = request.form["note"]
            notes.append(note)
        elif "clear" in request.form:
            notes.clear()
        elif "delete" in request.form:
            idx = int(request.form["delete_index"])
            if 0 <= idx < len(notes):
                del notes[idx]

        # save notes after any change
        with open(NOTES_FILE, "w") as f:
            json.dump(notes, f)

        return redirect("/")

    return render_template("index.html", notes=notes)


if __name__ == "__main__":
    app.run(debug=True)