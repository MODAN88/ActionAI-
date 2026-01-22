# דוגמות הרצה - Execution Examples

## Python Execution Agent - API Usage Examples

---

## Example 1: Simple Calculation

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "print(5 * 3 + 2)"}'
```

**Response:**
```json
{
  "success": true,
  "stdout": "17\n",
  "stderr": "",
  "execution_time": 0.0234,
  "error_type": null
}
```

---

## Example 2: List Operations

**Code:**
```python
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print(f"Original: {numbers}")
print(f"Squared: {squared}")
```

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "numbers = [1, 2, 3, 4, 5]\nsquared = [x**2 for x in numbers]\nprint(f\"Original: {numbers}\")\nprint(f\"Squared: {squared}\")"
  }'
```

**Response:**
```json
{
  "success": true,
  "stdout": "Original: [1, 2, 3, 4, 5]\nSquared: [1, 4, 9, 16, 25]\n",
  "stderr": "",
  "execution_time": 0.0342,
  "error_type": null
}
```

---

## Example 3: String Processing

**Code:**
```python
text = "Python Execution Agent"
print(f"Text: {text}")
print(f"Length: {len(text)}")
print(f"Upper: {text.upper()}")
print(f"Reversed: {text[::-1]}")
```

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{
    "code": "text = \"Python Execution Agent\"\nprint(f\"Text: {text}\")\nprint(f\"Length: {len(text)}\")\nprint(f\"Upper: {text.upper()}\")\nprint(f\"Reversed: {text[::-1]}\")"
  }'
```

**Response:**
```json
{
  "success": true,
  "stdout": "Text: Python Execution Agent\nLength: 23\nUpper: PYTHON EXECUTION AGENT\nReversed: tnegA noitucexE nohtyP\n",
  "stderr": "",
  "execution_time": 0.0156,
  "error_type": null
}
```

---

## Example 4: JSON Processing

**Code:**
```python
import json
data = {
    "name": "Python Agent",
    "version": "1.0",
    "features": ["execute", "timeout", "logging"]
}
print(json.dumps(data, indent=2))
```

**Response:**
```json
{
  "success": true,
  "stdout": "{\n  \"name\": \"Python Agent\",\n  \"version\": \"1.0\",\n  \"features\": [\n    \"execute\",\n    \"timeout\",\n    \"logging\"\n  ]\n}\n",
  "stderr": "",
  "execution_time": 0.0523,
  "error_type": null
}
```

---

## Example 5: Error Handling - Division by Zero

**Code:**
```python
x = 10
y = 0
result = x / y  # This will raise ZeroDivisionError
```

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "x = 10\ny = 0\nresult = x / y"}'
```

**Response:**
```json
{
  "success": false,
  "stdout": "",
  "stderr": "Traceback (most recent call last):\n  File \"/tmp/tmpXXX.py\", line 3, in <module>\n    result = x / y\nZeroDivisionError: division by zero\n",
  "execution_time": 0.0234,
  "error_type": "RuntimeError"
}
```

---

## Example 6: Error Handling - Undefined Variable

**Code:**
```python
print(undefined_variable)  # This will raise NameError
```

**Response:**
```json
{
  "success": false,
  "stdout": "",
  "stderr": "Traceback (most recent call last):\n  File \"/tmp/tmpXXX.py\", line 1, in <module>\n    print(undefined_variable)\nNameError: name 'undefined_variable' is not defined\n",
  "execution_time": 0.0145,
  "error_type": "RuntimeError"
}
```

---

## Example 7: Timeout Handling

**Code:**
```python
import time
time.sleep(10)  # This will timeout after 5 seconds
```

**Response:**
```json
{
  "success": false,
  "stdout": "",
  "stderr": "Execution timeout: Code exceeded 5.0s time limit",
  "execution_time": 5.0234,
  "error_type": "TimeoutError"
}
```

---

## Example 8: Health Check

**Request:**
```bash
curl http://127.0.0.1:5000/api/health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-01-22T14:51:07.123456",
  "version": "1.0.0"
}
```

---

## Example 9: Invalid Request - Empty Code

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": ""}'
```

**Response (400 Bad Request):**
```json
{
  "error": "Code cannot be empty",
  "success": false
}
```

---

## Example 10: Invalid Request - Missing Code Field

**Request:**
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (400 Bad Request):**
```json
{
  "error": "Code field is required",
  "success": false
}
```

---

## Python Client Example

```python
import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

# Health check
response = requests.get(f'{BASE_URL}/api/health')
print("Health Status:", response.json())

# Execute code
code = '''
import math
result = math.sqrt(16)
print(f"Square root of 16: {result}")
'''

response = requests.post(
    f'{BASE_URL}/api/execute',
    json={'code': code},
    timeout=5
)

result = response.json()
print("Success:", result['success'])
print("Output:", result['stdout'])
print("Execution Time:", result['execution_time'])
```

---

## Bash/curl Examples

### Simple Print
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "print(\"Hello, World!\")"}'
```

### Math Operations
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "import math\nprint(math.factorial(5))"}'
```

### List Comprehension
```bash
curl -X POST http://127.0.0.1:5000/api/execute \
  -H "Content-Type: application/json" \
  -d '{"code": "nums = [1,2,3,4,5]\nprint([x*2 for x in nums])"}'
```

---

## Key Features Demonstrated

✅ **Code Execution** - Python code runs safely in subprocess  
✅ **Output Capture** - Both stdout and stderr are captured  
✅ **Error Handling** - All exceptions are caught and reported  
✅ **Timeout Protection** - Long-running code is terminated  
✅ **Validation** - Invalid requests are rejected gracefully  
✅ **Health Monitoring** - Server health can be checked  
✅ **Performance Timing** - Execution time is tracked  

---

*Python Execution Agent - Safe, Fast, Reliable Code Execution*
