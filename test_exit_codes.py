
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import Mock, patch

import requests
from http_client import send_request


class TestExitCodes(unittest.TestCase):

    @patch("http_client.requests.request")
    def test_http_200_returns_zero(self, mock_request):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {"success": True}
        mock_request.return_value = response

        with redirect_stdout(io.StringIO()):
            result = send_request(
                "GET", "https://example.com/api", 10
            )

        self.assertEqual(result, 0)

    @patch("http_client.requests.request")
    def test_http_404_returns_one(self, mock_request):
        response = Mock()
        response.status_code = 404
        response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("404 Not Found")
        )
        mock_request.return_value = response

        with redirect_stdout(io.StringIO()):
            result = send_request(
                "GET", "https://example.com/api", 10
            )

        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()
