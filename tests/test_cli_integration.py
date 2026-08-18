import pytest
from student_manager import StudentManager


def run_menu_with_inputs(tmp_path, monkeypatch, inputs):
    db = tmp_path / "cli_students.json"
    import app

    monkeypatch.setattr(app, 'StudentManager', lambda: StudentManager(str(db)))

    seq = iter(inputs)

    def fake_input(prompt=''):
        try:
            return next(seq)
        except StopIteration:
            raise EOFError()

    monkeypatch.setattr('builtins.input', fake_input)
    with pytest.raises(SystemExit):
        app.menu()


def test_cli_add_display_and_exit(tmp_path, monkeypatch, capsys):
    inputs = [
        '1',           # Add Student
        'CLI1',        # ID
        'Cli User',    # Name
        '20',          # Age
        'cli@example.com',
        'CS',
        '80,90',       # marks
        '5',           # Display All Students
        '7'            # Exit
    ]
    run_menu_with_inputs(tmp_path, monkeypatch, inputs)
    captured = capsys.readouterr()
    assert 'Student added.' in captured.out
    assert 'Cli User' in captured.out


def test_cli_add_duplicate_shows_error(tmp_path, monkeypatch, capsys):
    inputs = [
        '1', 'DUP1', 'Dup', '21', 'd@d.com', 'X', '50',  # first add
        '1', 'DUP1', 'Dup2', '22', 'd2@d.com', 'Y', '60', # duplicate add
        '7'
    ]
    run_menu_with_inputs(tmp_path, monkeypatch, inputs)
    captured = capsys.readouterr()
    assert 'Student added.' in captured.out
    assert 'Error:' in captured.out


def test_cli_delete_confirmation(tmp_path, monkeypatch, capsys):
    inputs = [
        '1', 'DEL1', 'Todel', '19', 't@t.com', 'C', '40',
        '3', 'DEL1', 'y',  # delete
        '5',                # display all
        '7'
    ]
    run_menu_with_inputs(tmp_path, monkeypatch, inputs)
    captured = capsys.readouterr()
    assert 'Student deleted.' in captured.out
