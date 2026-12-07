def dedupe(items):
    """Remove duplicates, keeping the first occurrence of each item in order."""
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


CANDIDATES = {}
