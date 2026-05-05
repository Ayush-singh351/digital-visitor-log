# Project Synopsis

## Title

Digital Visitor Log With Facial Recognition

## Introduction

The Digital Visitor Log With Facial Recognition is a web-based visitor management system designed to replace traditional paper-based visitor registers. In many colleges, offices, and institutions, visitor details are still recorded manually, which can lead to slow entry processing, poor record management, difficulty in searching old entries, and reduced security.

This project provides a digital solution where visitor information is entered through a web form, the visitor's face photo is captured using the system camera, and the record is stored in a MongoDB database. The system also performs basic facial detection and compares the captured face with previous visitor records to identify possible returning visitors.

## Objective

The main objective of this project is to develop a simple, secure, and user-friendly digital visitor log system using Flask, MongoDB, OpenCV, and browser camera access.

The specific objectives are:

- To record visitor details digitally.
- To capture visitor face photos through the browser camera.
- To store visitor information in MongoDB.
- To detect whether a clear face is present in the captured image.
- To identify possible returning visitors using basic face comparison.
- To provide a professional dashboard for viewing visitor records.
- To reduce dependency on manual visitor registers.

## Problem Statement

Manual visitor registers are difficult to maintain, search, and secure. They can be damaged, misplaced, or manipulated. Searching past visitor records manually takes time, and there is no automatic way to verify whether a visitor has visited earlier.

The proposed system solves this problem by digitizing the visitor entry process and adding face photo capture with basic facial recognition support.

## Scope Of The Project

This project is suitable for colleges, offices, hostels, departments, libraries, and small organizations where visitor records need to be maintained. The system can be used at a reception desk or security gate to log visitors and view their previous visit history.

The current version is designed for academic demonstration. It can be enhanced later with login authentication, advanced face recognition models, ID card scanning, email alerts, and cloud deployment.

## Existing System

In the existing manual system:

- Visitor details are written in a paper register.
- Searching old records is slow.
- Visitor photos are not stored.
- There is no automatic returning-visitor identification.
- Records can be lost or damaged.
- Report generation is difficult.

## Proposed System

The proposed system is a Flask-based web application that allows security staff or reception users to enter visitor details, capture the visitor's photo, and save the information in MongoDB.

The system includes:

- Visitor entry form.
- Browser camera photo capture.
- MongoDB database storage.
- Visitor records dashboard.
- Face detection using OpenCV.
- Simple comparison with previous visitor photos.
- MongoDB online/offline status indicator.

## Modules

### 1. Visitor Entry Module

This module collects visitor information such as name, phone number, purpose of visit, and person to meet.

### 2. Face Capture Module

This module uses the browser camera to capture a visitor photo before saving the entry.

### 3. Facial Detection And Matching Module

This module uses OpenCV to detect a face in the captured image. It also compares the new face image with previously stored visitor images to identify possible returning visitors.

### 4. Database Module

This module stores and retrieves visitor records from MongoDB. The database used is `digital_visitor_log` and the collection used is `visitors`.

### 5. Records Dashboard Module

This module displays all saved visitor records with photo, date and time, purpose, person to meet, face status, and possible match information.

## Technology Used

- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: MongoDB
- Computer Vision: OpenCV
- Driver: PyMongo
- Environment Management: python-dotenv
- Browser Camera: MediaDevices API

## Hardware Requirements

- Processor: Intel i3 or above
- RAM: 4 GB minimum
- Storage: 500 MB free space
- Camera: Laptop webcam or external webcam

## Software Requirements

- Windows operating system
- Python 3
- Flask
- MongoDB Community Server
- MongoDB Compass
- OpenCV
- VS Code or any code editor
- Modern web browser

## Database Design

Database name:

```text
digital_visitor_log
```

Collection name:

```text
visitors
```

Main fields:

- `id`
- `timestamp`
- `date`
- `name`
- `phone`
- `purpose`
- `person_to_meet`
- `photo`
- `face_status`
- `matched_visitor`
- `similarity`

## Methodology

The project follows these steps:

1. The user opens the web application.
2. Visitor details are entered in the form.
3. The camera is started from the browser.
4. A face photo is captured.
5. The image is saved in the `static/captures` folder.
6. OpenCV checks whether a face is detected.
7. The new photo is compared with previous visitor photos.
8. Visitor data is saved in MongoDB.
9. Records are displayed on the dashboard.

## Advantages

- Easy to use.
- Reduces paper work.
- Stores visitor records safely.
- Provides quick access to old records.
- Captures visitor photo for better identification.
- Shows possible returning visitors.
- Uses MongoDB for reliable database storage.
- Provides a clean and professional interface.

## Limitations

- The facial recognition is basic and intended for academic demonstration.
- Accuracy may vary based on camera quality and lighting.
- It does not include user login in the current version.
- Internet is required if MongoDB Atlas is used.
- Local MongoDB service must be running if local database is used.

## Future Enhancements

- Admin login and role-based access.
- Advanced facial recognition model.
- Visitor check-in and check-out time.
- ID proof upload.
- Email or SMS notification to host.
- Export records to PDF or Excel.
- Cloud deployment.
- QR code visitor pass generation.
- Search and filter options in records dashboard.

## Expected Outcome

The expected outcome of this project is a working web application that can digitally manage visitor entries, capture visitor face photos, store records in MongoDB, and display visitor history through a professional dashboard.

## Conclusion

The Digital Visitor Log With Facial Recognition project provides a modern approach to visitor management. It improves record keeping, reduces manual work, and adds an extra layer of identity support through face photo capture and basic facial matching. This system is useful as a minor project because it combines web development, database management, and computer vision concepts in one practical application.
