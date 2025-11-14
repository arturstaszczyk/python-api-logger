# Python API Logger

A simple Python application that exposes a single endpoint and logs all requests to a file.

## Features

- Exposes a single endpoint at `/`
- Logs all requests to `/var/log/api-logger.log` (or `api-logger.log` if permissions don't allow)
- Logs IP address, HTTP method, path, and User-Agent for each request

## Installation

### Option 1: Docker (Recommended)

1. Build and run with Docker Compose:
```bash
docker-compose up -d
```

Or build and run manually:
```bash
docker build -t api-logger .
docker run -d -p 5000:5000 -v $(pwd)/logs:/var/log --name api-logger api-logger
```

2. View logs:
```bash
# If using docker-compose
tail -f logs/api-logger.log

# If using manual docker run
docker logs -f api-logger
```

### Option 2: Local Python Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Set up log file permissions:
```bash
sudo touch /var/log/api-logger.log
sudo chmod 666 /var/log/api-logger.log
```

Or run the application with appropriate permissions to write to `/var/log`.

## Usage

### Docker

The application will start on `http://0.0.0.0:5000/`

Access the endpoint:
```bash
curl http://localhost:5000/
```

View logs:
```bash
# With docker-compose
tail -f logs/api-logger.log

# With docker run
docker logs -f api-logger
```

### Local Python

Run the application:
```bash
python app.py
```

The application will start on `http://0.0.0.0:5000/`

Access the endpoint:
```bash
curl http://localhost:5000/
```

View logs:
```bash
tail -f /var/log/api-logger.log
```

## Log Format

Each log entry includes:
- Timestamp
- IP address (with forwarded IP if behind a proxy)
- HTTP method
- Path
- User-Agent

Example log entry:
```
2024-01-15 10:30:45,123 - INFO - Request - IP: 192.168.1.100, Method: GET, Path: /, User-Agent: curl/7.68.0
```

