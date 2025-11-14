#!/usr/bin/env python3
"""
Simple API logger application.
Exposes a single endpoint and logs all requests to /var/log/api-logger.log
"""

import logging
import os
from datetime import datetime
from flask import Flask, request

app = Flask(__name__)

# Configure logging to /var/log/api-logger.log
LOG_FILE = '/var/log/api-logger.log'
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'

# Ensure log directory exists and is writable
try:
    # Create logger
    logger = logging.getLogger('api_logger')
    logger.setLevel(logging.INFO)
    
    # Remove existing handlers
    logger.handlers = []
    
    # Create file handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter(LOG_FORMAT)
    file_handler.setFormatter(formatter)
    
    # Add handler to logger
    logger.addHandler(file_handler)
    
except PermissionError:
    # Fallback to local log file if /var/log is not writable
    LOG_FILE = 'api-logger.log'
    logger = logging.getLogger('api_logger')
    logger.setLevel(logging.INFO)
    logger.handlers = []
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter(LOG_FORMAT)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    print(f"Warning: Could not write to /var/log, using {LOG_FILE} instead")


@app.route('/', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS'])
def index():
    """Main endpoint that logs all requests"""
    # Get request information
    client_ip = request.remote_addr
    user_agent = request.headers.get('User-Agent', 'Unknown')
    method = request.method
    path = request.path
    timestamp = datetime.now().isoformat()
    
    # Get forwarded IP if behind a proxy
    forwarded_for = request.headers.get('X-Forwarded-For')
    if forwarded_for:
        client_ip = f"{client_ip} (forwarded: {forwarded_for})"
    
    # Log the request
    log_message = (
        f"Request - IP: {client_ip}, "
        f"Method: {method}, "
        f"Path: {path}, "
        f"User-Agent: {user_agent}"
    )
    
    logger.info(log_message)
    
    return {
        'status': 'ok',
        'message': 'Request logged successfully',
        'timestamp': timestamp
    }, 200


if __name__ == '__main__':
    print(f"Starting API logger. Logs will be written to: {LOG_FILE}")
    print("Access the endpoint at: http://localhost:5000/")
    app.run(host='0.0.0.0', port=5000, debug=False)

