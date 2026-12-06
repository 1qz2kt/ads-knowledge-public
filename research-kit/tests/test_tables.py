import os, sys, unittest
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "tools"))
import kitlib as K


class TableTest(unittest.TestCase):
    def test_rows_keep_cells_and_short_values(self):
        html = ("<html><body><main><p>Intro text here.</p><table><tr><th>Placement</th><th>Supported</th></tr>"
                "<tr><td><p>Reels</p></td><td>No</td></tr><tr><td>Feed<br>(mobile)</td><td><ul><li>Yes</li>"
                "<li>beta</li></ul></td></tr></table><p>After the table.</p></main></body></html>")
        text = K.html_to_doc(html)["text"]
        self.assertIn("| Placement | Supported |\n| Reels | No |\n| Feed (mobile) | Yes beta |", text)
        self.assertIn("After the table.", text)


if __name__ == "__main__":
    unittest.main()
