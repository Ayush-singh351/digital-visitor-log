import re
import uuid
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from camera import analyze_face, save_capture
from db import (
    DatabaseError,
    ensure_database,
    get_dashboard_stats,
    get_visitor,
    insert_visitor,
    list_visitors,
)


BASE_DIR = Path(__file__).resolve().parent
CAPTURE_DIR = BASE_DIR / "static" / "captures"

app = Flask(__name__)


def ensure_storage():
    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    ensure_database()


def make_photo_filename(visitor_id, name):
    safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", name).strip("_") or "visitor"
    return f"{visitor_id}_{safe_name}.jpg"


def find_possible_match(photo_path, current_id):
    records = list_visitors()
    best_match = None

    for record in records:
        previous_photo = record.get("photo", "")
        if not previous_photo:
            continue

        previous_path = CAPTURE_DIR / previous_photo
        if not previous_path.exists():
            continue

        result = analyze_face(photo_path, previous_path)
        if not result["matched"]:
            continue

        score = result["similarity"]
        if best_match is None or score > best_match["similarity"]:
            best_match = {
                "name": record["name"],
                "visitor_id": record["id"],
                "similarity": score,
            }

    if best_match and best_match["visitor_id"] != current_id:
        return best_match

    return None


@app.route("/")
def home():
    try:
        ensure_storage()
        stats = get_dashboard_stats()
        db_error = None
    except DatabaseError as error:
        stats = {"total": 0, "today": 0, "returning": 0}
        db_error = str(error)

    return render_template("index.html", stats=stats, db_error=db_error)


@app.route("/submit", methods=["POST"])
def submit():
    try:
        ensure_storage()
    except DatabaseError as error:
        return render_template(
            "index.html",
            db_error=str(error),
            error="Start MongoDB before saving visitor entries.",
            stats={"total": 0, "today": 0, "returning": 0},
        )

    visitor_id = str(uuid.uuid4())[:8]
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    purpose = request.form.get("purpose", "").strip()
    person = request.form.get("person", "").strip()
    image_data = request.form.get("image_data", "")

    if not all([name, phone, purpose, person]):
        return render_template("index.html", error="Please fill all visitor details.")

    if not image_data.startswith("data:image"):
        return render_template("index.html", error="Please capture a face photo before submitting.")

    photo_filename = make_photo_filename(visitor_id, name)
    photo_path = CAPTURE_DIR / photo_filename
    save_capture(image_data, photo_path)

    face_check = analyze_face(photo_path)
    try:
        match = find_possible_match(photo_path, visitor_id) if face_check["face_detected"] else None
    except DatabaseError:
        match = None

    face_status = "Face detected"
    if not face_check["face_detected"]:
        face_status = "No clear face detected"
    elif match:
        face_status = "Possible returning visitor"

    now = datetime.now()
    record = {
        "id": visitor_id,
        "timestamp": now,
        "date": now.strftime("%Y-%m-%d"),
        "name": name,
        "phone": phone,
        "purpose": purpose,
        "person_to_meet": person,
        "photo": photo_filename,
        "face_status": face_status,
        "matched_visitor": match["name"] if match else "",
        "similarity": f"{match['similarity']:.2f}" if match else "",
    }
    try:
        insert_visitor(record)
    except DatabaseError as error:
        return render_template(
            "index.html",
            db_error=str(error),
            error="Visitor photo was captured, but the record could not be saved.",
            stats={"total": 0, "today": 0, "returning": 0},
        )

    return redirect(url_for("success", visitor_id=visitor_id))


@app.route("/success/<visitor_id>")
def success(visitor_id):
    try:
        record = get_visitor(visitor_id)
        db_error = None
    except DatabaseError as error:
        record = None
        db_error = str(error)

    return render_template("success.html", record=record, db_error=db_error)


@app.route("/view")
def view():
    try:
        records = list_visitors()
        stats = get_dashboard_stats()
        db_error = None
    except DatabaseError as error:
        records = []
        stats = {"total": 0, "today": 0, "returning": 0}
        db_error = str(error)

    return render_template("view.html", records=records, stats=stats, db_error=db_error)


if __name__ == "__main__":
    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    app.run(debug=True)
