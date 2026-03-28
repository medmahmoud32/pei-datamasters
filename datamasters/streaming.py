import cv2
from django.http import StreamingHttpResponse

def video_stream(request):
    # Define the URL of the video stream
    stream_url = 'http://192.168.206.216/'

    # Open the video stream
    cap = cv2.VideoCapture(stream_url)

    def stream():
        while True:
            # Read a frame from the video stream
            ret, frame = cap.read()

            # Ensure frame is not None
            if not ret:
                break

            # Encode the frame as JPEG
            ret, jpeg = cv2.imencode('.jpg', frame)
            frame_bytes = jpeg.tobytes()

            # Yield the frame bytes for streaming
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

    # Return a streaming HTTP response
    return StreamingHttpResponse(stream(), content_type='multipart/x-mixed-replace; boundary=frame')
