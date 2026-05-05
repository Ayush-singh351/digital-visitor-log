import base64
from pathlib import Path


def save_capture(image_data, output_path):
    header, encoded = image_data.split(",", 1)
    image_bytes = base64.b64decode(encoded)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(image_bytes)


def analyze_face(photo_path, compare_with=None):
    try:
        import cv2
    except ImportError:
        return {
            "face_detected": True,
            "matched": False,
            "similarity": 0.0,
            "message": "OpenCV is not installed, so face detection was skipped.",
        }

    photo_path = str(photo_path)
    image = cv2.imread(photo_path)
    if image is None:
        return _result(False, False, 0.0)

    face = _extract_face(cv2, image)
    if face is None:
        return _result(False, False, 0.0)

    if compare_with is None:
        return _result(True, False, 0.0)

    other_image = cv2.imread(str(compare_with))
    if other_image is None:
        return _result(True, False, 0.0)

    other_face = _extract_face(cv2, other_image)
    if other_face is None:
        return _result(True, False, 0.0)

    similarity = _compare_faces(cv2, face, other_face)
    return _result(True, similarity >= 0.72, similarity)


def _extract_face(cv2, image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(cascade_path)
    faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))

    if len(faces) == 0:
        return None

    x, y, width, height = sorted(faces, key=lambda item: item[2] * item[3], reverse=True)[0]
    face = gray[y : y + height, x : x + width]
    return cv2.resize(face, (160, 160))


def _compare_faces(cv2, first_face, second_face):
    first_hist = cv2.calcHist([first_face], [0], None, [64], [0, 256])
    second_hist = cv2.calcHist([second_face], [0], None, [64], [0, 256])
    cv2.normalize(first_hist, first_hist)
    cv2.normalize(second_hist, second_hist)
    score = cv2.compareHist(first_hist, second_hist, cv2.HISTCMP_CORREL)
    return max(0.0, min(1.0, float(score)))


def _result(face_detected, matched, similarity):
    return {
        "face_detected": face_detected,
        "matched": matched,
        "similarity": similarity,
        "message": "",
    }
