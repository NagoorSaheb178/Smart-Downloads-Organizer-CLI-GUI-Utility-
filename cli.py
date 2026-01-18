import argparse
import os
import pathlib
import sys
from core import organize_folder

def run_cli():
    parser = argparse.ArgumentParser(description="Smart Downloads Organizer CLI")
    
    # Default path logic
    # If no path is provided, we might want to default to Downloads, or raise error.
    # The user request said: "Default folder (Downloads)"
    # We will try to detect Downloads folder.
    default_downloads = None
    if os.name == 'nt':
        default_downloads = pathlib.Path.home() / "Downloads"
    else:
        default_downloads = pathlib.Path.home() / "Downloads"

    parser.add_argument('--path', type=str, default=str(default_downloads), help='Path to the folder to organize.')
    parser.add_argument('--dry-run', action='store_true', help='Simulate the organization without moving files.')
    parser.add_argument('--gui', action='store_true', help='Launch the Graphical User Interface.')
    
    args = parser.parse_args()

    # If --gui flag is present, we return a signal to the main entry point to switch to GUI
    if args.gui:
        return "GUI_MODE"

    print(f"Smart Downloads Organizer (CLI Mode)")
    print(f"Target: {args.path}")
    print(f"Dry Run: {args.dry_run}")
    print("-" * 30)

    try:
        organize_folder(args.path, dry_run=args.dry_run, log_callback=print)
    except Exception as e:
        print(f"Critical Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_cli()
