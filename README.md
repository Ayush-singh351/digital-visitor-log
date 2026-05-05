# Digital Visitor Log With Facial Recognition

This is a minor project built with Flask and MongoDB. It records visitor details, captures a face photo from the browser camera, stores visitor history in MongoDB, and checks whether a new face may match an older visitor entry.

## Features

- Visitor entry form
- Browser webcam photo capture
- Visitor photo storage
- MongoDB visitor records
- Face detection using OpenCV
- Simple returning-visitor matching
- Records table with saved photos and match status

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Create a `.env` file in the project folder:

```text
MONGO_URI=mongodb+srv://your_username:your_password@your_cluster.mongodb.net/?retryWrites=true&w=majority
MONGO_DB=digital_visitor_log
```

Open the local Flask URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

MongoDB Atlas or local MongoDB must be available before saving visitor entries. The local default connection is:

```text
mongodb://localhost:27017/
```

You can change it with environment variables or the `.env` file:

```text
MONGO_URI=mongodb://localhost:27017/
MONGO_DB=digital_visitor_log
```

## Project Structure

```text
visitor-log-project/
  app.py
  camera.py
  db.py
  requirements.txt
  static/
    css/
      styles.css
    captures/
  templates/
    index.html
    success.html
    view.html
```

## Notes

The face matching in this project is intentionally simple for college demonstration purposes. It uses OpenCV face detection and histogram comparison, so it should be treated as a learning project rather than a security-grade biometric system.
