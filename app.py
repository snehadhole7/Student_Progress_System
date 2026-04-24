from flask import Flask, request, jsonify, send_from_directory
from student import check_login, get_student_result

# Flask app setup (static + template folder dono 'website')
app = Flask(__name__, static_folder='website', template_folder='website')

# Serve the main page (index.html)
@app.route('/')
def home():
    return send_from_directory('website', 'index.html')

# Serve all other static files (CSS, JS, images, etc.)
@app.route('/<path:path>')
def serve_files(path):
    return send_from_directory('website', path)

# Login API
@app.route('/login')
def login():
    regno = request.args.get('regno')
    password = request.args.get('password')

    if not regno or not password:
        return jsonify({"success": False})

    if check_login(int(regno), password):
        data = get_student_result(int(regno))
        data["success"] = True
        return jsonify(data)
    else:
        return jsonify({"success": False})

if __name__ == '__main__':
    app.run(debug=True)
