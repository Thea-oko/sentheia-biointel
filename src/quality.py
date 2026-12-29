def decode_quality(quality_string):
    scores = []

    for character in quality_string:
        score = ord(character) - 33

        if not 0 <= score <= 93:
            raise ValueError("Invalid quality score")

        scores.append(score)

    return scores


def analyze_quality(quality_string, min_quality=30):
    scores = decode_quality(quality_string)

    if not scores:
        raise ValueError("Empty quality sequence")

    mean_quality = sum(scores) / len(scores)

    low_quality = sum(
        1 for score in scores
        if score < min_quality
    )

    return {
        "mean_quality": round(mean_quality, 2),
        "minimum_quality": min(scores),
        "maximum_quality": max(scores),
        "low_quality_bases": low_quality,
        "low_quality_percentage": round(
            low_quality / len(scores) * 100, 2
        )
    }