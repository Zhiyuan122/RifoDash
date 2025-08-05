from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import sqlite3
import os
import json
from datetime import datetime, timedelta
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from werkzeug.utils import secure_filename
import uuid

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def init_db():
    """Initialize the database with tables"""
    conn = sqlite3.connect('rifodash.db')
    cursor = conn.cursor()
    
    # Create KPI metrics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kpi_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            value REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create media metadata table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS media_metadata (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            filename TEXT NOT NULL,
            original_filename TEXT NOT NULL,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            file_size INTEGER,
            duration TEXT,
            category TEXT DEFAULT 'general'
        )
    ''')
    
    # Insert sample data if tables are empty
    cursor.execute('SELECT COUNT(*) FROM kpi_metrics')
    if cursor.fetchone()[0] == 0:
        # Insert sample KPI data
        sample_kpis = [
            ('2024-01-01', 'daily_active_users', 1250),
            ('2024-01-02', 'daily_active_users', 1320),
            ('2024-01-03', 'daily_active_users', 1180),
            ('2024-01-04', 'daily_active_users', 1450),
            ('2024-01-05', 'daily_active_users', 1380),
            ('2024-01-01', 'video_views', 850),
            ('2024-01-02', 'video_views', 920),
            ('2024-01-03', 'video_views', 780),
            ('2024-01-04', 'video_views', 1100),
            ('2024-01-05', 'video_views', 950),
            ('2024-01-01', 'sales_metrics', 12500),
            ('2024-01-02', 'sales_metrics', 13800),
            ('2024-01-03', 'sales_metrics', 11200),
            ('2024-01-04', 'sales_metrics', 15200),
            ('2024-01-05', 'sales_metrics', 14100),
        ]
        cursor.executemany('INSERT INTO kpi_metrics (date, category, value) VALUES (?, ?, ?)', sample_kpis)
    
    cursor.execute('SELECT COUNT(*) FROM media_metadata')
    if cursor.fetchone()[0] == 0:
        # Insert sample media data
        sample_media = [
            ('Product Training Video', 'sample_video_1.mp4', 'sample_video_1.mp4', 1024000, '00:05:30', 'training'),
            ('Marketing Campaign Overview', 'sample_video_2.mp4', 'sample_video_2.mp4', 2048000, '00:08:15', 'marketing'),
            ('Sales Process Demo', 'sample_video_3.mp4', 'sample_video_3.mp4', 1536000, '00:06:45', 'sales'),
        ]
        cursor.executemany('INSERT INTO media_metadata (title, filename, original_filename, file_size, duration, category) VALUES (?, ?, ?, ?, ?, ?)', sample_media)
    
    conn.commit()
    conn.close()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Serve the main dashboard page"""
    return render_template('index.html')

@app.route('/api/kpi-metrics')
def get_kpi_metrics():
    """Get KPI metrics with optional filtering"""
    category = request.args.get('category')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    conn = sqlite3.connect('rifodash.db')
    cursor = conn.cursor()
    
    query = 'SELECT date, category, value FROM kpi_metrics WHERE 1=1'
    params = []
    
    if category:
        query += ' AND category = ?'
        params.append(category)
    
    if start_date:
        query += ' AND date >= ?'
        params.append(start_date)
    
    if end_date:
        query += ' AND date <= ?'
        params.append(end_date)
    
    query += ' ORDER BY date'
    
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    
    metrics = [{'date': row[0], 'category': row[1], 'value': row[2]} for row in results]
    return jsonify(metrics)

@app.route('/api/kpi-charts')
def get_kpi_charts():
    """Generate chart data for KPI dashboard"""
    conn = sqlite3.connect('rifodash.db')
    
    # Get daily active users data
    df_dau = pd.read_sql_query(
        "SELECT date, value FROM kpi_metrics WHERE category = 'daily_active_users' ORDER BY date",
        conn
    )
    
    # Get video views data
    df_views = pd.read_sql_query(
        "SELECT date, value FROM kpi_metrics WHERE category = 'video_views' ORDER BY date",
        conn
    )
    
    # Get sales metrics data
    df_sales = pd.read_sql_query(
        "SELECT date, value FROM kpi_metrics WHERE category = 'sales_metrics' ORDER BY date",
        conn
    )
    
    conn.close()
    
    # Create charts
    charts = {}
    
    if not df_dau.empty:
        fig_dau = px.line(df_dau, x='date', y='value', title='Daily Active Users')
        charts['daily_active_users'] = fig_dau.to_json()
    
    if not df_views.empty:
        fig_views = px.bar(df_views, x='date', y='value', title='Video Views')
        charts['video_views'] = fig_views.to_json()
    
    if not df_sales.empty:
        fig_sales = px.line(df_sales, x='date', y='value', title='Sales Metrics ($)')
        charts['sales_metrics'] = fig_sales.to_json()
    
    return jsonify(charts)

@app.route('/api/media-list')
def get_media_list():
    """Get list of uploaded media files"""
    conn = sqlite3.connect('rifodash.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, title, original_filename, upload_date, file_size, duration, category
        FROM media_metadata
        ORDER BY upload_date DESC
    ''')
    
    results = cursor.fetchall()
    conn.close()
    
    media_list = []
    for row in results:
        media_list.append({
            'id': row[0],
            'title': row[1],
            'filename': row[2],
            'upload_date': row[3],
            'file_size': row[4],
            'duration': row[5],
            'category': row[6]
        })
    
    return jsonify(media_list)

@app.route('/api/upload-media', methods=['POST'])
def upload_media():
    """Upload media file and save metadata"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    title = request.form.get('title', 'Untitled')
    category = request.form.get('category', 'general')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    # Generate unique filename
    file_extension = file.filename.rsplit('.', 1)[1].lower()
    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    
    # Save file
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
    file.save(file_path)
    
    # Get file size
    file_size = os.path.getsize(file_path)
    
    # Save metadata to database
    conn = sqlite3.connect('rifodash.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO media_metadata (title, filename, original_filename, file_size, category)
        VALUES (?, ?, ?, ?, ?)
    ''', (title, unique_filename, file.filename, file_size, category))
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'message': 'File uploaded successfully',
        'filename': unique_filename,
        'title': title,
        'file_size': file_size
    })

@app.route('/api/media/<filename>')
def serve_media(filename):
    """Serve uploaded media files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000) 