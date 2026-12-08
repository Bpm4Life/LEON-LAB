"""Read-only integrity and tone-slot analysis for the observed P4708 layouts."""
import binascii
import hashlib
from pathlib import Path

SIZES = {"sound": 1330, "config": 55}

def load(path, hex_text=False):
    p = Path(path)
    return bytes.fromhex(p.read_text()) if hex_text else p.read_bytes()

def crc16(data):
    return binascii.crc_hqx(data, 0xffff)

def inspect(data, kind=None):
    if kind is not None and kind not in SIZES:
        raise ValueError("unknown dataset kind")
    if len(data) < 6:
        raise ValueError("dataset envelope is too short")
    stored = int.from_bytes(data[-2:], "big")
    computed = crc16(data[:-2])
    return {"length": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            "crc_stored": f"{stored:04X}", "crc_computed": f"{computed:04X}",
            "crc_valid": stored == computed,
            "size_valid": None if kind is None else len(data) == SIZES[kind],
            "version_tail_hex": data[-4:-2].hex()}

def compare(a, b):
    if len(a) != len(b):
        raise ValueError("different lengths: positional comparison is ambiguous")
    return [{"offset": i, "before": x, "after": y,
             "region": "checksum" if i >= len(a)-2 else "body"}
            for i, (x,y) in enumerate(zip(a,b)) if x != y]

def eq_slots(sound, config):
    for data, kind in [(sound,"sound"),(config,"config")]:
        info = inspect(data, kind)
        if not info["size_valid"] or not info["crc_valid"]:
            raise ValueError(f"{kind}: invalid size or checksum")
    rows = []
    for i in range(5):
        base, r = 1+6*i, 9+3*i
        lo = int.from_bytes(config[r:r+1], "big", signed=True)
        hi = int.from_bytes(config[r+2:r+3], "big", signed=True)
        rows.append({"index": i, "type_raw": sound[base], "q_raw": sound[base+1],
                     "frequency_hz": int.from_bytes(sound[base+2:base+4], "big"),
                     "tail_raw": int.from_bytes(sound[base+4:base+6], "big"),
                     "min_raw": lo, "max_raw": hi, "range_order_valid": lo <= hi,
                     "range_enabled": lo != 0 or hi != 0})
    return rows
