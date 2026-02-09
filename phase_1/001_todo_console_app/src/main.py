"""
Main CLI entry point for the Todo Console Application.
"""
import argparse
import sys
from typing import Optional
from .task import InMemoryTaskStorage
from .persistent_storage import FileTaskStorage
from .task_service import TaskService
from .lib.exceptions import InvalidTaskError, TaskNotFoundError


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog='todo',
        description='Todo Console Application - Manage your tasks from the command line'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('--title', required=True, help='Title of the task')
    add_parser.add_argument('--description', help='Description of the task', default='')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    
    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
    complete_parser.add_argument('--id', type=int, required=True, help='ID of the task to mark complete')
    
    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a task as incomplete')
    incomplete_parser.add_argument('--id', type=int, required=True, help='ID of the task to mark incomplete')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update task details')
    update_parser.add_argument('--id', type=int, required=True, help='ID of the task to update')
    update_parser.add_argument('--title', help='New title for the task')
    update_parser.add_argument('--description', help='New description for the task')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('--id', type=int, required=True, help='ID of the task to delete')
    
    return parser


def handle_add(service: TaskService, args) -> None:
    """Handle the add command."""
    try:
        task_id = service.add_task(args.title, args.description)
        print(f"Task added successfully with ID: {task_id}")
    except (ValueError, InvalidTaskError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_list(service: TaskService, args) -> None:
    """Handle the list command."""
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks found.")
        return
    
    print(f"{'ID':<4} {'Status':<12} {'Title':<30} {'Description'}")
    print("-" * 70)
    for task in tasks:
        status = f"[{task.status_str}]"
        print(f"{task.id:<4} {status:<12} {task.title[:30]:<30} {task.description}")


def handle_complete(service: TaskService, args) -> None:
    """Handle the complete command."""
    try:
        service.mark_complete(args.id)
        print(f"Task {args.id} marked as complete")
    except (KeyError, TaskNotFoundError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_incomplete(service: TaskService, args) -> None:
    """Handle the incomplete command."""
    try:
        service.mark_incomplete(args.id)
        print(f"Task {args.id} marked as incomplete")
    except (KeyError, TaskNotFoundError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_update(service: TaskService, args) -> None:
    """Handle the update command."""
    try:
        service.update_task(args.id, args.title, args.description)
        print(f"Task {args.id} updated successfully")
    except (KeyError, TaskNotFoundError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except (ValueError, InvalidTaskError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_delete(service: TaskService, args) -> None:
    """Handle the delete command."""
    try:
        service.delete_task(args.id)
        print(f"Task {args.id} deleted successfully")
    except (KeyError, TaskNotFoundError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main(args=None, storage=None) -> int:
    """Main entry point for the CLI application."""
    parser = create_parser()
    parsed_args = parser.parse_args(args)

    if not parsed_args.command:
        parser.print_help()
        return 0

    # Initialize service with persistent file-based storage by default
    # Allow storage to be injected for testing purposes
    if storage is None:
        storage = FileTaskStorage()
    service = TaskService(storage)

    # Dispatch to appropriate handler
    handlers = {
        'add': handle_add,
        'list': handle_list,
        'complete': handle_complete,
        'incomplete': handle_incomplete,
        'update': handle_update,
        'delete': handle_delete
    }

    handler = handlers.get(parsed_args.command)
    if handler:
        handler(service, parsed_args)
    else:
        parser.print_help()

    return 0


if __name__ == "__main__":
    sys.exit(main())