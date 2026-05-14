"""
Enhanced HTML Report Generator with Modern UI
"""

import json
from datetime import datetime
from typing import Dict, List

class EnhancedReportGenerator:
    """Generate beautiful, modern HTML reports"""
    
    @staticmethod
    def generate_enhanced_html_report(analysis_result: Dict, structured_data: Dict, output_path: str) -> None:
        """Generate enhanced HTML report with modern UI"""
        
        # Prepare data
        lines = analysis_result.get('lines', [])
        words = analysis_result.get('words', [])
        raw_text = analysis_result.get('raw_text', '')
        entities = structured_data.get('entities', {})
        patterns = structured_data.get('patterns', {})
        text_stats = structured_data.get('text_statistics', {})
        key_info = structured_data.get('key_information', {})
        
        # Calculate statistics
        total_lines = len(lines)
        total_words = len(words)
        total_chars = analysis_result.get('character_count', 0)
        total_entities = sum(len(v) for v in entities.values())
        total_patterns = sum(len(v) for v in patterns.values())
        
        # Create HTML
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Document Analyzer - OCR Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        :root {{
            --primary: #3498db;
            --primary-dark: #2980b9;
            --success: #27ae60;
            --warning: #f39c12;
            --danger: #e74c3c;
            --secondary: #34495e;
            --light: #ecf0f1;
            --lighter: #f8f9fa;
            --dark: #2c3e50;
            --border: #ddd;
        }}
        
        body {{
            font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: var(--secondary);
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        /* Header */
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }}
        
        .header p {{
            font-size: 1.1em;
            opacity: 0.95;
        }}
        
        .timestamp {{
            margin-top: 15px;
            font-size: 0.9em;
            opacity: 0.9;
        }}
        
        /* Main Content */
        .content {{
            padding: 40px;
        }}
        
        /* Section */
        .section {{
            margin-bottom: 40px;
        }}
        
        .section-title {{
            font-size: 1.8em;
            color: var(--dark);
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 3px solid var(--primary);
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        
        .section-icon {{
            font-size: 1.5em;
        }}
        
        /* Dashboard Grid */
        .dashboard {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
            text-align: center;
        }}
        
        .stat-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        }}
        
        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            margin-bottom: 8px;
        }}
        
        .stat-label {{
            font-size: 0.9em;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        /* Variant stat cards */
        .stat-card.success {{
            background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
        }}
        
        .stat-card.info {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        }}
        
        .stat-card.warning {{
            background: linear-gradient(135deg, #f39c12 0%, #d68910 100%);
        }}
        
        /* Cards Grid */
        .cards-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .card {{
            background: var(--lighter);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 20px;
            transition: all 0.3s;
        }}
        
        .card:hover {{
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            border-color: var(--primary);
        }}
        
        .card-title {{
            font-size: 1.3em;
            color: var(--dark);
            margin-bottom: 15px;
            font-weight: 600;
        }}
        
        .card-content {{
            line-height: 1.8;
        }}
        
        .tag {{
            display: inline-block;
            background: var(--primary);
            color: white;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            margin: 5px 5px 5px 0;
            font-weight: 500;
        }}
        
        .tag.entity {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        }}
        
        .tag.pattern {{
            background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
        }}
        
        /* Text Display */
        .text-box {{
            background: var(--lighter);
            border-left: 4px solid var(--success);
            padding: 20px;
            border-radius: 6px;
            white-space: pre-wrap;
            word-break: break-word;
            max-height: 500px;
            overflow-y: auto;
            font-family: 'Courier New', monospace;
            font-size: 0.95em;
            line-height: 1.6;
            color: #333;
        }}
        
        .text-box::-webkit-scrollbar {{
            width: 8px;
        }}
        
        .text-box::-webkit-scrollbar-track {{
            background: var(--light);
            border-radius: 10px;
        }}
        
        .text-box::-webkit-scrollbar-thumb {{
            background: var(--primary);
            border-radius: 10px;
        }}
        
        /* Tables */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            background: white;
            border-radius: 6px;
            overflow: hidden;
        }}
        
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid var(--border);
        }}
        
        tr:hover {{
            background: var(--lighter);
        }}
        
        tr:last-child td {{
            border-bottom: none;
        }}
        
        /* Info Boxes */
        .info-box {{
            background: #e3f2fd;
            border-left: 4px solid #2196F3;
            padding: 15px;
            border-radius: 4px;
            margin: 15px 0;
        }}
        
        .success-box {{
            background: #e8f5e9;
            border-left: 4px solid #4caf50;
        }}
        
        .warning-box {{
            background: #fff3e0;
            border-left: 4px solid #ff9800;
        }}
        
        .danger-box {{
            background: #ffebee;
            border-left: 4px solid #f44336;
        }}
        
        /* Progress Bar */
        .progress {{
            width: 100%;
            height: 25px;
            background: var(--light);
            border-radius: 12px;
            overflow: hidden;
            margin: 10px 0;
        }}
        
        .progress-bar {{
            height: 100%;
            background: linear-gradient(90deg, var(--primary), var(--primary-dark));
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 0.85em;
            font-weight: bold;
            transition: width 0.3s;
        }}
        
        /* Footer */
        .footer {{
            background: var(--dark);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .footer-content {{
            margin-bottom: 10px;
        }}
        
        .footer-links {{
            margin-top: 15px;
            font-size: 0.9em;
        }}
        
        .footer-links a {{
            color: var(--light);
            text-decoration: none;
            margin: 0 15px;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .header {{
                padding: 30px 20px;
            }}
            
            .header h1 {{
                font-size: 1.8em;
            }}
            
            .content {{
                padding: 20px;
            }}
            
            .dashboard {{
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            }}
            
            .cards-grid {{
                grid-template-columns: 1fr;
            }}
        }}
        
        /* Animations */
        @keyframes fadeIn {{
            from {{
                opacity: 0;
                transform: translateY(10px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        .section {{
            animation: fadeIn 0.5s ease-out;
        }}
        
        /* Utility Classes */
        .text-center {{
            text-align: center;
        }}
        
        .text-right {{
            text-align: right;
        }}
        
        .mt-20 {{
            margin-top: 20px;
        }}
        
        .mb-20 {{
            margin-bottom: 20px;
        }}
        
        .flex {{
            display: flex;
            gap: 10px;
        }}
        
        .flex-wrap {{
            flex-wrap: wrap;
        }}
        
        .badge {{
            display: inline-block;
            background: var(--light);
            border: 1px solid var(--border);
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 0.85em;
            margin-right: 5px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>📄 Smart Document Analyzer</h1>
            <p>Professional OCR & NLP Analysis Report</p>
            <div class="timestamp">
                Generated on {datetime.now().strftime('%B %d, %Y at %I:%M:%S %p')}
            </div>
        </div>
        
        <!-- Main Content -->
        <div class="content">
            <!-- Quick Stats Dashboard -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">📊</span>
                    Quick Statistics
                </div>
                <div class="dashboard">
                    <div class="stat-card">
                        <div class="stat-value">{total_lines}</div>
                        <div class="stat-label">Lines</div>
                    </div>
                    <div class="stat-card success">
                        <div class="stat-value">{total_words}</div>
                        <div class="stat-label">Words</div>
                    </div>
                    <div class="stat-card info">
                        <div class="stat-value">{total_chars:,}</div>
                        <div class="stat-label">Characters</div>
                    </div>
                    <div class="stat-card warning">
                        <div class="stat-value">{total_entities}</div>
                        <div class="stat-label">Entities Found</div>
                    </div>
                    <div class="stat-card success">
                        <div class="stat-value">{total_patterns}</div>
                        <div class="stat-label">Patterns Detected</div>
                    </div>
                </div>
            </div>
            
            <!-- Key Information -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">ℹ️</span>
                    Document Information
                </div>
                <div class="cards-grid">
                    <div class="card">
                        <div class="card-title">📝 Text Properties</div>
                        <div class="card-content">
                            <p><strong>Average Words per Line:</strong> {text_stats.get('avg_words_per_line', 0):.2f}</p>
                            <p><strong>Average Characters per Word:</strong> {text_stats.get('avg_chars_per_word', 0):.2f}</p>
                            <p><strong>Total Sentences:</strong> {text_stats.get('total_sentences', 0)}</p>
                        </div>
                    </div>
                    <div class="card">
                        <div class="card-title">🔍 Content Detection</div>
                        <div class="card-content">
                            <p>✓ <strong>Contact Info:</strong> {'Found' if key_info.get('has_contact_info') else 'Not Found'}</p>
                            <p>✓ <strong>URLs:</strong> {'Found' if key_info.get('has_urls') else 'Not Found'}</p>
                            <p>✓ <strong>Numbers:</strong> {'Found' if key_info.get('has_numbers') else 'Not Found'}</p>
                            <p>✓ <strong>Currency:</strong> {'Found' if key_info.get('has_currency') else 'Not Found'}</p>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Extracted Text -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">📖</span>
                    Extracted Text
                </div>
                <div class="text-box">{raw_text if raw_text else 'No text extracted'}</div>
            </div>
            
            <!-- Named Entities -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">🏷️</span>
                    Named Entities Recognition (NER)
                </div>
                <div class="cards-grid">
                    {''.join([f'''
                    <div class="card">
                        <div class="card-title">{ent_type}</div>
                        <div class="card-content flex flex-wrap">
                            {''.join([f'<span class="tag entity">{ent}</span>' for ent in entities.get(ent_type, [])[:10]]) or '<p>None found</p>'}
                        </div>
                    </div>
                    ''' for ent_type in ['PERSON', 'ORG', 'GPE', 'DATE', 'MONEY', 'PERCENT', 'FACILITY', 'PRODUCT']])}
                </div>
            </div>
            
            <!-- Pattern Extraction -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">🔎</span>
                    Pattern Extraction
                </div>
                <table>
                    <tr>
                        <th>Pattern Type</th>
                        <th>Count</th>
                        <th>Matches</th>
                    </tr>
                    {''.join([f'''
                    <tr>
                        <td><strong>{pattern_name.replace('_', ' ').title()}</strong></td>
                        <td><span class="badge">{len(matches)}</span></td>
                        <td>{'<span class="tag pattern">' + '</span> <span class="tag pattern">'.join([m[:30] + ('...' if len(m) > 30 else '') for m in matches[:3]]) + '</span>' if matches else 'None found'}</td>
                    </tr>
                    ''' for pattern_name, matches in patterns.items()])}
                </table>
            </div>
            
            <!-- Detailed Statistics -->
            <div class="section">
                <div class="section-title">
                    <span class="section-icon">📈</span>
                    Detailed Analysis
                </div>
                <div class="info-box success-box">
                    <strong>✓ Document Status:</strong> Analysis completed successfully
                </div>
                <div class="cards-grid">
                    <div class="card">
                        <div class="card-title">Text Composition</div>
                        <p><strong>Lines:</strong> {total_lines}</p>
                        <div class="progress">
                            <div class="progress-bar" style="width: 100%">Lines</div>
                        </div>
                        <p><strong>Words:</strong> {total_words}</p>
                        <div class="progress">
                            <div class="progress-bar" style="width: {min(100, (total_words / max(1, total_lines) / 20) * 100)}%">{(total_words / max(1, total_lines)):.0f} avg/line</div>
                        </div>
                    </div>
                    <div class="card">
                        <div class="card-title">Data Extraction Summary</div>
                        <table style="margin-top: 0;">
                            <tr>
                                <td><strong>Total Entities:</strong></td>
                                <td><span class="badge">{total_entities}</span></td>
                            </tr>
                            <tr>
                                <td><strong>Total Patterns:</strong></td>
                                <td><span class="badge">{total_patterns}</span></td>
                            </tr>
                            <tr>
                                <td><strong>Lines of Text:</strong></td>
                                <td><span class="badge">{total_lines}</span></td>
                            </tr>
                        </table>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <div class="footer-content">
                <strong>Smart Document Analyzer v1.0</strong><br>
                Professional OCR & NLP Processing Pipeline
            </div>
            <div class="footer-links">
                <a href="#">Documentation</a>
                <a href="#">GitHub</a>
                <a href="#">Support</a>
            </div>
            <div style="margin-top: 20px; opacity: 0.7; font-size: 0.9em;">
                Powered by Tesseract OCR & SpaCy NLP | Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>
    </div>
</body>
</html>
        """
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            print(f"✓ Enhanced HTML report saved: {output_path}")
        except Exception as e:
            print(f"✗ Error saving HTML report: {e}")
            raise
