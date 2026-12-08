#!/usr/bin/env python3
"""Tests for the fuse bead pattern generator."""
import os
import sys
import tempfile
import unittest

class TestPatternGenerator(unittest.TestCase):
    def test_import(self):
        """Test that the module can be imported."""
        sys.path.insert(0, os.path.dirname(__file__))
        import pattern_generator
        self.assertTrue(hasattr(pattern_generator, 'generate_pattern'))

    def test_colors_dict(self):
        """Test that colors dictionary is properly structured."""
        sys.path.insert(0, os.path.dirname(__file__))
        from pattern_generator import COLORS
        self.assertIn('hama', COLORS)
        self.assertIn('perler', COLORS)
        for brand, palette in COLORS.items():
            self.assertGreater(len(palette), 0)
            for color_name, rgb in palette.items():
                self.assertEqual(len(rgb), 3, f"RGB tuple for {color_name} in {brand} must have 3 values")

    def test_generate_pattern(self):
        """Test pattern generation with a real image."""
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow not installed")

        # Create a simple test image
        img = Image.new("RGB", (10, 10), (255, 0, 0))
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            img.save(f.name)
            # Should not raise
            from pattern_generator import generate_pattern
            generate_pattern(f.name, color_brand="hama")

if __name__ == "__main__":
    unittest.main()
