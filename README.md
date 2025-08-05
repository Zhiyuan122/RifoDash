# RifoDash - KPI Dashboard & Media Management Platform

A full-stack web application for tracking KPIs and managing media content, built with Flask, SQLite, and modern web technologies.

## 🚀 Features

- **KPI Dashboard**: Real-time tracking of key performance indicators
- **Interactive Charts**: Beautiful visualizations using Plotly.js
- **Media Management**: Upload, organize, and manage video content
- **RESTful API**: Complete backend API for data operations
- **Responsive UI**: Modern Bootstrap-based interface
- **File Upload**: Drag-and-drop video upload functionality
- **Data Analytics**: Pandas-powered data processing and reporting

## 📊 KPI Metrics Tracked

- **Daily Active Users**: User engagement tracking
- **Video Views**: Content consumption analytics
- **Sales Metrics**: Revenue and performance indicators

## 🛠️ Technology Stack

### Backend
- **Python 3.9+**: Core programming language
- **Flask**: Web framework for API development
- **SQLite**: Lightweight database for data storage
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive chart generation

### Frontend
- **HTML5/CSS3**: Modern web standards
- **Bootstrap 5**: Responsive UI framework
- **JavaScript (ES6+)**: Dynamic functionality
- **Chart.js**: Additional charting capabilities
- **Font Awesome**: Icon library

### DevOps
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration
- **Pytest**: Unit testing framework

## 🏗️ Project Structure

```
RifoDash/
├── app.py                 # Main Flask application
├── models.py              # Database models and operations
├── config.py              # Configuration settings
├── run.py                 # Application runner
├── requirements.txt       # Python dependencies
├── test_app.py           # Unit tests
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── templates/
│   └── index.html        # Main dashboard page
├── uploads/              # Media file storage
└── README.md            # Project documentation
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd RifoDash
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python run.py
   ```

5. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`
   - The dashboard will be available with sample data

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Or build and run manually**
   ```bash
   docker build -t rifodash .
   docker run -p 5000:5000 rifodash
   ```

## 📋 API Endpoints

### KPI Endpoints
- `GET /api/kpi-metrics` - Retrieve KPI data with optional filtering
- `GET /api/kpi-charts` - Get chart data for dashboard visualization

### Media Endpoints
- `GET /api/media-list` - List all uploaded media files
- `POST /api/upload-media` - Upload new media file
- `GET /api/media/<filename>` - Serve media file

### Utility Endpoints
- `GET /api/health` - Health check endpoint
- `GET /` - Main dashboard page

## 🧪 Testing

Run the test suite:
```bash
python -m pytest test_app.py -v
```

## 📈 Sample Data

The application comes with sample KPI data:
- Daily Active Users: 1,180 - 1,450 users
- Video Views: 780 - 1,100 views
- Sales Metrics: $11,200 - $15,200

Sample media files are also included for demonstration.

## 🔧 Configuration

### Environment Variables
- `FLASK_ENV`: Application environment (development/production)
- `FLASK_DEBUG`: Enable debug mode (True/False)
- `PORT`: Server port (default: 5000)
- `HOST`: Server host (default: 0.0.0.0)

### Database Configuration
- SQLite database file: `rifodash.db`
- Automatic initialization on first run
- Sample data included

## 📁 File Upload

### Supported Formats
- MP4, AVI, MOV, MKV, WEBM
- Maximum file size: 16MB
- Automatic file validation

### Upload Features
- Drag-and-drop interface
- Progress indication
- File type validation
- Metadata storage

## 🎨 UI Features

### Dashboard Components
- **KPI Summary Cards**: Key metrics at a glance
- **Interactive Charts**: Real-time data visualization
- **Media Library**: Organized file management
- **Upload Interface**: User-friendly file upload

### Responsive Design
- Mobile-friendly interface
- Bootstrap 5 components
- Modern gradient styling
- Smooth animations

## 🔒 Security Features

- File type validation
- Secure file naming
- CORS configuration
- Input sanitization
- Error handling

## 🚀 Deployment Options

### Local Development
```bash
python run.py
```

### Docker Production
```bash
docker-compose -f docker-compose.yml up -d
```

### Cloud Deployment
- **Heroku**: Use Procfile and requirements.txt
- **AWS**: Deploy with Elastic Beanstalk
- **Google Cloud**: Use App Engine
- **Azure**: Deploy with App Service

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation
- Review the test cases for usage examples

## 🔄 Version History

- **v1.0.0**: Initial release with KPI dashboard and media management
- Core features implemented
- Docker support added
- Comprehensive testing suite

---

**Built with ❤️ using Flask, Bootstrap, and modern web technologies**
