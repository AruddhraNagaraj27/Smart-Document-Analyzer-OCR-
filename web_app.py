"""
Smart Document Analyzer - Web Dashboard
Modern web interface for document analysis
"""

from flask import Flask, render_template_string, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
from pathlib import Path
import json
from main import SmartDocumentAnalyzer
from enhanced_report import EnhancedReportGenerator
import io
import base64
from PIL import Image

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Document Analyzer - Web Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        :root {
            --primary: #667eea;
            --secondary: #764ba2;
            --success: #27ae60;
            --danger: #e74c3c;
            --light: #f8f9fa;
            --dark: #2c3e50;
            --border: #e0e0e0;
        }
        
        body {
            font-family: 'Segoe UI', 'Roboto', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .navbar {
            background: white;
            padding: 20px 40px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 30px;
            border-radius: 10px;
        }
        
        .navbar h1 {
            color: var(--primary);
            font-size: 1.8em;
        }
        
        .navbar p {
            color: #666;
            margin-top: 5px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .main-grid {
            display: grid;
            grid-template-columns: 1fr 2fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .card h2 {
            color: var(--dark);
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        .upload-area {
            border: 3px dashed var(--primary);
            border-radius: 8px;
            padding: 40px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        }
        
        .upload-area:hover {
            border-color: var(--secondary);
            background: linear-gradient(135deg, #667eea25 0%, #764ba225 100%);
        }
        
        .upload-area.dragover {
            border-color: var(--secondary);
            background: linear-gradient(135deg, #667eea35 0%, #764ba235 100%);
        }
        
        .upload-area p {
            color: #666;
            margin: 10px 0;
        }
        
        #fileInput {
            display: none;
        }
        
        .preview-img {
            max-width: 100%;
            max-height: 300px;
            margin-top: 20px;
            border-radius: 6px;
        }
        
        .settings {
            margin-top: 25px;
        }
        
        .setting-group {
            margin-bottom: 20px;
        }
        
        .setting-group label {
            display: block;
            margin-bottom: 8px;
            color: var(--dark);
            font-weight: 500;
        }
        
        select, input {
            width: 100%;
            padding: 10px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 1em;
        }
        
        select:focus, input:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .button-group {
            display: flex;
            gap: 10px;
            margin-top: 25px;
        }
        
        button {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 6px;
            font-size: 1em;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
            color: white;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
        }
        
        .btn-primary:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }
        
        .btn-secondary {
            background: var(--light);
            color: var(--dark);
            border: 1px solid var(--border);
        }
        
        .btn-secondary:hover {
            background: #e8e8e8;
        }
        
        .results-section {
            margin-top: 30px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin: 20px 0;
        }
        
        .stat {
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }
        
        .stat-value {
            font-size: 2em;
            font-weight: bold;
        }
        
        .stat-label {
            font-size: 0.85em;
            opacity: 0.9;
            margin-top: 5px;
        }
        
        .tabs {
            display: flex;
            gap: 0;
            margin: 20px 0;
            border-bottom: 2px solid var(--border);
        }
        
        .tab {
            padding: 12px 20px;
            background: none;
            border: none;
            cursor: pointer;
            color: #666;
            font-weight: 500;
            border-bottom: 3px solid transparent;
            transition: all 0.3s;
        }
        
        .tab.active {
            color: var(--primary);
            border-bottom-color: var(--primary);
        }
        
        .tab-content {
            display: none;
            animation: fadeIn 0.3s;
        }
        
        .tab-content.active {
            display: block;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        .text-display {
            background: var(--light);
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 15px;
            max-height: 400px;
            overflow-y: auto;
            white-space: pre-wrap;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            line-height: 1.6;
        }
        
        .entity-list {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin: 10px 0;
        }
        
        .entity-tag {
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
            color: white;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.9em;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 20px;
        }
        
        .spinner {
            border: 4px solid var(--light);
            border-top: 4px solid var(--primary);
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 10px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .alert {
            padding: 15px;
            border-radius: 6px;
            margin: 15px 0;
            display: none;
        }
        
        .alert.error {
            background: #ffebee;
            border-left: 4px solid var(--danger);
            color: #c62828;
        }
        
        .alert.success {
            background: #e8f5e9;
            border-left: 4px solid var(--success);
            color: #2e7d32;
        }
        
        .alert.show {
            display: block;
        }
        
        @media (max-width: 768px) {
            .main-grid {
                grid-template-columns: 1fr;
            }
            
            .navbar {
                padding: 20px;
            }
            
            .navbar h1 {
                font-size: 1.5em;
            }
        }
    </style>
</head>
<body>
    <div class="navbar">
        <h1>📄 Smart Document Analyzer</h1>
        <p>Professional OCR & NLP Document Processing</p>
    </div>
    
    <div class="container">
        <div class="main-grid">
            <!-- Upload Panel -->
            <div class="card">
                <h2>📤 Upload Document</h2>
                
                <div class="upload-area" id="uploadArea">
                    <div style="font-size: 2em;">📎</div>
                    <p><strong>Click to upload or drag and drop</strong></p>
                    <p style="font-size: 0.9em;">PNG, JPG, BMP, TIFF</p>
                </div>
                <input type="file" id="fileInput" accept=".png,.jpg,.jpeg,.bmp,.tiff,.gif">
                <img id="previewImg" class="preview-img" style="display: none;">
                
                <div class="settings">
                    <div class="setting-group">
                        <label for="language">🌍 Language:</label>
                        <select id="language">
                            <option value="eng">English</option>
                            <option value="hin">Hindi</option>
                            <option value="spa">Spanish</option>
                            <option value="fra">French</option>
                            <option value="deu">German</option>
                            <option value="por">Portuguese</option>
                        </select>
                    </div>
                    
                    <div class="setting-group">
                        <label for="outputFormat">📊 Output Format:</label>
                        <select id="outputFormat">
                            <option value="json">JSON</option>
                            <option value="html">HTML Report</option>
                            <option value="txt">Text</option>
                            <option value="all">All Formats</option>
                        </select>
                    </div>
                    
                    <div class="setting-group">
                        <label>
                            <input type="checkbox" id="enablePreprocess" checked>
                            Enable Image Preprocessing
                        </label>
                    </div>
                    
                    <div class="setting-group">
                        <label>
                            <input type="checkbox" id="extractConfidence">
                            Extract Confidence Scores
                        </label>
                    </div>
                </div>
                
                <div class="button-group">
                    <button class="btn-primary" id="analyzeBtn" disabled>
                        🔍 Analyze Document
                    </button>
                </div>
                
                <div id="alert" class="alert"></div>
                
                <div id="loading" class="loading">
                    <div class="spinner"></div>
                    <p>Analyzing document...</p>
                </div>
            </div>
            
            <!-- Results Panel -->
            <div class="card">
                <h2>📊 Analysis Results</h2>
                
                <div id="statsContainer" style="display: none;">
                    <div class="stats-grid">
                        <div class="stat">
                            <div class="stat-value" id="lineCount">0</div>
                            <div class="stat-label">Lines</div>
                        </div>
                        <div class="stat">
                            <div class="stat-value" id="wordCount">0</div>
                            <div class="stat-label">Words</div>
                        </div>
                        <div class="stat">
                            <div class="stat-value" id="charCount">0</div>
                            <div class="stat-label">Characters</div>
                        </div>
                        <div class="stat">
                            <div class="stat-value" id="entityCount">0</div>
                            <div class="stat-label">Entities</div>
                        </div>
                    </div>
                    
                    <!-- Tabs -->
                    <div class="tabs">
                        <button class="tab active" onclick="switchTab('text')">📖 Text</button>
                        <button class="tab" onclick="switchTab('entities')">🏷️ Entities</button>
                        <button class="tab" onclick="switchTab('patterns')">🔎 Patterns</button>
                    </div>
                    
                    <!-- Text Tab -->
                    <div id="text" class="tab-content active">
                        <div class="text-display" id="extractedText"></div>
                    </div>
                    
                    <!-- Entities Tab -->
                    <div id="entities" class="tab-content">
                        <div id="entitiesContainer"></div>
                    </div>
                    
                    <!-- Patterns Tab -->
                    <div id="patterns" class="tab-content">
                        <div id="patternsContainer"></div>
                    </div>
                    
                    <!-- Download Buttons -->
                    <div class="button-group" style="margin-top: 20px;">
                        <button class="btn-secondary" onclick="downloadJSON()">📥 JSON</button>
                        <button class="btn-secondary" onclick="downloadHTML()">📄 HTML</button>
                        <button class="btn-secondary" onclick="downloadTXT()">📝 Text</button>
                    </div>
                </div>
                
                <div id="noResults" style="text-align: center; color: #999; padding: 40px;">
                    <p style="font-size: 3em;">📁</p>
                    <p>Upload a document to see results here</p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let analysisResult = null;
        let structuredData = null;
        let uploadedFile = null;
        
        // File upload handling
        const uploadArea = document.getElementById('uploadArea');
        const fileInput = document.getElementById('fileInput');
        const analyzeBtn = document.getElementById('analyzeBtn');
        
        uploadArea.addEventListener('click', () => fileInput.click());
        
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });
        
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                handleFile(files[0]);
            }
        });
        
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                handleFile(e.target.files[0]);
            }
        });
        
        function handleFile(file) {
            if (!file.type.startsWith('image/')) {
                showAlert('Please upload an image file', 'error');
                return;
            }
            
            uploadedFile = file;
            analyzeBtn.disabled = false;
            
            const reader = new FileReader();
            reader.onload = (e) => {
                const previewImg = document.getElementById('previewImg');
                previewImg.src = e.target.result;
                previewImg.style.display = 'block';
            };
            reader.readAsDataURL(file);
        }
        
        analyzeBtn.addEventListener('click', analyzeDocument);
        
        async function analyzeDocument() {
            if (!uploadedFile) {
                showAlert('Please upload a document first', 'error');
                return;
            }
            
            const formData = new FormData();
            formData.append('file', uploadedFile);
            formData.append('language', document.getElementById('language').value);
            formData.append('extract_confidence', document.getElementById('extractConfidence').checked);
            formData.append('preprocess', document.getElementById('enablePreprocess').checked);
            
            document.getElementById('loading').style.display = 'block';
            analyzeBtn.disabled = true;
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    analysisResult = data.analysis;
                    structuredData = data.structured_data;
                    displayResults();
                    showAlert('Document analyzed successfully!', 'success');
                } else {
                    showAlert(data.error || 'Analysis failed', 'error');
                }
            } catch (error) {
                showAlert('Error: ' + error.message, 'error');
            } finally {
                document.getElementById('loading').style.display = 'none';
                analyzeBtn.disabled = false;
            }
        }
        
        function displayResults() {
            // Update stats
            document.getElementById('lineCount').textContent = analysisResult.lines?.length || 0;
            document.getElementById('wordCount').textContent = analysisResult.words?.length || 0;
            document.getElementById('charCount').textContent = analysisResult.character_count || 0;
            document.getElementById('entityCount').textContent = 
                Object.values(structuredData.entities || {}).reduce((sum, arr) => sum + arr.length, 0);
            
            // Display text
            document.getElementById('extractedText').textContent = analysisResult.raw_text || 'No text extracted';
            
            // Display entities
            let entitiesHtml = '';
            for (const [type, entities] of Object.entries(structuredData.entities || {})) {
                if (entities.length > 0) {
                    entitiesHtml += `<h3>${type}</h3><div class="entity-list">`;
                    entities.forEach(entity => {
                        entitiesHtml += `<span class="entity-tag">${entity}</span>`;
                    });
                    entitiesHtml += '</div>';
                }
            }
            document.getElementById('entitiesContainer').innerHTML = entitiesHtml || '<p>No entities found</p>';
            
            // Display patterns
            let patternsHtml = '';
            for (const [type, matches] of Object.entries(structuredData.patterns || {})) {
                if (matches.length > 0) {
                    patternsHtml += `<h3>${type.replace('_', ' ').toUpperCase()}</h3><div class="entity-list">`;
                    matches.slice(0, 10).forEach(match => {
                        patternsHtml += `<span class="entity-tag">${match}</span>`;
                    });
                    patternsHtml += '</div>';
                }
            }
            document.getElementById('patternsContainer').innerHTML = patternsHtml || '<p>No patterns found</p>';
            
            // Show results, hide placeholder
            document.getElementById('noResults').style.display = 'none';
            document.getElementById('statsContainer').style.display = 'block';
        }
        
        function switchTab(tabName) {
            // Hide all tabs
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            document.querySelectorAll('.tab').forEach(btn => {
                btn.classList.remove('active');
            });
            
            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
        }
        
        function showAlert(message, type) {
            const alert = document.getElementById('alert');
            alert.textContent = message;
            alert.className = `alert ${type} show`;
            setTimeout(() => alert.classList.remove('show'), 4000);
        }
        
        function downloadJSON() {
            const data = {
                analysis: analysisResult,
                structured_data: structuredData,
                timestamp: new Date().toISOString()
            };
            const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
            downloadBlob(blob, 'analysis_result.json');
        }
        
        function downloadHTML() {
            // For now, just show a message
            showAlert('HTML download feature coming soon!', 'success');
        }
        
        function downloadTXT() {
            const text = analysisResult.raw_text || '';
            const blob = new Blob([text], { type: 'text/plain' });
            downloadBlob(blob, 'extracted_text.txt');
        }
        
        function downloadBlob(blob, filename) {
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/analyze', methods=['POST'])
def analyze_api():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Get parameters
        lang = request.form.get('language', 'eng')
        extract_confidence = request.form.get('extract_confidence') == 'true'
        preprocess = request.form.get('preprocess') == 'true'
        
        # Analyze document
        analyzer = SmartDocumentAnalyzer(lang=lang, preprocess=preprocess)
        analysis_result, structured_data = analyzer.analyze_document(
            filepath,
            extract_confidence=extract_confidence
        )
        
        # Clean up
        os.remove(filepath)
        
        return jsonify({
            'analysis': analysis_result,
            'structured_data': structured_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
