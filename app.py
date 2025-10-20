from flask import Flask, render_template, request, jsonify, send_file
import os
import json
from video_generator import VideoGenerator
from script_generator import ScriptGenerator

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'output'

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

video_gen = VideoGenerator()
script_gen = ScriptGenerator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-video', methods=['POST'])
def generate_video():
    try:
        data = request.json

        # Extract parameters
        gender = data.get('gender', 'male')  # 'male' or 'female'
        script = data.get('script', '')
        products = data.get('products', [])  # List of product names/URLs

        # Use logo from config (supports both local and Replit)
        from config import LOGO_PATH
        logo_path = LOGO_PATH if LOGO_PATH else "logo.png"

        # Validate inputs
        if not script:
            return jsonify({'error': 'Script is required'}), 400

        # Generate video
        output_path = video_gen.create_video(
            gender=gender,
            script=script,
            products=products,
            logo_path=logo_path
        )

        return jsonify({
            'success': True,
            'video_path': output_path,
            'message': 'Video generated successfully'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_video(filename):
    file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
    return send_file(file_path, as_attachment=True)

@app.route('/search-products', methods=['POST'])
def search_products():
    try:
        data = request.json
        query = data.get('query', '')

        if not query:
            return jsonify({'error': 'Query is required'}), 400

        # Search for product images
        images = video_gen.search_product_images(query)

        return jsonify({
            'success': True,
            'images': images
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/generate-script', methods=['POST'])
def generate_script():
    try:
        data = request.json

        products = data.get('products', [])
        template = data.get('template', 'promozionale')
        tone = data.get('tone', 'professionale')
        duration = data.get('duration', 'medio')

        # Generate script
        if template == 'custom':
            script = script_gen.generate_custom_script(
                products=products,
                tone=tone,
                duration=duration
            )
        else:
            script = script_gen.generate_script(
                products=products,
                template_type=template
            )

        return jsonify({
            'success': True,
            'script': script
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get-templates', methods=['GET'])
def get_templates():
    try:
        templates = script_gen.get_templates_list()
        return jsonify({
            'success': True,
            'templates': templates
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
