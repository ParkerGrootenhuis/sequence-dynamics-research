"""Join the five archive parts with Python 3. No third-party packages required."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO

base = Path(__file__).resolve().parent
target = base / "Total_Sequence_Research_Handoff_RG44_NC2_Compact.zip"
expected = "8dc7aa5837dcca706ba8f2a516c63783cdda518bc3e953b89649f52cca0a797b"

if __name__ == "__main__":
    data = b"".join((base / f"handoff.zip.{i:03d}").read_bytes() for i in range(1, 6))
    if sha256(data).hexdigest() != expected:
        raise SystemExit("SHA-256 mismatch. Download all five parts from the same revision.")
    with ZipFile(BytesIO(data)) as archive:
        bad = archive.testzip()
        if bad is not None:
            raise SystemExit(f"CRC error in {bad}")
    if target.exists():
        if sha256(target.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"An unrelated file already exists at {target}")
    else:
        with target.open("xb") as output:
            output.write(data)
    print(f"Verified {target.name} ({len(data):,} bytes)")
