import unittest

from app import app


class ComposeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_normal_note_is_rendered_in_the_card(self):
        response = self.client.post(
            "/",
            data={
                "recipient": "Jordan",
                "sender": "Riley",
                "note": "Thanks for helping at the event.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Dear Jordan,", response.data)
        self.assertIn(b"Thanks for helping at the event.", response.data)
        self.assertIn(b"Riley", response.data)

    def test_note_is_rendered_as_text_not_template_source(self):
        response = self.client.post(
            "/",
            data={
                "recipient": "Jordan",
                "sender": "Riley",
                "note": "{{ 7 * 7 }} <script>alert(1)</script>",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"{{ 7 * 7 }}", response.data)
        self.assertNotIn(b">49<", response.data)
        self.assertIn(b"&lt;script&gt;alert(1)&lt;/script&gt;", response.data)


if __name__ == "__main__":
    unittest.main()
