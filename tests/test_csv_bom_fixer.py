import tempfile
import unittest
from pathlib import Path

import csv_bom_fixer as cbf


class TestCsvBomFixer(unittest.TestCase):
    def test_utf8_without_bom_adds_bom_and_crlf(self):
        raw = "单号,品名\n0001,桌面理线夹\n".encode("utf-8")
        text, enc, has_bom = cbf.detect_and_decode(raw)
        self.assertEqual(enc, "utf-8")
        self.assertFalse(has_bom)
        out = cbf.encode_csv_bytes(text, "utf8-bom-crlf")
        self.assertTrue(out.startswith(b"\xef\xbb\xbf"))
        self.assertIn(b"\r\n", out)
        self.assertEqual(out[3:].decode("utf-8"), "单号,品名\r\n0001,桌面理线夹\r\n")

    def test_gbk_auto_detected_and_converted(self):
        raw = "测试,0001\n".encode("gb18030")
        text, enc, has_bom = cbf.detect_and_decode(raw)
        self.assertEqual(enc, "gb18030")
        self.assertFalse(has_bom)
        self.assertEqual(text, "测试,0001\n")

    def test_already_bom_no_double_bom(self):
        raw = b"\xef\xbb\xbf" + "你好,世界\n".encode("utf-8")
        text, enc, has_bom = cbf.detect_and_decode(raw)
        self.assertTrue(has_bom)
        out = cbf.encode_csv_bytes(text, "utf8-bom-crlf")
        self.assertFalse(out.startswith(b"\xef\xbb\xbf\xef\xbb\xbf"))

    def test_batch_folder_and_source_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            src_dir = Path(tmp) / "in"
            out_dir = Path(tmp) / "out"
            src_dir.mkdir()
            (src_dir / "a.csv").write_bytes("编号,城市\n0001,苏州\n".encode("gb18030"))
            (src_dir / "b.csv").write_bytes("id,name\n0002,测试\n".encode("utf-8"))
            self.assertEqual(cbf.main([str(src_dir), "-o", str(src_dir)]), 2)
            self.assertEqual(cbf.main([str(src_dir), "-o", str(out_dir)]), 0)
            a_out = (out_dir / "a.csv").read_bytes()
            b_out = (out_dir / "b.csv").read_bytes()
            self.assertTrue(a_out.startswith(b"\xef\xbb\xbf"))
            self.assertIn("苏州", a_out[3:].decode("utf-8"))
            self.assertTrue(b_out.startswith(b"\xef\xbb\xbf"))
            self.assertIn("测试", b_out[3:].decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
