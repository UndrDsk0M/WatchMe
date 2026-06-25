import cv2
import numpy as np


def load_video_frames(
    video_path="video.mp4",
    width=128,
    height=64,
    target_fps=25,
    threshold=128,
):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open video file: {video_path}")

    original_fps = cap.get(cv2.CAP_PROP_FPS) or target_fps
    frames = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frames.append(gray)

    cap.release()

    if not frames:
        return [], []

    if original_fps <= 0:
        original_fps = target_fps

    if abs(original_fps - target_fps) < 1e-2:
        processed_frames = frames
    else:
        processed_frames = []
        frame_count = len(frames)
        duration = frame_count / original_fps
        target_frame_count = int(round(duration * target_fps))
        for i in range(target_frame_count):
            source_index = int(round(i * (original_fps / target_fps)))
            source_index = min(source_index, frame_count - 1)
            processed_frames.append(frames[source_index])

    bitmap_frames = [
        (frame >= threshold).astype(np.uint8).tolist()
        for frame in processed_frames
    ]

    return processed_frames, bitmap_frames


def bitmap_to_c_array(bitmap, name="logo"):
    rows = []
    for row in bitmap:
        values = ", ".join(f"0x{pixel * 0xFF:02X}" for pixel in row)
        rows.append(f"  {values}")

    body = ",\n".join(rows)


if __name__ == "__main__":
    frames, bitmap_frames = load_video_frames()
    print(f"Loaded {len(frames)} frames")
    print(f"Converted to {len(bitmap_frames)} bitmap frames")

    with open("bitmap_frames.txt", "w") as f:
        for i, bitmap in enumerate(bitmap_frames):
            f.write(f"Frame {i}:\n")
            for row in bitmap:
                f.write("".join(str(pixel) for pixel in row) + "\n")
            f.write("\n")
