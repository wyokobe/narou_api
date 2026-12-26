"""Request and CLI contracts without live network access."""
import runpy
import unittest
from unittest.mock import patch

import narou_api


class OfflineRequests(unittest.TestCase):
    @patch("narou_api.requests.get")
    def test_routes(self, get):
        for call, endpoint in [
            (narou_api.get, "novelapi/api"),
            (narou_api.get_user, "userapi/api"),
            (narou_api.get_rank, "rank/rankget"),
            (narou_api.get_rankin, "rank/rankin"),
            (narou_api.getx, "novel18api/api"),
        ]:
            with self.subTest(endpoint=endpoint):
                get.reset_mock()
                self.assertIs(call(), get.return_value)
                get.assert_called_once_with(f"https://api.syosetu.com/{endpoint}/", timeout=30.0)

    @patch("narou_api.requests.get")
    def test_timeout_is_not_retried(self, get):
        get.side_effect = narou_api.requests.Timeout()
        with self.assertRaises(narou_api.requests.Timeout):
            narou_api.get(timeout="1.5", out="json", lim=1)
        get.assert_called_once_with("https://api.syosetu.com/novelapi/api/?out=json&lim=1", timeout=1.5)

    @patch("narou_api.requests.get")
    def test_invalid_timeout_does_not_send(self, get):
        with self.assertRaises(ValueError):
            narou_api.get(timeout="invalid")
        get.assert_not_called()

    @patch("sys.argv", ["narou_api", "get_rank", "out=json"])
    @patch("narou_api.requests.get")
    def test_cli(self, get):
        get.return_value.text = "[]"
        with patch("builtins.print") as output:
            runpy.run_module("narou_api", run_name="__main__")
        get.assert_called_once_with("https://api.syosetu.com/rank/rankget/?out=json", timeout=30.0)
        output.assert_called_once_with("[]")
