import importlib.util
import sys
import unittest
from unittest.mock import patch, MagicMock
import requests

def load_check_api():
    spec = importlib.util.spec_from_file_location(
        "api_health_checker", "src/api-health-checker.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.check_api

check_api = load_check_api()

class TestCheckApi(unittest.TestCase):
    def test_valid_url_returns_non_empty(self):
        with patch("requests.get") as mock_get:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_get.return_value = mock_response
            result = check_api("http://example.com")
            self.assertTrue(len(result) > 0)

    def test_invalid_url_returns_empty(self):
        with patch("requests.get") as mock_get:
            mock_get.side_effect = requests.exceptions.ConnectionError
            result = check_api("http://nonexistent.example.com")
            self.assertEqual(result, "")

    def test_non_200_status_returns_non_empty(self):
        with patch("requests.get") as mock_get:
            mock_response = MagicMock()
            mock_response.status_code = 404
            mock_get.return_value = mock_response
            result = check_api("http://example.com/notfound")
            self.assertTrue(len(result) > 0)

if __name__ == "__main__":
    unittest.main()
