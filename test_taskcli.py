import pytest
from taskcli import add_task, complete_task, delete_task, list_tasks, main
@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "test_tasks.json"
def test_add_and_list_tasks(db_path):
    add_task(db_path, "Write documentation", due="2026-12-01")
    add_task(db_path, "Push to GitHub")
    tasks = list_tasks(db_path)
    assert len(tasks) == 2
    assert tasks[0]["title"] == "Write documentation"
    assert tasks[0]["due"] == "2026-12-01"
    assert tasks[1]["status"] == "pending"
def test_filter_by_status_and_due_date(db_path):
    t1 = add_task(db_path, "Pay bills", due="2026-12-05")
    add_task(db_path, "Clean desk", due="2026-12-05")
    add_task(db_path, "Buy groceries", due="2026-12-10")
    complete_task(db_path, t1["id"])
    done_tasks = list_tasks(db_path, status="done")
    assert len(done_tasks) == 1
    assert done_tasks[0]["title"] == "Pay bills"
    due_dec_5 = list_tasks(db_path, due="2026-12-05")
    assert len(due_dec_5) == 2
    pending_dec_5 = list_tasks(db_path, status="pending", due="2026-12-05")
    assert len(pending_dec_5) == 1
    assert pending_dec_5[0]["title"] == "Clean desk"
def test_complete_and_delete_task(db_path):
    task = add_task(db_path, "Temporary task")
    assert complete_task(db_path, task["id"]) is True
    assert list_tasks(db_path)[0]["status"] == "done"
    assert delete_task(db_path, task["id"]) is True
    assert list_tasks(db_path) == []
    assert delete_task(db_path, 999) is False
def test_cli_end_to_end(db_path, capsys):
    exit_code = main(["--file", str(db_path), "add", "Test CLI", "--due", "2026-12-15"])
    assert exit_code == 0
    main(["--file", str(db_path), "list", "--due", "2026-12-15"])
    captured = capsys.readouterr()
    assert "[ ] #1 Test CLI (due: 2026-12-15)" in captured.out
