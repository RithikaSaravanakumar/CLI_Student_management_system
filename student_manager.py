import json
import os
import re
from typing import List, Dict, Any, Optional


class StudentManager:
    def __init__(self, filename: str = "students.json"):
        base = os.path.dirname(__file__)
        self.path = os.path.join(base, filename)
        self.students: List[Dict[str, Any]] = []
        self._load()

    def _load(self) -> None:
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    self.students = json.load(f)
            except Exception:
                self.students = []
        else:
            self.students = []

    def _save(self) -> None:
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.students, f, indent=2)

    def _find_index(self, student_id: str) -> Optional[int]:
        for i, s in enumerate(self.students):
            if s.get("id") == student_id:
                return i
        return None

    def add_student(self, student: Dict[str, Any]) -> None:
        sid = str(student.get("id", "")).strip()
        if not sid:
            raise ValueError("Student ID is required")
        if self._find_index(sid) is not None:
            raise ValueError("Student ID already exists")

        student["id"] = sid
        student["age"] = int(student.get("age", 0))
        student["email"] = student.get("email", "").strip()
        student["marks"] = [float(x) for x in student.get("marks", [])]
        total, avg = self.calculate_total_and_average(student["marks"])
        student["total"] = total
        student["average"] = avg
        student["grade"] = self.grade_from_avg(avg)

        if not self._valid_email(student["email"]):
            raise ValueError("Invalid email")

        self.students.append(student)
        self._save()

    def update_student(self, student_id: str, updates: Dict[str, Any]) -> None:
        idx = self._find_index(student_id)
        if idx is None:
            raise KeyError("Student ID not found")
        student = self.students[idx]
        for k, v in updates.items():
            if k == "marks":
                student["marks"] = [float(x) for x in v]
            elif k == "age":
                student["age"] = int(v)
            elif k == "id":
                continue
            else:
                student[k] = v

        total, avg = self.calculate_total_and_average(student.get("marks", []))
        student["total"] = total
        student["average"] = avg
        student["grade"] = self.grade_from_avg(avg)

        if not self._valid_email(student.get("email", "")):
            raise ValueError("Invalid email")

        self.students[idx] = student
        self._save()

    def delete_student(self, student_id: str) -> None:
        idx = self._find_index(student_id)
        if idx is None:
            raise KeyError("Student ID not found")
        del self.students[idx]
        self._save()

    def search_by_id(self, student_id: str) -> Optional[Dict[str, Any]]:
        idx = self._find_index(student_id)
        return self.students[idx] if idx is not None else None

    def search_by_name(self, name: str) -> List[Dict[str, Any]]:
        name = name.lower().strip()
        return [s for s in self.students if name in s.get("name", "").lower()]

    def list_students(self) -> List[Dict[str, Any]]:
        return list(self.students)

    @staticmethod
    def calculate_total_and_average(marks: List[float]) -> (float, float):
        if not marks:
            return 0.0, 0.0
        total = sum(marks)
        avg = total / len(marks)
        return total, avg

    @staticmethod
    def grade_from_avg(avg: float) -> str:
        if avg >= 90:
            return "A+"
        if avg >= 80:
            return "A"
        if avg >= 70:
            return "B"
        if avg >= 60:
            return "C"
        if avg >= 50:
            return "D"
        return "F"

    @staticmethod
    def _valid_email(email: str) -> bool:
        if not email:
            return False
        # simple regex for validation
        return re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+$", email) is not None
