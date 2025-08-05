import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional

class DatabaseManager:
    """Database manager for RifoDash application"""
    
    def __init__(self, db_path: str = 'rifodash.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_path)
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
        
        conn.commit()
        conn.close()
    
    def insert_kpi_metric(self, date: str, category: str, value: float) -> bool:
        """Insert a new KPI metric"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO kpi_metrics (date, category, value)
                VALUES (?, ?, ?)
            ''', (date, category, value))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error inserting KPI metric: {e}")
            return False
    
    def get_kpi_metrics(self, category: Optional[str] = None, 
                        start_date: Optional[str] = None, 
                        end_date: Optional[str] = None) -> List[Dict]:
        """Get KPI metrics with optional filtering"""
        try:
            conn = sqlite3.connect(self.db_path)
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
            
            return [{'date': row[0], 'category': row[1], 'value': row[2]} 
                   for row in results]
        except Exception as e:
            print(f"Error getting KPI metrics: {e}")
            return []
    
    def insert_media_metadata(self, title: str, filename: str, 
                             original_filename: str, file_size: int, 
                             category: str = 'general', duration: Optional[str] = None) -> bool:
        """Insert media metadata"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO media_metadata (title, filename, original_filename, file_size, category, duration)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (title, filename, original_filename, file_size, category, duration))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error inserting media metadata: {e}")
            return False
    
    def get_media_list(self) -> List[Dict]:
        """Get list of all media files"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, title, original_filename, upload_date, file_size, duration, category
                FROM media_metadata
                ORDER BY upload_date DESC
            ''')
            
            results = cursor.fetchall()
            conn.close()
            
            return [{
                'id': row[0],
                'title': row[1],
                'filename': row[2],
                'upload_date': row[3],
                'file_size': row[4],
                'duration': row[5],
                'category': row[6]
            } for row in results]
        except Exception as e:
            print(f"Error getting media list: {e}")
            return []
    
    def get_media_by_id(self, media_id: int) -> Optional[Dict]:
        """Get media metadata by ID"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, title, filename, original_filename, upload_date, file_size, duration, category
                FROM media_metadata
                WHERE id = ?
            ''', (media_id,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    'id': result[0],
                    'title': result[1],
                    'filename': result[2],
                    'original_filename': result[3],
                    'upload_date': result[4],
                    'file_size': result[5],
                    'duration': result[6],
                    'category': result[7]
                }
            return None
        except Exception as e:
            print(f"Error getting media by ID: {e}")
            return None
    
    def delete_media(self, media_id: int) -> bool:
        """Delete media metadata and file"""
        try:
            # Get media info first
            media = self.get_media_by_id(media_id)
            if not media:
                return False
            
            # Delete from database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM media_metadata WHERE id = ?', (media_id,))
            conn.commit()
            conn.close()
            
            # Delete file if it exists
            file_path = os.path.join('uploads', media['filename'])
            if os.path.exists(file_path):
                os.remove(file_path)
            
            return True
        except Exception as e:
            print(f"Error deleting media: {e}")
            return False
    
    def get_kpi_summary(self) -> Dict:
        """Get summary statistics for KPI metrics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get latest values for each category
            cursor.execute('''
                SELECT category, value, date
                FROM kpi_metrics
                WHERE (category, date) IN (
                    SELECT category, MAX(date)
                    FROM kpi_metrics
                    GROUP BY category
                )
            ''')
            
            results = cursor.fetchall()
            conn.close()
            
            summary = {}
            for row in results:
                summary[row[0]] = {
                    'value': row[1],
                    'date': row[2]
                }
            
            return summary
        except Exception as e:
            print(f"Error getting KPI summary: {e}")
            return {}

# Global database manager instance
db_manager = DatabaseManager() 