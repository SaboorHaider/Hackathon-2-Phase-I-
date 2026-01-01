#!/usr/bin/env python3
"""
Test script for the upgraded Todo App CLI
"""

from todo_app import Task, TaskManager, Colors

def test_colors():
    """Test that colors are working"""
    print("Testing colors...")
    print(f"{Colors.GREEN}This should be green{Colors.RESET}")
    print(f"{Colors.RED}This should be red{Colors.RESET}")
    print("Colors test completed\n")

def test_task_creation():
    """Test creating tasks"""
    print("Testing Task creation...")
    task = Task("1", "Test task", "Test description")
    assert task.id == "1"
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed == False
    print("PASS: Task creation works")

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

def test_table_display():
    """Test the table display functionality"""
    print("\nTesting table display...")
    tm = TaskManager()

    # Add a few tasks
    tm.add_task("Short Title", "Short Desc")
    tm.add_task("A very long title that should be truncated", "A very long description that should also be truncated for the table display")

    # Test that we can retrieve tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    print("PASS: Table display preparation works")

if __name__ == "__main__":
    test_colors()
    test_task_creation()
    test_task_manager()
    test_edge_cases()
    test_table_display()
    print("\nAll tests passed!")