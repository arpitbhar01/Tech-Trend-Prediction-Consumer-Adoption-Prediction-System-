# Tech Trends & Consumer Adoption Prediction System

An AI-powered platform that monitors, analyzes, and predicts technology trends and consumer adoption patterns.

## Features

- Real-time data ingestion from multiple sources (News API, Reddit, etc.)
- Advanced NLP for topic modeling and sentiment analysis
- Machine learning models for trend prediction
- Interactive dashboard with real-time visualizations
- WebSocket-based real-time updates
- Scheduled data collection and processing

## Prerequisites

- Python 3.8+
- PostgreSQL 13+
- Redis (for caching and message brokering)
- Git

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/tech-trends.git
cd tech-trends
```

### 2. Set Up Environment

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -e .[dev]  # Install with development dependencies
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

### 3. Database Setup

1. Make sure PostgreSQL is running
2. Create the database:
   ```bash
   createdb tech_trends
   ```
3. Run migrations:
   ```bash
   alembic upgrade head
   ```

### 4. Run the Application

#### Start the API Server
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

#### Start the Worker
```bash
python -m src.services.scheduler
```

#### Start the Dashboard
```bash
cd dashboard
streamlit run app.py
```

## Project Structure

```
.
├── src/                        # Source code
│   ├── data_ingestion/        # Data collection from various sources
│   ├── data_processing/       # Data cleaning and transformation
│   ├── ml/                    # Machine learning models
│   ├── models/                # Database models
│   ├── nlp/                   # NLP processing
│   ├── services/              # Background services
│   ├── visualization/         # Visualization components
│   ├── config.py              # Application configuration
│   └── main.py                # FastAPI application
├── tests/                     # Test suite
├── dashboard/                 # Streamlit dashboard
├── alembic/                   # Database migrations
├── .env.example               # Example environment variables
├── pyproject.toml             # Project configuration
└── README.md                  # This file
```

## API Documentation

Once the API server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Deployment

### Using Docker Compose

1. Make sure Docker and Docker Compose are installed
2. Build and start the services:
   ```bash
   docker-compose up --build
   ```

### Production Deployment

1. Set up a production-ready WSGI server (e.g., Gunicorn with Uvicorn workers):
   ```bash
   pip install gunicorn
   gunicorn -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:8000 src.main:app
   ```

2. Set up a reverse proxy (Nginx) and process manager (PM2/Supervisor).

## Testing

Run the test suite:
```bash
pytest
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
