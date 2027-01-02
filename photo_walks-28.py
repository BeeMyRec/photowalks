# === Stage 28: Загрузка из файла ===
# Project: PhotoWalks
def load_state(path, default):
    """Load saved state from a JSON file.

    Returns the parsed dict on success. If the file is missing or its
    contents are damaged (invalid JSON or wrong shape), the caller-supplied
    default is returned instead of raising.
    """
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return default
    if not isinstance(data, dict):
        return default
    return data


def save_state(path, state):
    """Persist state to a JSON file, creating parent directories if needed."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, ensure_ascii=False)
