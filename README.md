# Tickets System

## How to Run
- Create a virtual environment and install the requirements
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
- Run the Endpoint
```bash
python3 main.py
```
- Run Tests
```bash
python3 -m unittest discover -s test -p "*_test.py"
```
Route based URL: http://0.0.0.0:8080/
## Scalable System Design
![System Design](https://github.com/AbdelrahmanRadwan/tickets-api/blob/master/system_design/design.png  "System Design")

📖 API
================
## Create a new ticket
```http request
curl -X POST http://0.0.0.0:8080/ticket -H 'cache-control: no-cache' -H 'content-type: application/json'
```
*Response* (`201 Created`)
```json
{
    "id": "4fcd3656-3c79-11ea-8e4c-8c1645e0f94e",
    "timestamp": 1579630231.5780213,
    "valid": true
}
```

## Retrieve a ticket or all tickets
Returns `404 Not Found` with `[]` if a specified `id` does not exist.
```http request
curl -X GET "http://0.0.0.0:8080/ticket?id=fbee5350-3c7b-11ea-8e4c-8c1645e0f94e"
```
*Response* (`200 OK`)
```json
[
    {
        "id": "fbee5350-3c7b-11ea-8e4c-8c1645e0f94e",
        "timestamp": 1579631379.3566003,
        "valid": true
    }
]
```
```http request
curl -X GET http://0.0.0.0:8080/ticket
```
*Response* (`200 OK`)
```json
[
    {
        "id": "ab3fa18e-3c7b-11ea-8e4c-8c1645e0f94e",
        "valid": true,
        "timestamp": 1579631243.9940078
    },
    {
        "id": "ab3fa18f-3c7b-11ea-8e4c-8c1645e0f94e",
        "valid": true,
        "timestamp": 1579631243.9940224
    }
]
```
# Invalidate a ticket
Returns `404 Not Found` with `{}` if the `id` is missing or does not exist.
```http request
curl -X PUT "http://0.0.0.0:8080/ticket/invalidate?id=d9d961be-3c7c-11ea-8e4c-8c1645e0f94e"
```
*Response* (`200 OK`)
```json
{
    "id": "d9d961be-3c7c-11ea-8e4c-8c1645e0f94e",
    "timestamp": 1579631751.6735783,
    "valid": false
}
```
# Validate a ticket
Returns `404 Not Found` with `{}` if the `id` is missing or does not exist.
```http request
curl -X PUT "http://0.0.0.0:8080/ticket/validate?id=d9d961be-3c7c-11ea-8e4c-8c1645e0f94e"
```
*Response* (`200 OK`)
```json
{
    "id": "d9d961be-3c7c-11ea-8e4c-8c1645e0f94e",
    "timestamp": 1579631751.6735783,
    "valid": true
}
```
