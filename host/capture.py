# TODO: import module for converting monitor/screen activity data as numpy array
import numpy as np
import cv2
import pyautogui

def capture_frame():
    screenshot = pyautogui.screenshot()
    return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

def encode_frame(frame):
    return np.array(frame)

def send_frame(connection, frame):
    connection.sendall(frame.tobytes())

def receive_frame(connection):
    data = connection.recv(1024)
    frame = np.frombuffer(data, dtype=np.uint8)
    return frame

if __name__ == "__main__":
    frame = capture_frame()
    print(f"Type of frame: {frame.type}")
    print(f"Dimensions of frame: {frame.shape}")