import unittest
import tempfile
from pathlib import Path

from tools.sentence_reader import clean_markdown_for_speech, collect_screenshot_paths, default_screenshot_paths, split_sentences


class SentenceReaderTests(unittest.TestCase):
    def test_clean_markdown_for_speech_drops_extraction_and_math_delimiters(self):
        cleaned = clean_markdown_for_speech(
            "Here is the extracted text:\n"
            "\n"
            "---\n"
            "# CHAPTER 3\n"
            "[\n"
            "x - 3 = 6\n"
            "]\n"
            "===================================================\n"
            "Real sentence.\n"
        )

        self.assertEqual(cleaned.splitlines(), ["CHAPTER 3", "x - 3 = 6", "Real sentence."])

    def test_split_sentences_keeps_cleaned_equations_as_standalone_fragments(self):
        cleaned = clean_markdown_for_speech("# Heading\n[\nx - 3 = 6\n]\nThen solve it.")

        fragments = split_sentences(cleaned)

        self.assertEqual(fragments, ["Heading", "x - 3 = 6", "Then solve it."])

    def test_collect_screenshot_paths_copies_up_to_six_images_into_reader_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            screenshots_dir = root / "source"
            output_dir = root / "reader"
            screenshots_dir.mkdir()
            output_dir.mkdir()
            for index in range(1, 8):
                (screenshots_dir / f"original_{index}.png").write_bytes(b"image")

            paths = collect_screenshot_paths(screenshots_dir, output_dir)

        self.assertEqual(paths, [f"screenshots/page_{index:03d}.png" for index in range(1, 7)])

    def test_default_screenshot_paths_points_to_six_index_html_slots(self):
        self.assertEqual(
            default_screenshot_paths(),
            [f"screenshots/page_{index:03d}.png" for index in range(1, 7)],
        )


if __name__ == "__main__":
    unittest.main()
