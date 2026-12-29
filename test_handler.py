"""Tests for handler.py. Run with: python -m unittest -v"""
import json
import unittest

import handler


def event(method, path, body=None):
    return {
        "rawPath": path,
        "requestContext": {"http": {"method": method}},
        "body": json.dumps(body) if body is not None else None,
    }


class TestHandler(unittest.TestCase):
    def setUp(self):
        handler.TASKS.clear()

    def test_create_task(self):
        response = handler.lambda_handler(event("POST", "/tasks", {"id": "t1", "title": "Write tests"}))
        self.assertEqual(response["statusCode"], 201)
        self.assertEqual(json.loads(response["body"])["title"], "Write tests")

    def test_empty_title_rejected(self):
        response = handler.lambda_handler(event("POST", "/tasks", {"id": "t2", "title": "  "}))
        self.assertEqual(response["statusCode"], 400)

    def test_duplicate_id_rejected(self):
        handler.lambda_handler(event("POST", "/tasks", {"id": "t1", "title": "one"}))
        response = handler.lambda_handler(event("POST", "/tasks", {"id": "t1", "title": "two"}))
        self.assertEqual(response["statusCode"], 400)

    def test_list_and_complete(self):
        handler.lambda_handler(event("POST", "/tasks", {"id": "a", "title": "first"}))
        handler.lambda_handler(event("POST", "/tasks", {"id": "b", "title": "second"}))
        listed = json.loads(handler.lambda_handler(event("GET", "/tasks"))["body"])
        self.assertEqual([t["id"] for t in listed], ["a", "b"])
        done = handler.lambda_handler(event("PUT", "/tasks/a"))
        self.assertTrue(json.loads(done["body"])["done"])

    def test_missing_task_returns_404(self):
        self.assertEqual(handler.lambda_handler(event("PUT", "/tasks/zzz"))["statusCode"], 404)


if __name__ == "__main__":
    unittest.main()
