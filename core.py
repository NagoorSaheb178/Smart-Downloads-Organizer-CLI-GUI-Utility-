import os
import shutil
import pathlib
import datetime
from collections import defaultdict

# Define Categories
CATEGORIES = {
    'Documents': {'.pdf', '.docx', '.doc', '.txt', '.xlsx', '.xls', '.pptx', '.ppt', '.csv', '.rtf', '.odt'},
    'Images': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.tiff', '.webp', '.ico'},
    'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.iso'},
    'Installers': {'.exe', '.msi', '.dmg', '.pkg', '.deb', '.rpm'},
    'Audio': {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma'},
    'Video': {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm', '.m4v'},
    'Code': {'.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.ts', '.php', '.rb', '.go', '.rs', '.json', '.xml', '.sql', '.sh', '.bat'},
}

def get_category(file_extension):
    """Returns the category for a given file extension."""
    ext = file_extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return 'Others'

def get_unique_filename(destination_folder, filename):
    """
    Generates a unique filename if the file already exists in destination.
    Format: filename_YYYYMMDD_HHMMSS.ext
    """
    dest_path = destination_folder / filename
    if not dest_path.exists():
        return filename

    # File exists, generate timestamped name
    name_stem = dest_path.stem
    suffix = dest_path.suffix
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    new_filename = f"{name_stem}_{timestamp}{suffix}"
    
    # In the extremely rare case that the timestamped name also exists, append counter
    final_path = destination_folder / new_filename
    counter = 1
    while final_path.exists():
        new_filename = f"{name_stem}_{timestamp}_{counter}{suffix}"
        final_path = destination_folder / new_filename
        counter += 1
        
    return new_filename

def organize_folder(source_path, dry_run=False, log_callback=None):
    """
    Scans and organizes files in the source_path.
    
    Args:
        source_path (str): Path to the folder to organize.
        dry_run (bool): If True, only simulate moves.
        log_callback (func): Optional function to send log messages to (e.g. for GUI).
    
    Returns:
        dict: Summary of operations (category -> count).
    """
    source = pathlib.Path(source_path)
    
    if log_callback:
        log_callback(f"Starting organization for: {source}")
        if dry_run:
            log_callback("MODE: DRY RUN (No files will be moved)")
    
    if not source.exists() or not source.is_dir():
        msg = f"Error: Source path '{source_path}' is invalid or not a directory."
        if log_callback: log_callback(msg)
        raise ValueError(msg)

    summary = defaultdict(int)
    
    # Iterate over files
    for item in source.iterdir():
        if item.is_file():
            # Skip hidden files or system files if needed, but for now scan all
            if item.name.startswith('.'):
                continue
                
            category = get_category(item.suffix)
            dest_folder = source / category
            
            # Prepare destination
            if not dry_run:
                try:
                    dest_folder.mkdir(exist_ok=True)
                except Exception as e:
                    if log_callback: log_callback(f"Error creating folder {dest_folder}: {e}")
                    continue
            
            # Calculate new path
            new_filename = get_unique_filename(dest_folder, item.name)
            dest_path = dest_folder / new_filename
            
            # Log operation
            action = "Would move" if dry_run else "Moving"
            rename_note = f" (Renamed to {new_filename})" if new_filename != item.name else ""
            msg = f"{action}: {item.name} -> {category}/{new_filename}{rename_note}"
            if log_callback: log_callback(msg)
            
            # Execute move
            if not dry_run:
                try:
                    shutil.move(str(item), str(dest_path))
                    summary[category] += 1
                except Exception as e:
                    errMsg = f"Failed to move {item.name}: {e}"
                    if log_callback: log_callback(errMsg)
            else:
                summary[category] += 1
                
    if log_callback:
        log_callback("-" * 30)
        log_callback("Organization Complete!")
        log_callback("Summary:")
        for cat, count in summary.items():
            log_callback(f"  {cat}: {count} files")
            
    return dict(summary)
