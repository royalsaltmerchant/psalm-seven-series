import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sync_youtube import normalize, render


class YoutubeTests(unittest.TestCase):
    def test_order_deduplication_and_unavailable_uploads(self):
        videos = normalize([
            {"id": "EO_215PON2Q", "title": "Newest"},
            {"id": "EO_215PON2Q", "title": "Duplicate"},
            {"id": "tn2nK_Gj4qg", "title": "[Private video]"},
            {"id": "yjINIWSyEoo", "title": "Upcoming", "live_status": "is_upcoming"},
            {"id": "DFyl6NJ6fiM", "title": "Older"},
        ])
        self.assertEqual([v["title"] for v in videos], ["Newest", "Older"])

    def test_empty_response_cannot_replace_saved_list(self):
        with self.assertRaises(ValueError):
            normalize([None, {"id": "invalid", "title": "Bad"}])

    def test_titles_are_escaped_and_single_video_needs_no_archive(self):
        result = render([{"id": "EO_215PON2Q", "title": '<script>" &'}])
        self.assertNotIn("<script>", result)
        self.assertIn("&lt;script&gt;", result)
        self.assertNotIn("video-archive", result)
