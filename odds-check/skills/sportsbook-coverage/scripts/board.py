"""Inspect one public ParlayAPI preview. Python 3.10+, no extra packages."""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

LEAGUES = {
    "nba": "basketball_nba",
    "nfl": "americanfootball_nfl",
    "nhl": "icehockey_nhl",
    "mlb": "baseball_mlb",
}
LIMIT = 2_000_000


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def decode(stream, size=None):
    raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT or (size is not None and len(raw) != int(size)):
        raise ValueError("Incomplete or oversized response")
    return json.loads(raw)


def sample(sport):
    url = f"https://parlay-api.com/v1/try/{sport}/odds"
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "OddsCheck/1.0"})
    with build_opener(NoRedirect()).open(request, timeout=10) as response:
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("Expected HTTP 200 JSON")
        board = decode(response, response.headers.get("Content-Length"))
    return board, {"url": url, "received_utc": datetime.now(timezone.utc).isoformat()}


def label(value):
    return isinstance(value, str) and 0 < len(value) <= 200 and value == value.strip()


def records(value):
    return isinstance(value, list) and all(isinstance(row, dict) for row in value)


def clock(value):
    if label(value) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)", value
    ):
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if dt.tzinfo:
                return value
        except ValueError:
            pass
    return None


def select(rows, key):
    if not records(rows) or not all(label(row.get("key")) for row in rows):
        return None, "invalid"
    matches = [r for r in rows if r["key"] == key]
    if len(matches) != 1:
        return None, ("ambiguous" if matches else "missing")
    return matches[0], None


def quote(books, key, home, away):
    book, problem = select(books, key)
    if problem:
        return {"status": f"{problem}_book"}
    market, problem = select(book.get("markets"), "h2h")
    if problem:
        return {"status": f"{problem}_market"}
    offers = market.get("outcomes")
    if not records(offers) or len(offers) != 2:
        return {"status": "need_two_outcomes"}
    prices = {}
    for outcome in offers:
        team, price = outcome.get("name"), outcome.get("price")
        if team not in (home, away) or team in prices or outcome.get("point") is not None:
            return {"status": "unexpected_selection"}
        if type(price) is not int or abs(price) < 100:
            return {"status": "invalid_american_price"}
        prices[team] = price
    return dict(
        status="both_prices",
        home=prices[home],
        away=prices[away],
        market_time=clock(market.get("last_update")),
    )


def inspect(board, sport, keys):
    if not isinstance(board, dict) or board.get("sport_key") != sport or "error" in board:
        raise ValueError("Expected a successful preview for the selected league")
    events = board.get("events")
    count = board.get("events_returned")
    if not records(events) or type(count) is not int or count != len(events) or count > 5:
        raise ValueError("Invalid preview or event count")
    results, ids = [], set()
    for game in events:
        uid, home, away = (game.get(k) for k in ("id", "home_team", "away_team"))
        if (
            game.get("sport_key") != sport
            or not all(map(label, (uid, home, away)))
            or uid in ids
            or home.casefold() == away.casefold()
        ):
            raise ValueError("Missing, repeated or conflicting event identity")
        ids.add(uid)
        books = {k: quote(game.get("bookmakers"), k, home, away) for k in keys}
        matched = all(q["status"] == "both_prices" for q in books.values())
        results.append(dict(id=uid, home_team=home, away_team=away, matched=matched, books=books))
    return dict(
        sport_key=sport,
        market="h2h",
        book_keys=list(keys),
        events_seen=count,
        games_with_both_sides_at_both_books=sum(g["matched"] for g in results),
        games=results,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="Saved preview JSON")
    source.add_argument("--live", action="store_true", help="Request one public preview")
    p.add_argument("--league", choices=LEAGUES, required=True)
    p.add_argument("--books", nargs=2, default=["draftkings", "fanduel"])
    args = p.parse_args()
    if len(set(args.books)) != 2 or not all(
        re.fullmatch("[a-z0-9_-]{1,64}", k) for k in args.books
    ):
        p.error("Use two distinct lower-case bookmaker keys")
    sport = LEAGUES[args.league]
    try:
        if args.live:
            board, source_info = sample(sport)
        else:
            with open(args.file, "rb") as stream:
                board = decode(stream)
            source_info = {"input": "saved file"}
        report = inspect(board, sport, args.books)
    except HTTPError as exc:
        print(f"HTTP {exc.code}. Coverage unknown. No retry.", file=sys.stderr)
        return 1
    except (ValueError, OSError, HTTPException, RecursionError, OverflowError):
        print(
            "Cannot verify this preview. Check the source and league. Coverage unknown.",
            file=sys.stderr,
        )
        return 1
    print(json.dumps(dict(source=source_info, **report), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
