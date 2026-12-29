"""Serverless handler from AWS Educate Getting Started with Serverless.

A Lambda-style handler for a small "task" API. The business logic is a pure
function so it can be tested without AWS; `lambda_handler` is the thin wrapper
that maps API Gateway events onto it and returns a proxy response.
"""
import json

TASKS = {}


def create_task(task_id: str, title: str) -> dict:
    """Create a task, rejecting empty titles and duplicate ids."""
    if not title or not title.strip():
        raise ValueError("title is required")
    if task_id in TASKS:
        raise ValueError(f"task {task_id} already exists")
    TASKS[task_id] = {"id": task_id, "title": title.strip(), "done": False}
    return TASKS[task_id]


def complete_task(task_id: str) -> dict:
    if task_id not in TASKS:
        raise KeyError(task_id)
    TASKS[task_id]["done"] = True
    return TASKS[task_id]


def list_tasks() -> list:
    return sorted(TASKS.values(), key=lambda t: t["id"])


def _response(status: int, body) -> dict:
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }


def lambda_handler(event, context=None) -> dict:
    """Route an API Gateway proxy event to the business logic."""
    route = event.get("rawPath", "/tasks")
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")
    body = json.loads(event.get("body") or "{}")

    try:
        if route == "/tasks" and method == "POST":
            task = create_task(body.get("id", ""), body.get("title", ""))
            return _response(201, task)
        if route == "/tasks" and method == "GET":
            return _response(200, list_tasks())
        if route.startswith("/tasks/") and method == "PUT":
            task_id = route.rsplit("/", 1)[-1]
            return _response(200, complete_task(task_id))
    except ValueError as exc:
        return _response(400, {"error": str(exc)})
    except KeyError:
        return _response(404, {"error": "task not found"})

    return _response(404, {"error": "route not found"})
