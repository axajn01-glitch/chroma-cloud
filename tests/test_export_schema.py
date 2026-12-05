"""Unit tests for the standalone PLY validator; synthetic fixtures only."""
import struct
import tempfile
import unittest
from pathlib import Path

from check_export import validate

HEADER = (
    'ply\nformat {format} 1.0\nelement vertex {count}\n'
    'property float x\nproperty float y\nproperty float z\n'
    'property uchar red\nproperty uchar green\nproperty uchar blue\n'
    'end_header\n'
)

class TestExportSchema(unittest.TestCase):
    def test_ascii(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / 'test.ply'
            file.write_text(HEADER.format(format='ascii', count=2) +
                            '0 1 2 255 0 0\n3.5 4 5 0 255 50\n')
            self.assertIn('2 points', validate(file))

    def test_binary(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / 'test.ply'
            file.write_bytes(HEADER.format(format='binary_little_endian', count=1).encode() +
                             struct.pack('<3f3B', 1.5, -1, 0.25, 3, 7, 255))
            self.assertIn('1 points', validate(file))

    def test_xyzrgb(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / 'test.xyz'
            file.write_text('x y z red green blue\n0.5 0 0 100 200 255\n')
            self.assertIn('1 points', validate(file))

    def test_truncated_binary(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / 'test.ply'
            file.write_bytes(HEADER.format(format='binary_little_endian', count=2).encode() +
                             struct.pack('<3f3B', 1.5, 0, 0, 0, 0, 0))
            with self.assertRaises(ValueError):
                validate(file)

if __name__ == '__main__':
    unittest.main()
