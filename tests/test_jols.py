from contextlib import redirect_stdout
from io import StringIO
import tempfile
import unittest
from pathlib import Path

from jols.jols import (
    TEMPLATES,
    create_static_html,
    create_template,
    main,
)


class TemplateCliTests(unittest.TestCase):
    def test_version_option_reports_current_version(self):
        for option in ("-v", "--version"):
            with self.subTest(option=option):
                output = StringIO()
                with redirect_stdout(output):
                    with self.assertRaises(SystemExit) as exception:
                        main([option])

                self.assertEqual(exception.exception.code, 0)
                self.assertEqual(output.getvalue(), "jols 1.0\n")

    def test_creates_static_site_structure(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            destination = Path(temporary_directory)

            create_static_html(destination)

            self.assertTrue((destination / "index.html").is_file())
            self.assertTrue((destination / "css" / "style.css").is_file())
            self.assertTrue((destination / "js" / "script.js").is_file())
            self.assertTrue((destination / "images").is_dir())
            self.assertTrue((destination / "images" / "README.md").is_file())
            self.assertEqual(
                (destination / "favicon.ico").read_bytes(),
                (TEMPLATES["statichtml"] / "favicon.ico").read_bytes(),
            )
            self.assertIn(
                'href="css/style.css"',
                (destination / "index.html").read_text(encoding="utf-8"),
            )

    def test_does_not_overwrite_existing_files(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            destination = Path(temporary_directory)
            index_file = destination / "index.html"
            index_file.write_text("keep this", encoding="utf-8")

            create_static_html(destination)

            self.assertEqual(index_file.read_text(encoding="utf-8"), "keep this")

    def test_creates_each_supported_template(self):
        for template in TEMPLATES:
            with self.subTest(template=template):
                with tempfile.TemporaryDirectory() as temporary_directory:
                    destination = Path(temporary_directory)

                    create_template(template, destination)

                    self.assertTrue(
                        any(path.is_file() for path in destination.rglob("*"))
                    )

    def test_github_option_creates_github_starter_files(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            destination = Path(temporary_directory)

            self.assertEqual(main(["--github", str(destination)]), 0)

            for name in (".env", ".gitignore", "LICENSE", "README.md"):
                with self.subTest(name=name):
                    self.assertEqual(
                        (destination / name).read_bytes(),
                        (TEMPLATES["github"] / name).read_bytes(),
                    )


if __name__ == "__main__":
    unittest.main()
