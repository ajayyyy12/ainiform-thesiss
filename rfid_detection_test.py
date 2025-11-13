import cv2
from ultralytics import YOLO

# -----------------------
# SETTINGS
# -----------------------

model = YOLO("ict and eng.pt")
cap = cv2.VideoCapture(0)

# RFID Zone (ROI)
ROI = (300, 110, 460, 420)  # left, top, right, bottom
CONF_THRESHOLD = 0.65

# -----------------------
# FUNCTIONS
# -----------------------

def center_inside_roi(box, roi):
    """Return True if the center of the box is inside the ROI"""
    x1, y1, x2, y2 = map(int, box)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    rx1, ry1, rx2, ry2 = roi
    return rx1 <= cx <= rx2 and ry1 <= cy <= ry2

# -----------------------
# MAIN LOOP
# -----------------------

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Cannot open camera.")
        break

    results = model(frame, conf=CONF_THRESHOLD, verbose=False)
    annotated_frame = frame.copy()

    for i, box in enumerate(results[0].boxes.xyxy):
        x1, y1, x2, y2 = map(int, box)
        class_idx = int(results[0].boxes.cls[i])
        class_name = results[0].names[class_idx]

        # Highlight only if the box center is inside the RFID zone
        if center_inside_roi((x1, y1, x2, y2), ROI):
            color = (0, 255, 0)  # green
            label = f"✅ {class_name}"
        else:
            color = (100, 100, 100)  # gray
            label = f"{class_name}"

        cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(annotated_frame, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # Draw RFID zone
    cv2.rectangle(annotated_frame, (ROI[0], ROI[1]), (ROI[2], ROI[3]), (255, 255, 0), 2)
    cv2.putText(annotated_frame, "RFID Zone", (ROI[0], ROI[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    cv2.imshow("RFID Uniform Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
