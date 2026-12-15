# === Stage 7: Фильтрация записей ===
# Project: PhotoWalks
def filter_walks_by_district(walks, district):
    if not district:
        return list(walks)
    return [walk for walk in walks if walk.get("district") == district]


def filter_walks_by_date_range(walks, start_date, end_date):
    if not start_date or not end_date:
        return list(walks)
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
    except ValueError:
        return []
    return [walk for walk in walks if start <= walk.get("date") <= end]


def filter_walks(walks, district=None, start_date=None, end_date=None):
    result = walks
    result = filter_walks_by_district(result, district)
    result = filter_walks_by_date_range(result, start_date, end_date)
    return result


if __name__ == "__main__":
    sample_walks = [
        {"id": 1, "name": "Sunrise Park", "district": "Central", "date": "2024-03-15"},
        {"id": 2, "name": "Riverside", "district": "North", "date": "2024-03-16"},
        {"id": 3, "name": "Hilltop", "district": "Central", "date": "2024-03-17"},
        {"id": 4, "name": "Lakeside", "district": "South", "date": "2024-03-18"},
    ]

    print("All walks:", len(sample_walks))
    print("Central district:", filter_walks_by_district(sample_walks, "Central"))
    print("March 2024:", filter_walks_by_date_range(sample_walks, "2024-03-01", "2024-03-31"))
    print("Central in March:", filter_walks(sample_walks, "Central", "2024-03-01", "2024-03-31"))
    print("Empty district (all):", len(filter_walks_by_district(sample_walks, "")))
