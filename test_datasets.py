import unittest
from datasets import crc16, inspect, compare, eq_slots

def envelope(body):
    return bytes(body) + crc16(body).to_bytes(2, "big")

def synthetic_pair(enabled):
    # Entirely artificial fixtures, not usable vehicle datasets.
    s, c = bytearray(1328), bytearray(53)
    for i, f in enumerate([110,250,1000,4000,10000]):
        pos = 1+6*i
        s[pos:pos+6] = bytes([6,5])+f.to_bytes(2,"big")+b"\x00\x5a"
        if i in enabled:
            c[9+3*i:12+3*i] = b"\xf7\x00\x09"
    return envelope(s), envelope(c)

class DatasetTests(unittest.TestCase):
    def test_standard_crc_vector(self):
        self.assertEqual(crc16(b"123456789"),0x29b1)
    def test_valid_envelope(self):
        s,c = synthetic_pair(range(5))
        self.assertTrue(inspect(s,"sound")["crc_valid"])
        self.assertTrue(inspect(c,"config")["size_valid"])
    def test_tampered_body(self):
        s,_ = synthetic_pair([])
        self.assertFalse(inspect(bytes([s[0]^1])+s[1:])["crc_valid"])
    def test_wrong_size(self):
        self.assertFalse(inspect(envelope(b"1234"),"sound")["size_valid"])
    def test_short_input(self):
        with self.assertRaises(ValueError): inspect(b"123")
    def test_three_ranges(self):
        self.assertEqual(sum(r["range_enabled"] for r in eq_slots(*synthetic_pair([0,2,4]))),3)
    def test_five_ranges(self):
        rows = eq_slots(*synthetic_pair(range(5)))
        self.assertEqual([r["frequency_hz"] for r in rows],[110,250,1000,4000,10000])
        self.assertTrue(all((r["min_raw"],r["max_raw"])==(-9,9) for r in rows))
    def test_reject_bad_crc(self):
        s,c = synthetic_pair([])
        with self.assertRaises(ValueError): eq_slots(s,c[:-1]+bytes([c[-1]^1]))
    def test_diff(self):
        self.assertEqual(compare(b"123456",b"123457")[0]["region"],"checksum")
        self.assertEqual(compare(b"123456",b"023456")[0]["offset"],0)
    def test_diff_length(self):
        with self.assertRaises(ValueError): compare(b"1",b"12")
