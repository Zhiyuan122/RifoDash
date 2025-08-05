import pytest
import json
import tempfile
import os
from app import app, init_db

@pytest.fixture
def client():
    """Create a test client for the Flask application"""
    # Create a temporary database for testing
    app.config['TESTING'] = True
    app.config['DATABASE'] = ':memory:'
    
    with app.test_client() as client:
        with app.app_context():
            init_db()
        yield client

def test_health_check(client):
    """Test the health check endpoint"""
    response = client.get('/api/health')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'status' in data
    assert data['status'] == 'healthy'
    assert 'timestamp' in data

def test_get_kpi_metrics(client):
    """Test the KPI metrics endpoint"""
    response = client.get('/api/kpi-metrics')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert isinstance(data, list)
    
    # Check that we have some data
    assert len(data) > 0
    
    # Check structure of first item
    if data:
        first_item = data[0]
        assert 'date' in first_item
        assert 'category' in first_item
        assert 'value' in first_item

def test_get_kpi_metrics_with_filter(client):
    """Test KPI metrics endpoint with category filter"""
    response = client.get('/api/kpi-metrics?category=daily_active_users')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert isinstance(data, list)
    
    # Check that all returned items have the correct category
    for item in data:
        assert item['category'] == 'daily_active_users'

def test_get_media_list(client):
    """Test the media list endpoint"""
    response = client.get('/api/media-list')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert isinstance(data, list)
    
    # Check structure of first item if data exists
    if data:
        first_item = data[0]
        assert 'id' in first_item
        assert 'title' in first_item
        assert 'filename' in first_item
        assert 'upload_date' in first_item
        assert 'file_size' in first_item
        assert 'category' in first_item

def test_get_kpi_charts(client):
    """Test the KPI charts endpoint"""
    response = client.get('/api/kpi-charts')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert isinstance(data, dict)
    
    # Check that we have chart data
    assert len(data) > 0
    
    # Check that chart data is valid JSON
    for chart_name, chart_data in data.items():
        chart_json = json.loads(chart_data)
        assert 'data' in chart_json
        assert 'layout' in chart_json

def test_upload_media_no_file(client):
    """Test media upload without file"""
    response = client.post('/api/upload-media')
    assert response.status_code == 400
    
    data = json.loads(response.data)
    assert 'error' in data
    assert 'No file provided' in data['error']

def test_upload_media_invalid_file_type(client):
    """Test media upload with invalid file type"""
    # Create a temporary text file
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tmp_file:
        tmp_file.write(b'This is a test file')
        tmp_file_path = tmp_file.name
    
    try:
        with open(tmp_file_path, 'rb') as f:
            response = client.post('/api/upload-media', 
                                data={'file': (f, 'test.txt'),
                                      'title': 'Test Video',
                                      'category': 'general'},
                                content_type='multipart/form-data')
        
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
        assert 'File type not allowed' in data['error']
    
    finally:
        # Clean up
        os.unlink(tmp_file_path)

def test_index_page(client):
    """Test the main index page"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'RifoDash Dashboard' in response.data

if __name__ == '__main__':
    pytest.main([__file__]) 