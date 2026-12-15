"""Summarize per-frame pipeline timings, in milliseconds."""
import argparse
import csv
import math
import statistics

STAGES = ("preprocess_ms", "inference_ms", "postprocess_ms")


def report(stream):
    reader = csv.DictReader(stream)
    if not set(STAGES).issubset(reader.fieldnames or []):
        raise ValueError(f"Required columns: {STAGES}")
    rows = []
    for line in reader:
        values = [float(line[key] or "nan") for key in STAGES]
        values.append(sum(values))
        if not all(math.isfinite(value) and value >= 0 for value in values):
            raise ValueError(f"Invalid timing on line {reader.line_num}")
        rows.append(values)
    if not rows:
        raise ValueError("No frames")
    for name, samples in zip((*STAGES, "stage_sum_ms"), zip(*rows)):
        yield name, len(rows), statistics.median(samples), sorted(samples)[math.ceil(.95 * len(rows)) - 1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            print("stage,frames,median_ms,p95_ms")
            for stage, count, median, p95 in report(stream):
                print(f"{stage},{count},{median:.3f},{p95:.3f}")
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
