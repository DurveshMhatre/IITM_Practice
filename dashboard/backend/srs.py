from datetime import date, timedelta

# Map the four dashboard buttons onto the classic SM-2 quality grades.
# 1 = forgot (q0), 2 = hard (q3), 3 = good (q4), 4 = easy (q5)
_QUALITY = {1: 0, 2: 3, 3: 4, 4: 5}


def sm2_update(ease_factor: float, interval: int, repetition: int, rating: int) -> dict:
    """SuperMemo-2 scheduler.

    rating: 1=forgot, 2=hard, 3=good, 4=easy
    """
    if rating not in _QUALITY:
        raise ValueError("rating must be 1, 2, 3 or 4")
    quality = _QUALITY[rating]

    if quality < 3:
        repetition = 0
        interval = 1
    else:
        if repetition == 0:
            interval = 1
        elif repetition == 1:
            interval = 6
        else:
            interval = max(1, round(interval * ease_factor))
        repetition += 1

    ease_factor = ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    ease_factor = max(1.3, ease_factor)

    next_review = date.today() + timedelta(days=interval)
    return {
        "ease_factor": round(ease_factor, 2),
        "interval_days": interval,
        "repetition": repetition,
        "next_review_date": next_review.isoformat(),
    }
