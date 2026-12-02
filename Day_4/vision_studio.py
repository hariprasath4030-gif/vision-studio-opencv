"""Interactive webcam studio built from the Day 4 OpenCV exercises.

Controls:
    1 - original camera view
    2 - grayscale view
    3 - Gaussian blur view
    4 - adaptive threshold view
    5 - edge detection view
    m - toggle motion detection
    s - save a snapshot in the snapshots folder
    r - start/stop recording in the recordings folder
    q - quit
"""

from __future__ import annotations

import time
from pathlib import Path

import cv2


ROOT = Path(__file__).resolve().parent
SNAPSHOT_DIR = ROOT / "snapshots"
RECORDING_DIR = ROOT / "recordings"


def add_overlay(
    frame: cv2.Mat,
    mode_name: str,
    fps: float,
    motion_enabled: bool,
    motion_detected: bool,
    recording: bool,
) -> cv2.Mat:
    """Add readable status information to a frame."""
    output = frame.copy()
    status = "MOTION" if motion_detected else "STABLE"
    motion_color = (0, 0, 255) if motion_detected else (0, 200, 0)

    cv2.rectangle(output, (0, 0), (output.shape[1], 78), (20, 20, 20), -1)
    cv2.putText(
        output,
        f"Vision Studio | Mode: {mode_name} | FPS: {fps:.1f}",
        (16, 28),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.62,
        (255, 255, 255),
        2,
    )
    cv2.putText(
        output,
        f"Motion: {'ON' if motion_enabled else 'OFF'} ({status})"
        f" | Recording: {'ON' if recording else 'OFF'}",
        (16, 59),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.52,
        motion_color if motion_enabled else (220, 220, 220),
        2,
    )
    return output


def create_writer(frame: cv2.Mat) -> tuple[cv2.VideoWriter, Path]:
    """Create an MP4 writer using the current camera frame dimensions."""
    RECORDING_DIR.mkdir(exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    path = RECORDING_DIR / f"vision_session_{timestamp}.mp4"
    height, width = frame.shape[:2]
    writer = cv2.VideoWriter(
        str(path),
        cv2.VideoWriter_fourcc(*"mp4v"),
        20.0,
        (width, height),
    )
    if not writer.isOpened():
        raise RuntimeError("Could not create the video recording file.")
    return writer, path


def process_frame(
    frame: cv2.Mat,
    mode: str,
    previous_gray: cv2.Mat | None,
    motion_enabled: bool,
) -> tuple[cv2.Mat, cv2.Mat, bool]:
    """Apply the selected effect and return the motion reference frame and state."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    motion_gray = cv2.GaussianBlur(gray, (21, 21), 0)
    motion_detected = False

    if mode == "Grayscale":
        processed = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    elif mode == "Blur":
        processed = cv2.GaussianBlur(frame, (41, 41), 0)
    elif mode == "Threshold":
        threshold = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2,
        )
        processed = cv2.cvtColor(threshold, cv2.COLOR_GRAY2BGR)
    elif mode == "Edges":
        edges = cv2.Canny(gray, 80, 160)
        processed = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    else:
        processed = frame

    if motion_enabled and previous_gray is not None:
        difference = cv2.absdiff(previous_gray, motion_gray)
        _, motion_mask = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
        motion_mask = cv2.morphologyEx(motion_mask, cv2.MORPH_OPEN, kernel)
        motion_mask = cv2.dilate(motion_mask, None, iterations=2)
        contours, _ = cv2.findContours(
            motion_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        for contour in contours:
            if cv2.contourArea(contour) < 500:
                continue
            motion_detected = True
            x, y, width, height = cv2.boundingRect(contour)
            cv2.rectangle(processed, (x, y), (x + width, y + height), (0, 0, 255), 2)

    return processed, motion_gray, motion_detected


def main() -> None:
    """Run the interactive camera application."""
    SNAPSHOT_DIR.mkdir(exist_ok=True)
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Camera not detected. Check the camera connection and permissions.")

    modes = {
        ord("1"): "Original",
        ord("2"): "Grayscale",
        ord("3"): "Blur",
        ord("4"): "Threshold",
        ord("5"): "Edges",
    }
    mode = "Original"
    motion_enabled = False
    previous_gray = None
    writer = None
    recording_path = None
    last_time = time.perf_counter()
    fps = 0.0

    try:
        while True:
            success, frame = camera.read()
            if not success:
                print("Cannot read a camera frame.")
                break

            now = time.perf_counter()
            elapsed = now - last_time
            if elapsed > 0:
                fps = 1.0 / elapsed
            last_time = now

            processed, previous_gray, motion_detected = process_frame(
                frame, mode, previous_gray, motion_enabled
            )
            display = add_overlay(
                processed,
                mode,
                fps,
                motion_enabled,
                motion_detected,
                writer is not None,
            )
            if writer is not None:
                writer.write(display)

            cv2.imshow("Vision Studio", display)
            key = cv2.waitKey(1) & 0xFF
            if key in modes:
                mode = modes[key]
            elif key == ord("m"):
                motion_enabled = not motion_enabled
            elif key == ord("s"):
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                snapshot_path = SNAPSHOT_DIR / f"snapshot_{timestamp}.jpg"
                cv2.imwrite(str(snapshot_path), display)
                print(f"Snapshot saved: {snapshot_path}")
            elif key == ord("r"):
                if writer is None:
                    writer, recording_path = create_writer(display)
                    print(f"Recording started: {recording_path}")
                else:
                    writer.release()
                    writer = None
                    print(f"Recording saved: {recording_path}")
                    recording_path = None
            elif key == ord("q"):
                break
    finally:
        camera.release()
        if writer is not None:
            writer.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
