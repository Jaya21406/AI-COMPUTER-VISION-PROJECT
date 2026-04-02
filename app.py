from flask import Flask, render_template
import subprocess

app = Flask(__name__)

current_process = None  # track running module

@app.route('/')
def home():
    return render_template('index.html')

def start_process(command):
    global current_process

    # 🔥 Kill previous process
    if current_process is not None:
        current_process.terminate()

    # 🔥 Start new process
    current_process = subprocess.Popen(command)


@app.route('/hand')
def hand_tracking():
    start_process(["cv_env\\Scripts\\python", "modules/hand_tracking.py"])
    return "Hand Tracking Started"

@app.route('/face')
def face_emotion():
    start_process(["face_env\\Scripts\\python", "modules/face_emotion.py"])
    return "Face Emotion Started"

@app.route('/mirror')
def mirror_clone():
    start_process(["cv_env\\Scripts\\python", "modules/mirror_clone.py"])
    return "Mirror Clone Started"

@app.route('/air')
def air_swipe():
    start_process(["cv_env\\Scripts\\python", "modules/air_swipe.py"])
    return "Air Swipe Started"


if __name__ == '__main__':
    app.run(debug=True)