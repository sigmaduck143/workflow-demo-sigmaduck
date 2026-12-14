


def dedupe(items):
    """Remove duplicates, keeping the first occurrence of each item in order."""
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def dedupe_seen(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result





def dedupe_dict(items):
    return list(dict.fromkeys(items))


CANDIDATES = {"seen": dedupe_seen, "dict": dedupe_dict}

dedupe = dedupe_dict