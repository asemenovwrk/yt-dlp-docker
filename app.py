from flask import Flask, render_template, request, jsonify
import subprocess
import os
import re

app = Flask(__name__)

OUTPUT_DIR = 'output'

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def is_valid_youtube_url(url):
    youtube_regex = r'(https?://)?(www\.)?(youtube\.com/(watch\?v=|embed/|v/)|youtu\.be/)[\w-]+'
    return re.match(youtube_regex, url) is not None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        
        if not url:
            return jsonify({'status': 'error', 'message': 'Please provide a YouTube URL'}), 400
        
        if not is_valid_youtube_url(url):
            return jsonify({'status': 'error', 'message': 'Invalid YouTube URL format'}), 400
        
        output_template = os.path.join(OUTPUT_DIR, '%(title)s.%(ext)s')
        
        result = subprocess.run(
            ['./yt-dlp', '-o', output_template, url],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            return jsonify({
                'status': 'success',
                'message': 'Video downloaded successfully!'
            })
        else:
            error_message = result.stderr if result.stderr else 'Unknown error occurred'
            return jsonify({
                'status': 'error',
                'message': f'Download failed: {error_message[:200]}'
            }), 500
            
    except subprocess.TimeoutExpired:
        return jsonify({
            'status': 'error',
            'message': 'Download timeout - video might be too large'
        }), 500
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Server error: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)