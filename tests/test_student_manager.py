import os
import json
import pytest
from student_manager import StudentManager


def test_add_and_search(tmp_path):
    fp = tmp_path / "data.json"
    mgr = StudentManager(str(fp))
    mgr.add_student({"id": "S1", "name": "Alice", "age": 20, "email": "a@b.com", "course": "CS", "marks": [90, 95]})
    s = mgr.search_by_id("S1")
    assert s is not None
    assert s["name"] == "Alice"
    assert s["grade"] == "A+"


def test_update_and_delete(tmp_path):
    fp = tmp_path / "data.json"
    mgr = StudentManager(str(fp))
    mgr.add_student({"id": "S2", "name": "Bob", "age": 22, "email": "b@b.com", "course": "IT", "marks": [60, 70]})
    mgr.update_student("S2", {"name": "Bobby", "marks": [70, 75]})
    s = mgr.search_by_id("S2")
    assert s["name"] == "Bobby"
    assert s["grade"] == "B"
    mgr.delete_student("S2")
    assert mgr.search_by_id("S2") is None


def test_search_by_name(tmp_path):
    fp = tmp_path / "data.json"
    mgr = StudentManager(str(fp))
    mgr.add_student({"id": "S3", "name": "Charlie", "age": 19, "email": "c@c.com", "course": "EE", "marks": [50]})
    results = mgr.search_by_name("char")
    assert len(results) == 1
