# #CSVProcessing
# #ClassroomReport
# #PathSafe

import csv
import os


def generate_report(csv_path):
    scores = []

    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                scores.append(int(row["score"]))
            except (KeyError, ValueError):
                pass

    return {
        "total_students": len(scores),
        "average_score": sum(scores) / len(scores) if scores else 0,
        "highest_score": max(scores) if scores else None,
        "lowest_score": min(scores) if scores else None
    }


if __name__ == "__main__":
    # #AbsolutePathFix
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    csv_file_path = os.path.join(BASE_DIR, "data", "classroom.csv")

    report = generate_report(csv_file_path)
    print(report)
