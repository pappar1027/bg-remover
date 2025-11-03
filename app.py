"""
Web application for background removal with live preview.
"""

from flask import Flask, render_template, request, send_file, jsonify
from werkzeug.utils import secure_filename
from background_remover import BackgroundRemover
import os
import io
from PIL import Image

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP, WEBP'}), 400
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)
        
        # Get processing options
        action = request.form.get('action', 'remove')
        color = request.form.get('color', '#FFFFFF')
        
        # Process the image
        remover = BackgroundRemover(upload_path)
        
        if action == 'remove':
            # Just remove background
            output_filename = f'nobg_{filename.rsplit(".", 1)[0]}.png'
            output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
            remover.remove(output_path)
        else:
            # Remove and fill with color
            output_filename = f'filled_{filename.rsplit(".", 1)[0]}.png'
            output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
            remover.fill(color, output_path, alpha_matting=True, alpha_matting_foreground_threshold=255, alpha_matting_background_threshold=5, alpha_matting_erode_size=12)
        
        return jsonify({
            'success': True,
            'filename': output_filename,
            'message': 'Image processed successfully!'
        })
    
    except Exception as e:
        return jsonify({'error': f'Processing failed: {str(e)}'}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Serve processed image for download."""
    try:
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        return send_file(output_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': f'File not found: {str(e)}'}), 404


@app.route('/preview/<filename>')
def preview_file(filename):
    """Serve processed image for preview."""
    try:
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        return send_file(output_path, mimetype='image/png')
    except Exception as e:
        return jsonify({'error': f'File not found: {str(e)}'}), 404


@app.route('/cleanup', methods=['POST'])
def cleanup():
    """Clean up uploaded and processed files."""
    try:
        # Clean uploads folder
        for filename in os.listdir(app.config['UPLOAD_FOLDER']):
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        # Clean outputs folder
        for filename in os.listdir(app.config['OUTPUT_FOLDER']):
            file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        return jsonify({'success': True, 'message': 'All files cleaned up'})
    except Exception as e:
        return jsonify({'error': f'Cleanup failed: {str(e)}'}), 500


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Background Remover Web App Starting...")
    print("="*50)
    print("\n📍 Server running at: http://localhost:5000")
    print("📸 Upload images and remove backgrounds!")
    print("\n⌨️  Press CTRL+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

