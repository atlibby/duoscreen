# TODO: import module for converting monitor/screen activity data as numpy array
import numpy as np
import cv2
from pathlib import Path
from mss import MSS

def capture_frame(monitor_index=1):
    with MSS() as sct:
        monitor = sct.monitors[monitor_index]
        screenshot = sct.grab(monitor)
        ss_array = np.array(screenshot)
        bgr_array = cv2.cvtColor(ss_array, cv2.COLOR_BGRA2BGR)

    return bgr_array

def encode_frame(frame):
    # TODO: implement jpeg compression

    '''create a list of JPEG encoding parameters
            include jpeg quality identifier
            include desired quality value
        
       call opencv's image encoding function
            specify jpeg as the image format
            pass the frame
            pass the encoding parameters
        
        store the returned success indicator
        store the returned compressed image buffer
        
        if encoding was unsuccessful:
            raise exception
        
        convert compressed buffer into python bytes
        
        return bytes'''
    pass

def send_frame(connection, frame):
    connection.sendall(frame.tobytes())

def receive_frame(connection):
    data = connection.recv(1024)
    frame = np.frombuffer(data, dtype=np.uint8)
    return frame

if __name__ == "__main__":
    frame = capture_frame()
    #print(f"Type of frame: {frame.type}")
    print(f"Dimensions of frame: {frame.shape}")
    print(f"Dtype of frame: {frame.dtype}")
    print(f"Number of bytes in frame: {frame.nbytes}")
    cv2.imwrite("test_image.png", frame)