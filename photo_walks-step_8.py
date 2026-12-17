# === Stage 8: Сортировка записей ===
# Project: PhotoWalks
def sort_walks_by_name(walks, reverse=False):
    return sorted(walks, key=lambda w: w["name"], reverse=reverse)


def sort_walks_by_created_at(walks, reverse=False):
    return sorted(
        walks,
        key=lambda w: w["created_at"],
        reverse=reverse,
    )


def sort_walks_by_name_then_created_at(walks, reverse=False):
    return sorted(
        walks,
        key=lambda w: (w["name"], w["created_at"]),
        reverse=reverse,
    )
