import cv2
import mediapipe as mp


mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils


cap = cv2.VideoCapture(0)


if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()


with mp_face_detection.FaceDetection(
    min_detection_confidence=0.5) as face_detection:
    

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            print("Ignoring empty camera frame.")
            continue

       
        frame = cv2.flip(frame, 1)

     
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

   
        results = face_detection.process(rgb_frame)

       
        if results.detections:
            for detection in results.detections:
             
                bboxC = detection.location_data.relative_bounding_box
                ih, iw, _ = frame.shape
                x, y, w, h = int(bboxC.xmin * iw), int(bboxC.ymin * ih), \
                            int(bboxC.width * iw), int(bboxC.height * ih)

                
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
              
                score = detection.score[0]
                cv2.putText(frame, f'Face: {int(score * 100)}%', (x, y - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        
        cv2.imshow('Real-Time Face Detection', frame)
        
      
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()