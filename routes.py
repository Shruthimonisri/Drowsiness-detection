from flask import Blueprint, render_template, request, jsonify, Response
from .db import get_db
import threading
from cv_module.drowsiness_detector import DrowsinessDetector
import time

main = Blueprint('main', __name__)

detector = None
detection_thread = None
is_detecting = False
current_ear = 0.0
current_status = 'awake'

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/logs')
def logs():
    return render_template('logs.html')

@main.route('/start_detection', methods=['POST'])
def start_detection():
    global detector, detection_thread, is_detecting
    if not is_detecting:
        detector = DrowsinessDetector()
        detection_thread = threading.Thread(target=detector.run_detection)
        detection_thread.start()
        is_detecting = True
        return jsonify({'status': 'started'})
    return jsonify({'status': 'already running'})

@main.route('/stop_detection', methods=['POST'])
def stop_detection():
    global detector, detection_thread, is_detecting
    if is_detecting:
        detector.stop()
        detection_thread.join()
        is_detecting = False
        return jsonify({'status': 'stopped'})
    return jsonify({'status': 'not running'})

@main.route('/get_status')
def get_status():
    global current_ear, current_status
    return jsonify({'is_detecting': is_detecting, 'ear': current_ear, 'status': current_status})

@main.route('/get_logs')
def get_logs():
    db = get_db()
    logs = db.execute('SELECT * FROM drowsiness_events ORDER BY timestamp DESC').fetchall()
    return jsonify([dict(log) for log in logs])

@main.route('/clear_logs', methods=['POST'])
def clear_logs():
    db = get_db()
    db.execute('DELETE FROM drowsiness_events')
    db.commit()
    return jsonify({'status': 'cleared'})

def gen():
    global detector
    while True:
        if detector:
            frame = detector.get_frame()
            if frame is not None:
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        time.sleep(0.1)

@main.route('/video_feed')
def video_feed():
    return Response(gen(), mimetype='multipart/x-mixed-replace; boundary=frame')