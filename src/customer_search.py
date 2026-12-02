def search_names(names: list[str], query: str) -> list[str]:
    """Match the trimmed query in input order. A blank query has no matches."""
    term = query.strip().casefold()
    if not term:
        return []
    return [name for name in names if term in name.casefold()]
