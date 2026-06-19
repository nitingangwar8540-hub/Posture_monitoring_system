import cv2
import mediapipe as mp
import time

from serial_manager import send_alert
from posture_detector import calculate_posture
from attention_tracker import detect_attention
from threshold_manager import check_thresholds
from timer_manager import update_timers
from score_manager import calculate_focus_percentage
from logger import save_session

# Initialize MediaPipe
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

# -----------------------------
# TIMERS
# -----------------------------

focused_time = 0
distracted_time = 0

continuous_distraction_time = 0
bad_posture_time = 0

prev_time = time.time()

# -----------------------------
# MAIN LOOP
# -----------------------------

while True:

    ret, frame = cap.read()

    if not ret:
        break

    current_time = time.time()

    dt = current_time - prev_time

    prev_time = current_time

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = pose.process(rgb_frame)

    warning = ""

    if results.pose_landmarks:

        # Draw landmarks
        mp_draw.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        # Extract landmarks
        landmarks = results.pose_landmarks.landmark

        nose = landmarks[0]

        left_shoulder = landmarks[11]

        right_shoulder = landmarks[12]

        # -----------------------------
        # POSTURE DETECTION
        # -----------------------------

        score, posture, posture_color = calculate_posture(
            nose,
            left_shoulder,
            right_shoulder
        )

        # -----------------------------
        # ATTENTION DETECTION
        # -----------------------------

        attention, attention_color = detect_attention(
            nose
        )

        # -----------------------------
        # TIMER MANAGEMENT
        # -----------------------------

        (
            focused_time,
            distracted_time,
            continuous_distraction_time,
            bad_posture_time
        ) = update_timers(
            attention,
            posture,
            dt,
            focused_time,
            distracted_time,
            continuous_distraction_time,
            bad_posture_time
        )

        # -----------------------------
        # FOCUS PERCENTAGE
        # -----------------------------

        focus_percentage = calculate_focus_percentage(
            focused_time,
            distracted_time
        )

        # -----------------------------
        # ALERT SYSTEM
        # -----------------------------

        warning = check_thresholds(
            continuous_distraction_time,
            bad_posture_time
        )

        # -----------------------------
        # SEND ALERT TO ESP32
        # -----------------------------

        if warning != "":

            send_alert(warning)

        # -----------------------------
        # DISPLAY
        # -----------------------------

        cv2.putText(
            frame,
            f"Posture Score: {score}",
            (20,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            posture_color,
            2
        )

        cv2.putText(
            frame,
            f"Posture: {posture}",
            (20,100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            posture_color,
            2
        )

        cv2.putText(
            frame,
            f"Attention: {attention}",
            (20,150),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            attention_color,
            2
        )

        cv2.putText(
            frame,
            f"Focused Time: {int(focused_time)}s",
            (20,220),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            f"Distracted Time: {int(distracted_time)}s",
            (20,260),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,0,255),
            2
        )

        cv2.putText(
            frame,
            f"Focus Percentage: {int(focus_percentage)}%",
            (20,300),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,255,255),
            2
        )

        cv2.putText(
            frame,
            f"Current Distraction: {int(continuous_distraction_time)}s",
            (20,340),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255,255,255),
            2
        )

        cv2.putText(
            frame,
            warning,
            (20,420),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            3
        )

    # Show output
    cv2.imshow("Posture Monitoring System", frame)

    # Exit on ESC
    if cv2.waitKey(1) == 27:
        break

# Save session data
save_session(
    focused_time,
    distracted_time,
    focus_percentage
)

# Cleanup
cap.release()
cv2.destroyAllWindows()