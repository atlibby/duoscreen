import numpy as np
import cv2
from pathlib import Path
from mss import MSS
import platform as plat


def detect_platform():
    
    os_name = plat.system()
    os_release = plat.platform()

    if os_name.lower() == "windows":
        return "windows"
    
    elif os_name.lower() == "linux":
        if "microsoft" in os_release.lower():
            return "wsl"
        
        else:
            return "linux"

    elif os_name.lower() == "darwin":
        return "macos"

    else:
        return "unsupported"


def capture_frame(monitor_index=1):

    with MSS() as sct:
        monitor = sct.monitors[monitor_index]
        screenshot = sct.grab(monitor)
        ss_array = np.array(screenshot)
        bgr_array = cv2.cvtColor(ss_array, cv2.COLOR_BGRA2BGR)

    return bgr_array


def encode_frame(frame, quality):
    
    encode_params = [cv2.IMWRITE_JPEG_QUALITY, quality]
    success, encoded_image = cv2.imencode('.jpg', frame, encode_params)

    if not success:
        raise RuntimeError("JPEG encoding failed")
    
    byte_img = encoded_image.tobytes()

    return byte_img


def decode_frame(encoded_frame):
    
    encoded_numpy = np.array(encoded_frame, dtype=np.uint8)
    
    decoded_img = cv2.imdecode(encoded_numpy, cv2.IMREAD_COLOR)
    
    if decoded_img is not None:
        cv2.imwrite("test_output.jpg", decoded_img)

    else:
        raise RuntimeError

    return decoded_img


def save_bytes(encoded_frame, quality):
    bytes_written = Path(f"test_image_{quality}.jpg").write_bytes(encoded_frame)
    return bytes_written


def send_frame(connection, frame):

    connection.sendall(frame.tobytes())


def receive_frame(connection):

    data = connection.recv(1024)
    frame = np.frombuffer(data, dtype=np.uint8)
    return frame


if __name__ == "__main__":

    frame = capture_frame()
    quality = 90
    encoded_frame = encode_frame(frame, quality)
    encoded_bytes = len(encoded_frame)
    frame_bytes = frame.nbytes
    comp_ratio = frame_bytes/encoded_bytes
    reduc = (1-(encoded_bytes/frame_bytes)) * 100

    print(f"Dimensions of frame: {frame.shape}")
    print(f"Dtype of frame: {frame.dtype}")
    print(f"Number of bytes in frame: {frame.nbytes}")
    print(f"Number of encoded bytes: {encoded_bytes}")
    print(f"Compression ratio: {comp_ratio}")
    print(f"Size reduction: {reduc}")

    # replace with save_bytes(encoded_frame, quality)
    #cv2.imwrite(f"test_image_{quality}.jpg", encoded_frame)
    save_bytes(encoded_frame, quality)

    print(plat.system())
    print(plat.release())

