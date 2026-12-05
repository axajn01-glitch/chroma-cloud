# Tests

Tests use only the Python standard library.

1. Run python tests/make_test_assets.py to produce a synthetic 4×4 RGBA image and a colored closed cube GLB in tests/generated/.
2. Load the generated inputs in index.html, generate point clouds, and export PLY or XYZ.
3. Run python tests/check_export.py your-output.ply to validate point count, XYZ and RGB field structure.
4. Run python -m unittest discover -s tests -p 'test_*.py' -v.

Passing tests checks file schemas and synthetic inputs; it does not prove compatibility with every TouchDesigner version or large real-world model.