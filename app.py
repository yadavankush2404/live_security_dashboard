import cv2
from deepface import DeepFace
import numpy as np

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise IOError("Cannot open webcam. Please check if it is connected and not in use by another application.")

print("Starting Security Dashboard...")
print("Press 'q' in the active window to quit.")

max_faces_detected = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to grab frame from webcam. Exiting.")
        break

    # Convert the color frame to grayscale for the Haar Cascade detector, which improves performance
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))

    person_count = len(faces)
    max_faces_detected = max(max_faces_detected, person_count)

    for (x, y, w, h) in faces:
        face_roi = frame[y:y+h, x:x+w]
        
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

     
        try:
            analysis = DeepFace.analyze(face_roi, actions=['emotion','age'], enforce_detection=False, align=True, silent=True)
            dominant_emotion = analysis[0]['dominant_emotion']
            age = analysis[0]['age']
        except Exception as e:
            dominant_emotion = "Unknown"
            dominant_gender = "Unknown"
            age = "Unknown"

        info_text = f"{dominant_emotion}, {age}"
        cv2.putText(frame, info_text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        upper_body_start_y = y + h
        upper_body_end_y = min(y + 2 * h, frame.shape[0]) 
        upper_body_roi = frame[upper_body_start_y:upper_body_end_y, x:x+w]

        dress_code_status = "Unknown"
        dress_code_color = (0, 255, 255)

        if upper_body_roi.size > 0:
            hsv_roi = cv2.cvtColor(upper_body_roi, cv2.COLOR_BGR2HSV)
            lower_blue = np.array([100, 150, 0])
            upper_blue = np.array([140, 255, 255])
            mask = cv2.inRange(hsv_roi, lower_blue, upper_blue)
            
            blue_ratio = cv2.countNonZero(mask) / (upper_body_roi.size / 3)

            if blue_ratio > 0.1:
                dress_code_status = "Compliant"
                dress_code_color = (0, 255, 0) 
            else:
                dress_code_status = "Non-Compliant"
                dress_code_color = (0, 0, 255) 
        
        cv2.putText(frame, f"Dress: {dress_code_status}", (x, y + h + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, dress_code_color, 2)


    cv2.putText(frame, f'Persons Detected: {person_count}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, f'Max Persons Detected: {max_faces_detected}', (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)


    overcrowd_status = "Compliant" if person_count <= 1 else "Non-Compliant"
    overcrowd_color = (0, 255, 0) if overcrowd_status == "Compliant" else (0, 0, 255)
    cv2.putText(frame, f'Overcrowding: {overcrowd_status}', (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.8, overcrowd_color, 2)

    cv2.imshow('Live Security & Compliance Dashboard', frame)

    if cv2.waitKey(60) & 0xFF == ord('q'):
        print("'q' pressed, shutting down.")
        break

cap.release()
cv2.destroyAllWindows()
print("Webcam feed ended and resources released.")