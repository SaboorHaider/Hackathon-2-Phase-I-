#!/usr/bin/env python3
"""
Test script for upgraded Todo App CLI
"""

from todo_app import Task, TaskManager, Colors

def test_task_creation_with_colors():
    """Test creating tasks and checking colored output"""
    print("Testing Task creation with colors...")
    task = Task("1", "Test task", "Test description")
    assert task.id == "1"
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed == False
    print("PASS: Task creation works")

    # Test colored status
    incomplete_status = task.get_colored_status()
    assert Colors.RED in incomplete_status
    assert "❌" in incomplete_status
    print("PASS: Incomplete task shows red")

    # Mark task as complete and test
    task.completed = True
    complete_status = task.get_colored_status()
    assert Colors.GREEN in complete_status
    assert "✅" in complete_status
    print("PASS: Complete task shows green")


def test_task_manager():
    """Test TaskManager functionality"""
    print("\nTesting TaskManager...")
    tm = TaskManager()

    # Test adding a task
    task = tm.add_task("Test task", "Test description")
    assert len(tm.get_all_tasks()) == 1
    print("PASS: Add task works")

    # Test updating a task
    original_id = task.id
    updated = tm.update_task(original_id, "Updated task", "Updated description")
    assert updated == True
    assert tm.get_all_tasks()[0].title == "Updated task"
    assert tm.get_all_tasks()[0].description == "Updated description"
    print("PASS: Update task works")

    # Test marking complete
    marked = tm.mark_task_complete(original_id, True)
    assert marked == True
    assert tm.get_all_tasks()[0].completed == True
    print("PASS: Mark task complete works")

    # Test toggling
    tm.toggle_task_completion(original_id)
    assert tm.get_all_tasks()[0].completed == False
    print("PASS: Toggle task works")

    # Test deleting
    deleted = tm.delete_task(original_id)
    assert deleted == True
    assert len(tm.get_all_tasks()) == 0
    print("PASS: Delete task works")


def test_edge_cases():
    """Test edge cases"""
    print("\nTesting edge cases...")
    tm = TaskManager()

    # Test operations on non-existent tasks
    assert tm.update_task("nonexistent", "title") == False
    assert tm.delete_task("nonexistent") == False
    assert tm.mark_task_complete("nonexistent") == False
    assert tm.toggle_task_completion("nonexistent") == False
    print("PASS: Non-existent task handling works")

    # Test empty task list
    assert len(tm.get_all_tasks()) == 0
    print("PASS: Empty task list works")


def test_table_formatting():
    """Test that tasks can be formatted for table display"""
    print("\nTesting table formatting...")
    tm = TaskManager()

    # Add some tasks
    task1 = tm.add_task("Short title", "Short desc")
    task2 = tm.add_task("A very long task title that should be truncated", "A very long description that should also be truncated if it's too long")

    # Just verify the tasks were added
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    print("PASS: Tasks added successfully")

    # Test that colored status methods work
    for task in tasks:
        status = task.get_colored_status()
        assert isinstance(status, str)
        assert "✅" in status or "❌" in status
    print("PASS: Colored status methods work")


if __name__ == "__main__":
    test_task_creation_with_colors()
    test_task_manager()
    test_edge_cases()
    test_table_formatting()
    print("\nAll tests passed!")