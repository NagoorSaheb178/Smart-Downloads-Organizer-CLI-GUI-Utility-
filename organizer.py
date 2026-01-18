import sys
import cli

def main():
    """
    Entry point for the Smart Downloads Organizer.
    Logic:
    1. Parse arguments using CLI module.
    2. If CLI module detects --gui flag, it returns "GUI_MODE".
    3. If not, CLI runs and exits.
    """
    # We call cli.run_cli(), which will parse args.
    # If args.gui is true, it returns "GUI_MODE" and doesn't run logic.
    # If standard CLI usage, it runs logic and returns None.
    
    result = cli.run_cli()
    
    if result == "GUI_MODE":
        print("Launching GUI...")
        try:
            import gui
            gui.run_gui()
        except ImportError as e:
            print(f"Error: Could not import GUI module. {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
