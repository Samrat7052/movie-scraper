import runpy
import unittest
from pathlib import Path
from unittest.mock import mock_open, patch

import requests


class MovieTests(unittest.TestCase):
    def setUp(self):
        self.script = Path(__file__).with_name("top_movies.py")
        self.output = mock_open()

    def scrape(self, count):
        html = '<meta charset="utf-8">' + "".join(
            f'<h3 class="title">{i}) Café Movie {i}</h3>'
            for i in range(count, 0, -1)
        )
        with patch("requests.get") as get, patch("builtins.open", self.output):
            get.return_value.content = html.encode()
            runpy.run_path(str(self.script))

    def test_ranking_and_unicode(self):
        self.scrape(100)
        writes = self.output().write.call_args_list
        self.assertEqual(len(writes), 100)
        self.assertEqual(writes[0].args[0], "1) Café Movie 1\n")
        self.assertEqual(writes[-1].args[0], "100) Café Movie 100\n")

    def test_incomplete_page_preserves_file(self):
        with self.assertRaisesRegex(ValueError, "found 99"):
            self.scrape(99)
        self.output.assert_not_called()
