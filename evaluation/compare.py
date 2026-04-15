def compare(v1, v2):
    result = {}
    for metric in v1.index:
        result[metric] = "v2" if v2[metric] > v1[metric] else "v1"

    result["overall"] = "v2" if sum(v2) > sum(v1) else "v1"
    return result