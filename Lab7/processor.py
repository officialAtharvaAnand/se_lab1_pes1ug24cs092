"""Input processing for the assigned tennis scoring application.

Each function returns ``None`` for malformed input instead of raising.
"""


def _nonnegative_integer(token):
    token = token.strip()
    if not token or not token.isascii() or not token.isdecimal():
        return None
    try:
        return int(token)
    except ValueError:  # Python's limit on extremely long integer strings
        return None


def parse_score(text):
    """Parse nonnegative points in A-B form, or return None."""
    if not isinstance(text, str):
        return None
    parts = text.split("-")
    if len(parts) != 2:
        return None
    a, b = (_nonnegative_integer(part) for part in parts)
    return (a, b) if a is not None and b is not None else None

def game_lead(text):
    """Return the point lead for a conventional game score, or None."""
    if not isinstance(text, str):
        return None
    points = {"0": 0, "15": 1, "30": 2, "40": 3}
    parts = [part.strip() for part in text.split("-")]
    if len(parts) != 2 or any(part not in points for part in parts):
        return None
    return points[parts[0]] - points[parts[1]]

def set_spread(games_csv):
    """Return the range of nonnegative game counts in CSV, or None."""
    if not isinstance(games_csv, str):
        return None
    games = [_nonnegative_integer(part) for part in games_csv.split(",")]
    if any(game is None for game in games):
        return None
    return max(games) - min(games)

def main():
    print("==== Running parse_score ====")
    user_input = input("Enter points won as A-B (e.g. 3-2): ")
    result = parse_score(user_input)
    print("Points A and B:", result)

    print("\n==== Running game_lead ====")
    user_input = input("Enter a game score (e.g. 40-30): ")
    result = game_lead(user_input)
    print("Lead in Points:", result)

    print("\n==== Running set_spread ====")
    user_input = input("Enter games won per set as CSV (e.g. 6,4,7): ")
    result = set_spread(user_input)
    print("Spread:", result)

if __name__ == "__main__":
    main()
