
from pathlib import Path
import hashlib
import csv
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
OUTPUT_FILE = PROJECT_DIR / "results" / "source_file_inventory.txt"


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def inspect_csv(file_path):
    print(f"\nFILE: {file_path.name}")

    try:
        with open(
            file_path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            reader = csv.reader(file)

            first_rows = [
                next(reader, [])
                for _ in range(5)
            ]

        print("First five rows:")

        for row in first_rows:
            print(row[:8])

        # World Bank downloaded CSV files usually
        # contain four metadata rows before the header.
        if first_rows[0] and "Data Source" in first_rows[0][0]:
            print("Format: World Bank wide-format CSV")
            print("Header row:", first_rows[4][:12])

        else:
            print("Format: Standard CSV")
            print("Header row:", first_rows[0][:12])

    except Exception as error:
        print("Could not inspect CSV:", error)


def main():
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    files = sorted(
        path for path in RAW_DIR.rglob("*")
        if path.is_file()
    )

    report = []

    report.append("SOURCE FILE INVENTORY")
    report.append("=" * 60)
    report.append(
        f"Inventory date: {datetime.now().isoformat(timespec='seconds')}"
    )
    report.append(f"Raw data directory: {RAW_DIR}")
    report.append(f"Total files: {len(files)}")

    for file_path in files:
        relative_path = file_path.relative_to(PROJECT_DIR)

        report.append("\n" + "-" * 60)
        report.append(f"File: {relative_path}")
        report.append(f"Size (bytes): {file_path.stat().st_size}")
        report.append(
            f"Last modified: "
            f"{datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()}"
        )
        report.append(f"SHA-256: {calculate_sha256(file_path)}")

        if file_path.suffix.lower() == ".csv":
            inspect_csv(file_path)

    OUTPUT_FILE.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nInventory saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
