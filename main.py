"""One-line Yelp review from a game character rating its player."""

import os

REVIEW = (
    "★☆☆☆☆ He left me AFK in lava for 47 minutes, respawned me into "
    "the same boss 12 times, then blamed my build. I have died for his "
    "curiosity; he has learned nothing but my scream."
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def validate(review: str) -> None:
    """Guard the gate: one non-empty line, at most 199 characters."""
    if not review.strip():
        raise ValueError("review must not be empty")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if len(review) > 199:
        raise ValueError(f"review is {len(review)} characters; limit is 199")
    stars = review.split(" ", 1)[0]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        raise ValueError("review must open with a five-star rating")
    if "AFK" not in review or "respawned" not in review:
        raise ValueError("review must name a concrete player habit")


def main() -> None:
    validate(REVIEW)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
