import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Limit file size to 16MB

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    """
    GET request: Renders the upload form.
    """
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    POST request: Processes the file upload.
    PRG Pattern: After processing, we REDIRECT to the 'files' page.
    This prevents the user from accidentally re-uploading if they refresh.
    """
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        return redirect(request.url)

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        # PRG: Post -> Redirect -> Get
        return redirect(url_for('list_files'))

@app.route('/files', methods=['GET'])
def list_files():
    """
    GET request: Shows the list of uploaded files.
    This is the page users see after the redirect.
    """
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    return render_template('files.html', files=files)

@app.route('/uploads/<filename>')
def download_file(filename):
    """Serve the file for download"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    # host='0.0.0.0' allows other devices on your network to access this page
    app.run(debug=True, host='0.0.0.0', port=5000)