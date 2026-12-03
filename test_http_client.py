
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import Mock, patch

import requests

from http_client import valid_url, send_request


class TestHttpClient(unittest.TestCase):

    # Test 1: Giltig URL
    def test_giltig_url(self):
        self.assertTrue(
            valid_url("https://example.com/api")
        )

    # Test 2: Ogiltig URL
    def test_ogiltig_url(self):
        self.assertFalse(
            valid_url("inte-en-webbadress")
        )

    # Test 3: Ogiltigt protokoll
    def test_ogiltigt_protokoll(self):
        self.assertFalse(
            valid_url("ftp://example.com")
        )

    # Test 4: Simulera GET med HTTP 200
    @patch("http_client.requests.request")
    def test_get_request(self, mock_request):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {"id": 1}

        mock_request.return_value = response

        output = io.StringIO()

        with redirect_stdout(output):
            send_request(
                "GET",
                "https://example.com/api",
                10
            )

        self.assertIn("HTTP-status: 200", output.getvalue())
        mock_request.assert_called_once_with(
            method="GET",
            url="https://example.com/api",
            json=None,
            timeout=10,
            allow_redirects=False
        )

    # Test 5: Simulera POST med HTTP 201
    @patch("http_client.requests.request")
    def test_post_request(self, mock_request):
        response = Mock()
        response.status_code = 201
        response.json.return_value = {"id": 101}

        mock_request.return_value = response

        payload = {"title": "API Lab"}
        output = io.StringIO()

        with redirect_stdout(output):
            send_request(
                "POST",
                "https://example.com/api",
                10,
                payload
            )

        self.assertIn("HTTP-status: 201", output.getvalue())
        self.assertEqual(
            mock_request.call_args.kwargs["json"],
            payload
        )

    # Test 6: Simulera timeout
    @patch("http_client.requests.request")
    def test_timeout(self, mock_request):
        mock_request.side_effect = requests.exceptions.Timeout()

        output = io.StringIO()

        with redirect_stdout(output):
            send_request(
                "GET",
                "https://example.com/api",
                10
            )

        self.assertIn(
            "svarade inte i tid",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()
