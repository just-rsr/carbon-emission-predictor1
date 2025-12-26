# Deployment Guide

## Local Development

### Quick Start
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate environment: `.\venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Run application: `flask run`

### Environment Variables
Set these before running:
```bash
# Windows PowerShell
$env:PYTHONDONTWRITEBYTECODE=1
$env:FLASK_APP="app"
$env:FLASK_ENV="development"

# Linux/Mac
export PYTHONDONTWRITEBYTECODE=1
export FLASK_APP=app
export FLASK_ENV=development
```

## Production Deployment

### Using Gunicorn (Recommended)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Using Docker
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0"]
```

### Environment Setup
- Ensure Python 3.7+ is installed
- All dependencies are listed in requirements.txt
- Model file (model.pkl) must be present
- Static files and templates directories are required

## Troubleshooting

### Common Issues
1. **Model not found**: Ensure model.pkl is in the root directory
2. **Import errors**: Check virtual environment activation
3. **Port conflicts**: Use different port with `flask run --port=8080`
4. **Static files not loading**: Check Flask static folder configuration