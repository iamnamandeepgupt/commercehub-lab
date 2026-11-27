# CommerceHub Lab 01

A layered FastAPI Order Management API with no frontend, database, or authentication.

## File responsibilities

- `app/__init__.py`: marks the application as a Python package.
- `app/main.py`: declares HTTP routes and wires one shared repository and service.
- `app/models.py`: validates requests and defines response schemas; no calculations.
- `app/service.py`: calculates `round(sum(quantity * unit_price), 2)` and delegates storage.
- `app/repository.py`: stores orders in a list and assigns sequential IDs starting at 1.
- `requirements.txt`: runtime and lab testing dependencies.
- `tests/test_orders.py`: four independent endpoint tests using FastAPI TestClient.
- `pytest.ini`: enables imports from the project root and discovers the lab tests.

## Setup and run

Run from the `commercehub-lab01` folder using Python 3.11 or later:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Swagger UI: http://127.0.0.1:8000/docs

There are three business endpoints. FastAPI also provides its built-in documentation
and OpenAPI endpoints. If port 8000 is occupied, use `--port 8001` and update the URL.

## Swagger verification

For each operation, expand it, click **Try it out**, and then **Execute**.
For POST, replace the request body with:

```json
{
  "customer_name": "Anu",
  "items": [
    {"name": "Notebook", "quantity": 2, "unit_price": 50},
    {"name": "Pen", "quantity": 1, "unit_price": 20}
  ]
}
```

1. `GET /health`: HTTP 200 with `{"status":"ok"}`.
2. `POST /orders`: HTTP 201, ID 1 on a fresh server, and total 120.0.
3. `GET /orders`: HTTP 200 with the saved order in a JSON array.
4. `POST /orders` with quantity 0: HTTP 422; the invalid order is not saved.

Request flow: HTTP route -> OrderService -> OrderRepository. Pydantic rejects
invalid inputs before the service runs. Responses return through the same layers.
JSON numbers 120, 120.0, and 120.00 are numerically equivalent; display formatting
may vary in Swagger.

Storage lasts only for the current server process. Restarting clears the list and
resets IDs. Run a single worker; multiple workers would each have separate storage.

## Automated tests

In a second terminal, from the project root:

```sh
source .venv/bin/activate
pytest -v
```

Expected result: **4 passed**. Each test injects a fresh repository into the service
using pytest's monkeypatch fixture. Tests do not depend on execution order or change
the running Uvicorn process's saved orders.

For lab evidence, capture VS Code Explorer, the successful Swagger POST and GET
responses, the 422 response if requested, and the pytest terminal summary.