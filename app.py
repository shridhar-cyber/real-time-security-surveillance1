from flask import Flask, Response, render_template_string
from detect import generate_frames

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Security Surveillance</title>
</head>
<body>
    <h1>Real-Time Security Surveillance</h1>
    <img src="/video" width="720">
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)
