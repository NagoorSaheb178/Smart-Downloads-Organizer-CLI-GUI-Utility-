# Smart Downloads Organizer

A Python utility to automatically organize your Downloads folder (or any target folder) into category-based subfolders.

## Features
- **Core Functionality**: automatically categorizes files into Documents, Images, Archives, Installers, Audio, Video, Code, and Others.
- **CLI Support**: Run from the command line with options for custom paths and dry-run simulations.
- **GUI Support**: User-friendly interface built with Tkinter for easy operation.
- **Safety**: Handles duplicate filenames by renaming (e.g., `resume.pdf` -> `resume_20231027_103000.pdf`) and supports dry-runs to preview changes.

## Installation
No external dependencies are required. Just ensure you have Python 3.x installed.

## Usage

### Command Line Interface (CLI)

Run the script directly to organize your default Downloads folder:
```bash
python organizer.py
```

Specify a custom folder path:
```bash
python organizer.py --path "C:/Users/YourName/Desktop/MyFolder"
```

Run a dry-run simulation (preview what would happen):
```bash
python organizer.py --dry-run
```

Launch the GUI from CLI:
```bash
python organizer.py --gui
```

### Graphical User Interface (GUI)
1. Run `python organizer.py --gui` or simply double-click the script if configured.
2. Select the target folder using the "Browse" button.
3. Check "Dry Run" if you want to test without moving files.
4. Click "Organize Now".
5. View the real-time log and summary of operations.

## Design Decisions
- **Extension-based Categorization**: Simple and robust way to sort files.
- **Independence**: CLI and GUI are separate modules sharing the same core logic (`core.py`).
- **Safety First**: Dry-run mode and non-destructive renaming (conflict resolution) prevent data loss.
- **Standard Libraries**: Built using only Python's standard libraries (`os`, `shutil`, `pathlib`, `tkinter`, `argparse`) for maximum portability and zero setup.

## Project Structure
- `organizer.py`: Entry point.
- `core.py`: Contains the logic for scanning, categorizing, and moving files.
- `cli.py`: Handles command-line arguments and interaction.
- `gui.py`: Implements the Tkinter-based user interface.

## License
MIT
