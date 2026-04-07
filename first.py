import os
import sys
import shutil
import logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

NO_EXT = 'no_ext'
DEFAULT_TARGET = "./dict"

def process_directory(source_path, target_path, executor):
    logging.debug(f'Processing directory {source_path}')
    for item in source_path.iterdir():
        if item.is_dir():
            process_directory(item, target_path, executor)
        else:
            executor.submit(copy_file, item, target_path)

def get_unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    i = 1
    with True:
        new_name = f"{stem} ({i}) {suffix}"
        new_path = parent / new_name
        if not new_path.exists():
            return new_path
        i += 1

def copy_file(file_path, target_root):
    try:
        suffix_ = file_path.suffix
        if suffix_ == "":
            folder = target_root / NO_EXT
        else:
            ext = suffix_.lstrip('.')
            folder = target_root / ext
        folder.mkdir(parents=True, exist_ok=True)
        new_path = folder / file_path.name
        new_path = get_unique_path(new_path)
        logging.debug(f"Copying {file_path} -> {new_path}")
        shutil.copy2(file_path, new_path)
    except Exception:
        logging.exception(f"Failed to copy {file_path}")
if __name__ == '__main__':
    logging.basicConfig(level=logging.DEBUG, format='%(threadName)s %(message)s')
    source_path = Path(sys.argv[1])
    if len(sys.argv) > 2:
        target_path = Path(sys.argv[2])
    else:    
        target_path = Path(DEFAULT_TARGET)
    with ThreadPoolExecutor(max_workers=5) as executor:
        process_directory(source_path, target_path, executor)


            