"""
Scrape 2015-16 Football League Cup (Capital One Cup) fixtures from Wikipedia.
Output: league_cup.csv with columns: date, home_team, away_team, competition, round
"""

import re
import os
import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "league_cup.csv")
WIKI_URL = "https://en.wikipedia.org/wiki/2015%E2%80%9316_Football_League_Cup"

ROUND_SECTION_MAP = {
    "First_round": "First Round",
    "Second_round": "Second Round",
    "Third_round": "Third Round",
    "Fourth_round": "Fourth Round",
    "Quarter-finals": "Quarter-finals",
    "Semi-finals": "Semi-finals",
    "Final": "Final",
}

MONTHS = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12,
}


def clean_team_name(name: str) -> str:
    """Strip tier numbers, footnote markers, and excess whitespace."""
    name = re.sub(r"\s*\(\d\)\s*", "", name)          # (2), (3), (4)
    name = re.sub(r"\[\w+\s*\d*\]", "", name)          # [a], [1], [note 1]
    name = re.sub(r"\[note\s*\d+\]", "", name, flags=re.I)
    return name.strip()


def parse_date(raw: str, fallback_year: int = 2015) -> str:
    """Convert '11 August 2015' or '22 Sep 2015' → '2015-08-11'."""
    raw = raw.strip()
    for month_name, month_num in MONTHS.items():
        for fmt_month in (month_name, month_name[:3]):
            pattern = rf"(\d{{1,2}})\s+{fmt_month}\s+(\d{{4}})"
            m = re.search(pattern, raw, re.I)
            if m:
                day, year = int(m.group(1)), int(m.group(2))
                return f"{year:04d}-{month_num:02d}-{day:02d}"
    return raw  # return as-is if parsing fails


def extract_fixtures_from_table(table, round_name: str, default_date: str = None) -> list:
    """Parse a wikitable and return list of fixture dicts."""
    fixtures = []
    rows = table.find_all("tr")
    header = []
    date_col = home_col = away_col = None

    for row in rows:
        cells = row.find_all(["th", "td"])
        texts = [c.get_text(" ", strip=True) for c in cells]

        # Detect header row
        if row.find("th") and not header:
            header = [t.lower() for t in texts]
            for i, h in enumerate(header):
                if "date" in h:
                    date_col = i
                elif "home" in h:
                    home_col = i
                elif "away" in h:
                    away_col = i
            continue

        if home_col is None or away_col is None:
            continue
        if len(texts) <= max(filter(None, [home_col, away_col, date_col or 0])):
            continue

        home = clean_team_name(texts[home_col]) if home_col < len(texts) else ""
        away = clean_team_name(texts[away_col]) if away_col < len(texts) else ""

        if not home or not away:
            continue

        raw_date = texts[date_col] if date_col is not None and date_col < len(texts) else ""
        date_str = parse_date(raw_date) if raw_date else default_date or ""

        fixtures.append({
            "date": date_str,
            "home_team": home,
            "away_team": away,
            "competition": "league_cup",
            "round": round_name,
        })

    return fixtures


def scrape():
    print(f"Fetching: {WIKI_URL}")
    resp = requests.get(WIKI_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")

    all_fixtures = []

    # Walk through the page sections
    content = soup.find(id="mw-content-text")
    current_round = None
    leg_label = ""

    for element in content.descendants:
        # Identify round headings
        if element.name in ("h2", "h3", "h4"):
            heading_id = ""
            span = element.find("span", class_="mw-headline")
            if span:
                heading_id = span.get("id", "")
                heading_text = span.get_text(strip=True)
            else:
                heading_text = element.get_text(strip=True)

            # Map heading to round name
            for key, label in ROUND_SECTION_MAP.items():
                if key.lower().replace("-", " ") in heading_id.lower().replace("-", " ") or \
                   key.lower().replace("-", " ") in heading_text.lower().replace("-", " "):
                    current_round = label
                    leg_label = ""
                    break

            # Track semi-final legs
            if current_round == "Semi-finals":
                if "first leg" in heading_text.lower():
                    leg_label = " (First Leg)"
                elif "second leg" in heading_text.lower():
                    leg_label = " (Second Leg)"

        # Parse fixture tables
        if element.name == "table" and "wikitable" in element.get("class", []):
            if current_round is None:
                continue
            round_label = current_round + leg_label
            fixtures = extract_fixtures_from_table(element, round_label)
            all_fixtures.extend(fixtures)

    if not all_fixtures:
        print("WARNING: No fixtures extracted via table parser. Trying fallback...")

    return all_fixtures


def main():
    fixtures = scrape()
    df = pd.DataFrame(fixtures, columns=["date", "home_team", "away_team", "competition", "round"])

    # Remove duplicates
    df = df.drop_duplicates(subset=["date", "home_team", "away_team"])

    # Sort by date then round
    round_order = {
        "First Round": 1, "Second Round": 2, "Third Round": 3,
        "Fourth Round": 4, "Quarter-finals": 5,
        "Semi-finals (First Leg)": 6, "Semi-finals (Second Leg)": 7, "Final": 8,
    }
    df["_sort"] = df["round"].map(round_order).fillna(9)
    df = df.sort_values(["_sort", "date"]).drop(columns=["_sort"])

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nSaved {len(df)} rows to {OUTPUT_PATH}")
    print(f"Date range: {df['date'].min()} → {df['date'].max()}")
    print(f"Rounds found: {sorted(df['round'].unique(), key=lambda r: round_order.get(r, 9))}")
    print(df.groupby("round").size().to_string())


if __name__ == "__main__":
    main()
