import hashlib
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


SCRIPT = Path(__file__).with_name("fix-maven-metadata.py")


class MavenMetadataTest(unittest.TestCase):
    def test_out_of_order_versions_update_latest_and_checksums(self):
        # 1.10.0 must remain latest even when 1.2.0 was published last.
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "maven-metadata.xml"
            path.write_text(
                "<metadata><versioning><latest>1.2.0</latest>"
                "<release>1.2.0</release><versions>"
                "<version>1.9.0</version><version>1.10.0</version>"
                "<version>1.2.0</version></versions></versioning></metadata>"
            )

            subprocess.run([sys.executable, str(SCRIPT), str(path)], check=True)

            root = ET.parse(path).getroot()
            self.assertEqual(root.findtext("versioning/latest"), "1.10.0")
            self.assertEqual(root.findtext("versioning/release"), "1.10.0")
            self.assertEqual(
                [version.text for version in root.findall("versioning/versions/version")],
                ["1.9.0", "1.10.0", "1.2.0"],
            )
            for algorithm in ("md5", "sha1", "sha256", "sha512"):
                checksum = path.with_name(f"{path.name}.{algorithm}").read_text()
                self.assertEqual(checksum, hashlib.new(algorithm, path.read_bytes()).hexdigest())

    def test_rejects_non_release_versions_without_modifying_metadata(self):
        # Snapshot versions must fail without changing the existing metadata.
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "maven-metadata.xml"
            original = (
                "<metadata><versioning><latest>1.0.0-SNAPSHOT</latest>"
                "<release>1.0.0</release><versions>"
                "<version>1.0.0-SNAPSHOT</version></versions></versioning></metadata>"
            )
            path.write_text(original)

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Expected numeric MAJOR.MINOR.PATCH versions", result.stderr)
            self.assertEqual(path.read_text(), original)


if __name__ == "__main__":
    unittest.main()
