import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def read_json(path, default):
    file = Path(path)
    return json.loads(file.read_text(encoding="utf-8")) if file.exists() else default


def validate_result(data):
    if data.get("schema_version") != 1:
        raise SystemExit("Invalid grading artifact schema.")
    days = data.get("days")
    if not isinstance(days, dict) or not days:
        raise SystemExit("The grading artifact contains no day results.")
    for day, score in days.items():
        if not str(day).isdigit() or not 1 <= int(day) <= 40:
            raise SystemExit(f"Invalid course day: {day}")
        if not isinstance(score, dict):
            raise SystemExit(f"Invalid score record for day {day}.")
        earned, available = score.get("earned"), score.get("available")
        if not isinstance(earned, int) or not isinstance(available, int):
            raise SystemExit(f"Invalid point values for day {day}.")
        if not 0 <= earned <= available <= 25:
            raise SystemExit(f"Out-of-range points for day {day}.")
        if not isinstance(score.get("checks", []), list):
            raise SystemExit(f"Invalid checks for day {day}.")
    return days


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python grading/record_progress.py grade-result.json")
    result = read_json(sys.argv[1], {})
    days = validate_result(result)
    login = os.environ["PR_AUTHOR"].strip()
    if not login or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-" for c in login):
        raise SystemExit("Missing or invalid GitHub username.")

    gradebook_path = Path("docs/data/students.json")
    book = read_json(gradebook_path, {"schema_version": 1, "students": {}})
    if book.get("schema_version") != 1 or not isinstance(book.get("students"), dict):
        raise SystemExit("Invalid student gradebook.")
    now = datetime.now(timezone.utc).isoformat()
    students = book["students"]
    student = students.setdefault(login, {
        "username": login,
        "display_name": login,
        "joined_at": now,
        "total_points": 0,
        "days_completed": 0,
        "days": {},
        "activity": [],
        "total_submissions": 0
    })

    run_id = str(os.environ["GRADING_RUN_ID"])
    activity = student.setdefault("activity", [])
    if any(str(item.get("run_id")) == run_id for item in activity):
        print(f"Run {run_id} was already recorded; no duplicate points added.")
        return

    for day, score in days.items():
        old = student.setdefault("days", {}).get(str(day), {
            "best_points": 0, "last_points": 0, "attempts": 0, "checks": []
        })
        earned = int(score["earned"])
        old["attempts"] = int(old.get("attempts", 0)) + 1
        old["last_points"] = earned
        if earned >= int(old.get("best_points", 0)):
            old["best_points"] = earned
            old["best_checks"] = score.get("checks", [])
        old["checks"] = score.get("checks", [])
        old["last_attempt_at"] = now
        student["days"][str(day)] = old

    student["total_points"] = sum(int(item.get("best_points", 0)) for item in student["days"].values())
    student["days_completed"] = sum(1 for item in student["days"].values() if int(item.get("best_points", 0)) == 25)
    student["total_submissions"] = int(student.get("total_submissions", 0)) + 1
    student["last_active_at"] = now
    activity.append({
        "run_id": run_id,
        "pull_request": int(os.environ["PR_NUMBER"]),
        "pull_request_url": os.environ["PR_URL"],
        "commit": os.environ["HEAD_SHA"],
        "recorded_at": now,
        "earned": int(result.get("earned", 0)),
        "available": int(result.get("available", 0)),
        "days_attempted": sorted((str(day) for day in days), key=int)
    })
    student["activity"] = activity[-100:]
    book["updated_at"] = now
    gradebook_path.write_text(json.dumps(book, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Recorded {login}: {student['total_points']}/1000 points across {student['days_completed']}/40 completed days.")


if __name__ == "__main__":
    main()
