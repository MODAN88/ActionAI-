# Python Execution Agent

A production-ready minimal execution agent that safely executes Python code in an isolated environment.

## Architecture

```
/app
  ├── /routes          - API endpoints
  ├── /services        - Business logic (execution engine)
  ├── /models          - Data models and schemas
  ├── /utils           - Logging and utilities
  └── __init__.py      - Flask app factory

/tests                 - Comprehensive test suite
main.py                - Entry point
requirements.txt       - Dependencies
```

## Key Features

### Safety & Isolation
- **Subprocess Isolation**: Uses Python's `subprocess` module instead of unsafe `eval()` or `exec()`
- **Timeout Protection**: Configurable timeout (default: 5 seconds) prevents infinite loops
- **Output Truncation**: Limits output size (default: 100KB) to prevent memory issues
- **Temporary File Execution**: Code written to temp files, automatically cleaned up

### API Design
- **POST /api/execute**: Execute Python code
  ```bash
  curl -X POST http://localhost:5000/api/execute \
    -H "Content-Type: application/json" \
    -d '{"code": "print(2+2)"}'
  ```

- **GET /api/health**: Health check with timestamp
  ```bash
  curl http://localhost:5000/api/health
  ```

### Code Quality
- **Type Hints**: Full type annotations for better IDE support
- **Structured Logging**: Rotating file and console handlers
- **Error Handling**: Comprehensive error handling for all scenarios
- **Separation of Concerns**: Clear separation between routes, services, and models
- **Data Models**: Pydantic-like dataclasses for request/response validation

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone or navigate to project
cd ActionAI

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

```bash
# Development mode
python main.py

# Production mode with environment variables
FLASK_DEBUG=False PORT=8080 python main.py
```

Server starts at `http://localhost:5000`

## API Examples

### Execute Simple Code
```bash
curl -X POST http://localhost:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "print(2+2)"}'
```

Response:
```json
{
  "success": true,
  "stdout": "4\n",
  "stderr": "",
  "execution_time": 0.0234,
  "error_type": null
}
```

### Execute Code with Error
```bash
curl -X POST http://localhost:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "print(undefined_variable)"}'
```

Response:
```json
{
  "success": false,
  "stdout": "",
  "stderr": "Traceback...\nNameError: name 'undefined_variable' is not defined",
  "execution_time": 0.0156,
  "error_type": "RuntimeError"
}
```

### Health Check
```bash
curl http://localhost:5000/api/health
```

Response:
```json
{
  "status": "healthy",
  "timestamp": "2026-01-22T10:30:45.123456",
  "version": "1.0.0"
}
```

## Running Tests

```bash
# Run all tests
python -m unittest discover -s tests -p "test_*.py" -v

# Run specific test file
python -m unittest tests.test_api -v
```

## Design Decisions

### 1. Subprocess Isolation
- **Why**: Safer than `eval()` or `exec()` which run in the current process
- **Benefit**: Any code with infinite loops, memory issues, or imports won't crash the main service

### 2. Timeout Enforcement
- **Why**: Prevent DoS attacks and resource exhaustion
- **Benefit**: Configurable and caught gracefully

### 3. Temporary File Execution
- **Why**: Safer than inline execution
- **Benefit**: Automatic cleanup, better error traceability

### 4. Output Truncation
- **Why**: Prevent memory exhaustion from large output
- **Benefit**: Service remains responsive even with massive outputs

### 5. Structured Logging
- **Why**: Better debugging and monitoring in production
- **Benefit**: Both file and console logs for different environments

## Scaling to Production

### 1. Containerization
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "main:app"]
```

### 2. Async Support
- Use `AsyncPythonExecutor` with asyncio task groups
- Process multiple execution requests concurrently

### 3. Resource Limits
- Use `resource` module to limit memory
- Implement queue-based execution for rate limiting

### 4. Caching
- Cache execution results for identical code snippets
- Implement cache invalidation strategy

### 5. Monitoring & Observability
- Add Prometheus metrics
- Implement distributed tracing
- Add performance monitoring

### 6. Security Hardening
- Restrict imports (whitelist/blacklist)
- Run in restricted Python sandbox
- Implement authentication/authorization
- Rate limiting per client
- Input sanitization

### 7. Distributed Execution
- Use Celery for task queue
- Deploy multiple worker containers
- Implement load balancing

## Error Handling

| Error Type | Handled | Response |
|-----------|---------|----------|
| Syntax Errors | ✅ | Captured in stderr |
| Runtime Errors | ✅ | Captured in stderr |
| Timeout | ✅ | TimeoutError response |
| Memory Issues | ✅ | Caught by subprocess |
| Invalid JSON | ✅ | 400 Bad Request |
| Missing Fields | ✅ | 400 Bad Request |
| Non-JSON Content | ✅ | 400 Bad Request |

## Performance Characteristics

- Startup time: ~100ms
- Health check: ~1ms
- Simple execution: ~20-50ms
- Complex execution: Depends on code complexity
- Maximum timeout: Configurable (default 5s)
- Maximum output: Configurable (default 100KB)

## Dependencies

- Flask: Web framework
- (No additional dependencies for core functionality)

See [requirements.txt](requirements.txt) for full list.

## License

MIT
