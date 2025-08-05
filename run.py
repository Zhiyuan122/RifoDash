#!/usr/bin/env python3
"""
RifoDash Application Runner
A full-stack web application for KPI tracking and media management.
"""

import os
import sys
from app import app, init_db

def main():
    """Main application entry point"""
    print("🚀 Starting RifoDash Application...")
    
    # Initialize database
    print("📊 Initializing database...")
    init_db()
    print("✅ Database initialized successfully")
    
    # Create uploads directory if it doesn't exist
    uploads_dir = 'uploads'
    if not os.path.exists(uploads_dir):
        os.makedirs(uploads_dir)
        print(f"📁 Created uploads directory: {uploads_dir}")
    
    # Get configuration
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    debug = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"🌐 Server will run on http://{host}:{port}")
    print(f"🔧 Debug mode: {'ON' if debug else 'OFF'}")
    print("\n📋 Available endpoints:")
    print("   GET  /                    - Main dashboard")
    print("   GET  /api/health          - Health check")
    print("   GET  /api/kpi-metrics     - Get KPI data")
    print("   GET  /api/kpi-charts      - Get chart data")
    print("   GET  /api/media-list      - Get media list")
    print("   POST /api/upload-media    - Upload media file")
    print("   GET  /api/media/<file>    - Serve media file")
    
    print("\n🎯 Features:")
    print("   • KPI Dashboard with interactive charts")
    print("   • Media upload and management")
    print("   • Real-time data visualization")
    print("   • Responsive Bootstrap UI")
    print("   • RESTful API endpoints")
    
    print("\n✨ Starting Flask application...")
    print("=" * 50)
    
    try:
        app.run(
            host=host,
            port=port,
            debug=debug,
            use_reloader=debug
        )
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main() 