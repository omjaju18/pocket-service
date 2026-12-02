import json
import unittest
from http.client import HTTPConnection
from threading import Thread

from app import Handler
from http.server import ThreadingHTTPServer


class ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def get_json(self, path):
        connection = HTTPConnection("127.0.0.1", self.port)
        connection.request("GET", path)
        response = connection.getresponse()
        payload = json.loads(response.read())
        connection.close()
        return response.status, payload

    def test_health(self):
        self.assertEqual(self.get_json("/healthz"), (200, {"status": "ok"}))

    def test_greeting_and_invalid_name(self):
        self.assertEqual(self.get_json("/api/greet?name=Ada"), (200, {"message": "Hello, Ada!"}))
        self.assertEqual(self.get_json("/api/greet?name=%20"), (400, {"error": "name must be 1 to 80 characters"}))


if __name__ == "__main__":
    unittest.main()
