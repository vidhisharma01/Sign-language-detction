from flask import Flask, render_template_string, Response, send_from_directory
import cv2
from ultralytics import YOLO

app = Flask(__name__)

# Load your YOLO model
model = YOLO(r"backend/best (3).pt")

# Serve index.html from frontend folder
@app.route('/')
def index():
    with open('frontend/index.html') as f:
        html_content = f.read()
    return render_template_string(html_content)

# Serve static CSS from frontend
@app.route('/frontend/<path:filename>')
def static_files(filename):
    return send_from_directory('frontend', filename)

# Video feed route
def generate_frames():
    cap = cv2.VideoCapture(0)
    while True:
        success, frame = cap.read()
        if not success:
            break

        # Run YOLO on the frame
        results = model(frame)
        annotated_frame = results[0].plot()

        _, buffer = cv2.imencode('.jpg', annotated_frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/video')
def video():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
