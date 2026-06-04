import tempfile
import unittest
from pathlib import Path

from src.huffman import compress_file, decompress_file


class HuffmanTests(unittest.TestCase):
    def test_huffman_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            tmp_path = Path(folder)
            source = tmp_path / "input.txt"
            compressed = tmp_path / "input.huff"
            restored = tmp_path / "restored.txt"
            source.write_text("dsa compression compression huffman huffman huffman\n", encoding="utf-8")

            compress_file(source, compressed)
            decompress_file(compressed, restored)

            self.assertEqual(restored.read_bytes(), source.read_bytes())


if __name__ == "__main__":
    unittest.main()
