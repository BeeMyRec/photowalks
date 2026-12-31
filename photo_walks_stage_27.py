# === Stage 27: Сохранение в файл ===
# Project: PhotoWalks
import json
import os
import tempfile


def atomic_write_json(path, data):
    directory = os.path.dirname(os.path.abspath(path))
    file_handle = None
    try:
        fd, tmp_path = tempfile.mkstemp(prefix=".photo", suffix=".tmp", dir=directory)
        file_handle = open(fd, "w", encoding="utf-8")
        json.dump(data, file_handle, indent=2, ensure_ascii=False)
        file_handle.flush()
        os.fsync(file_handle.fileno())
        os.replace(tmp_path, path)
    except Exception:
        if file_handle is not None:
            file_handle.close()
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def load_state(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as file_handle:
            return json.load(file_handle)
    return {}


def save_state(path, state):
    atomic_write_json(path, state)
