"""Scrape 2015-16 UEFA Champions League fixtures from Wikipedia."""
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path

BASE = "https://en.wikipedia.org"
COMPETITION = "champions_league"
OUT = Path(__file__).resolve().parents[1] / "competitions" / "champions_league.csv"

HEADERS = {"User-Agent": "Mozilla/5.0 (research project, contact: student)"}

# Countries whose clubs we want to keep
BIG5_KEYWORDS = [
    # England
    "Arsenal","Chelsea","Liverpool","Manchester","Tottenham","Leicester","Southampton",
    "Everton","Swansea","Crystal","West Ham","Newcastle","Stoke","Watford","Norwich",
    "Sunderland","Bournemouth","Aston Villa","West Brom","Norwich",
    # Spain
    "Real Madrid","Barcelona","Atlético","Atletico","Valencia","Sevilla","Villarreal",
    "Athletic","Celta","Málaga","Malaga","Deportivo","Sporting","Getafe","Granada","Rayo",
    "Espanyol","Betis","Eibar","Levante","Las Palmas",
    # Germany
    "Bayern","Borussia","Dortmund","Schalke","Bayer Leverkusen","Wolfsburg","Hoffenheim",
    "Mainz","Hamburg","Hertha","Augsburg","Werder","Ingolstadt","Köln","Koln","Stuttgart",
    "Darmstadt","Frankfurt","Hannover","Paderborn",
    # Italy
    "Juventus","Roma","Napoli","Inter","Milan","Lazio","Fiorentina","Sampdoria","Atalanta",
    "Palermo","Torino","Bologna","Udinese","Chievo","Empoli","Frosinone","Verona","Genoa",
    "Carpi","Internazionale",
    # France
    "Paris","PSG","Olympique","Lyon","Marseille","Monaco","Bordeaux","Lille","Nice",
    "Rennes","Nantes","Reims","Toulouse","Lorient","Guingamp","Montpellier","Caen",
    "Angers","Troyes","Gazélec","Gazelec",
]

def clean_team(name):
    if not isinstance(name, str):
        return ""
    name = re.sub(r'\[.*?\]', '', name)
    name = re.sub(r'\(.*?\)', '', name)
    return name.strip()

def parse_date(s):
    if not isinstance(s, str) or not s.strip():
        return None
    s = re.sub(r'\[.*?\]', '', s).strip()
    for fmt in ('%d %B %Y', '%B %d, %Y', '%-d %B %Y', '%d %b %Y'):
        try:
            return datetime.strptime(s, fmt).strftime('%Y-%m-%d')
        except:
            pass
    # Try extracting date-like patterns
    m = re.search(r'(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', s)
    if m:
        try:
            return datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", '%d %B %Y').strftime('%Y-%m-%d')
        except:
            pass
    return None

def fetch_soup(url):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return BeautifulSoup(r.text, 'lxml')

def is_big5(team):
    for kw in BIG5_KEYWORDS:
        if kw.lower() in team.lower():
            return True
    return False

def scrape_group_stage():
    """Scrape group stage from the group stage sub-page."""
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_group_stage"
    soup = fetch_soup(url)
    rows = []

    # Find all groups - look for h3 headings with group names
    # Group stage matchday tables
    tables = soup.find_all('table', class_='wikitable')

    current_gw = None

    # Strategy: look for tables that have "Matchday" in nearby headings
    # or just parse all tables with Date/Home/Away structure
    for table in tables:
        headers_row = table.find('tr')
        if not headers_row:
            continue
        headers = [th.get_text(strip=True) for th in headers_row.find_all(['th','td'])]

        # Check if this looks like a fixture table
        header_str = ' '.join(headers).lower()
        if not any(x in header_str for x in ['home', 'away', 'date']):
            continue

        # Find column indices
        date_col = home_col = away_col = None
        for i, h in enumerate(headers):
            hl = h.lower()
            if 'date' in hl and date_col is None:
                date_col = i
            elif 'home' in hl and home_col is None:
                home_col = i
            elif 'away' in hl and away_col is None:
                away_col = i

        if home_col is None or away_col is None:
            continue

        # Determine matchday from preceding heading
        prev = table.find_previous(['h2','h3','h4'])
        round_name = "Group Stage"
        if prev:
            txt = prev.get_text(strip=True)
            m = re.search(r'[Mm]atch\s*[Dd]ay\s*(\d+)', txt)
            if m:
                round_name = f"Group Stage GW{m.group(1)}"

        last_date = None
        for tr in table.find_all('tr')[1:]:
            cells = tr.find_all(['td','th'])
            if len(cells) <= max(filter(None, [date_col, home_col, away_col])):
                continue

            date_str = cells[date_col].get_text(strip=True) if date_col is not None else ''
            home = clean_team(cells[home_col].get_text(strip=True))
            away = clean_team(cells[away_col].get_text(strip=True))

            if not home or not away:
                continue

            d = parse_date(date_str)
            if d:
                last_date = d
            else:
                d = last_date

            rows.append({'date': d, 'home_team': home, 'away_team': away,
                        'competition': COMPETITION, 'round': round_name})

    return rows

def scrape_knockout():
    """Scrape knockout phase."""
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_knockout_phase"
    soup = fetch_soup(url)
    rows = []

    round_map = {
        'round of 16': 'Round of 16',
        'quarter-final': 'Quarter-final',
        'semi-final': 'Semi-final',
        'final': 'Final',
    }

    # Find round headings and associated tables
    for heading in soup.find_all(['h2','h3','h4']):
        txt = heading.get_text(strip=True).lower()
        round_name = None
        for key, val in round_map.items():
            if key in txt:
                round_name = val
                break
        if not round_name:
            continue

        # Find tables after this heading until next heading of same or higher level
        for sib in heading.find_next_siblings():
            if sib.name in ['h2','h3','h4']:
                break
            if sib.name == 'table' and 'wikitable' in sib.get('class', []):
                # Parse this table
                trows = sib.find_all('tr')
                if not trows:
                    continue
                header_cells = [th.get_text(strip=True).lower() for th in trows[0].find_all(['th','td'])]

                date_col = home_col = away_col = None
                for i, h in enumerate(header_cells):
                    if 'date' in h and date_col is None:
                        date_col = i
                    elif 'home' in h and home_col is None:
                        home_col = i
                    elif 'away' in h and away_col is None:
                        away_col = i

                if home_col is None or away_col is None:
                    continue

                last_date = None
                for tr in trows[1:]:
                    cells = tr.find_all(['td','th'])
                    max_idx = max(x for x in [date_col, home_col, away_col] if x is not None)
                    if len(cells) <= max_idx:
                        continue

                    home = clean_team(cells[home_col].get_text(strip=True))
                    away = clean_team(cells[away_col].get_text(strip=True))
                    if not home or not away:
                        continue

                    date_str = cells[date_col].get_text(strip=True) if date_col is not None else ''
                    d = parse_date(date_str)
                    if d:
                        last_date = d
                    else:
                        d = last_date

                    rows.append({'date': d, 'home_team': home, 'away_team': away,
                                'competition': COMPETITION, 'round': round_name})

    return rows

def scrape_all_matches_from_main():
    """Fallback: scrape the main UCL page for any fixture tables."""
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League"
    soup = fetch_soup(url)
    rows = []

    tables = soup.find_all('table', class_='wikitable')
    for table in tables:
        trows = table.find_all('tr')
        if not trows:
            continue
        header_cells = [th.get_text(strip=True).lower() for th in trows[0].find_all(['th','td'])]
        header_str = ' '.join(header_cells)
        if not any(x in header_str for x in ['home','away']):
            continue

        date_col = home_col = away_col = None
        for i, h in enumerate(header_cells):
            if 'date' in h and date_col is None: date_col = i
            elif 'home' in h and home_col is None: home_col = i
            elif 'away' in h and away_col is None: away_col = i

        if home_col is None or away_col is None:
            continue

        prev = table.find_previous(['h2','h3','h4'])
        round_name = prev.get_text(strip=True) if prev else "Unknown"

        last_date = None
        for tr in trows[1:]:
            cells = tr.find_all(['td','th'])
            max_idx = max(x for x in [date_col, home_col, away_col] if x is not None)
            if len(cells) <= max_idx:
                continue
            home = clean_team(cells[home_col].get_text(strip=True))
            away = clean_team(cells[away_col].get_text(strip=True))
            if not home or not away:
                continue
            date_str = cells[date_col].get_text(strip=True) if date_col is not None else ''
            d = parse_date(date_str)
            if d: last_date = d
            else: d = last_date
            rows.append({'date': d, 'home_team': home, 'away_team': away,
                        'competition': COMPETITION, 'round': round_name})
    return rows

# --- Alternative robust parser using pandas read_html ---
def scrape_via_pandas(url, round_name):
    """Use pandas to read tables from a URL."""
    try:
        tables = pd.read_html(url, flavor='lxml')
        rows = []
        for t in tables:
            cols = [str(c).lower() for c in t.columns]
            col_str = ' '.join(cols)
            if not any(x in col_str for x in ['home','away']):
                continue
            # find column indices
            date_col = home_col = away_col = None
            for i, c in enumerate(cols):
                if 'date' in c and date_col is None: date_col = i
                elif 'home' in c and home_col is None: home_col = i
                elif 'away' in c and away_col is None: away_col = i
            if home_col is None or away_col is None:
                continue
            last_date = None
            for _, row in t.iterrows():
                vals = row.tolist()
                home = clean_team(str(vals[home_col]))
                away = clean_team(str(vals[away_col]))
                if not home or not away or home == 'nan' or away == 'nan':
                    continue
                date_str = str(vals[date_col]) if date_col is not None else ''
                d = parse_date(date_str)
                if d: last_date = d
                else: d = last_date
                rows.append({'date': d, 'home_team': home, 'away_team': away,
                            'competition': COMPETITION, 'round': round_name})
        return rows
    except Exception as e:
        print(f"  pandas failed for {url}: {e}")
        return []

print("Scraping Champions League group stage...")
rows = scrape_group_stage()
print(f"  Group stage: {len(rows)} rows")

print("Scraping Champions League knockout phase...")
rows += scrape_knockout()
print(f"  After knockout: {len(rows)} rows total")

if len(rows) < 50:
    print("  Low row count — trying main page fallback...")
    rows += scrape_all_matches_from_main()
    print(f"  After main page fallback: {len(rows)} rows")

df = pd.DataFrame(rows)
df = df.drop_duplicates(subset=['date','home_team','away_team'])

# Filter to Big 5 leagues
mask = df['home_team'].apply(is_big5) | df['away_team'].apply(is_big5)
df_all = df.copy()
df = df[mask].copy()

print(f"\nBefore Big5 filter: {len(df_all)} rows")
print(f"After Big5 filter: {len(df)} rows")

df.to_csv(OUT, index=False)
print(f"\nSaved to {OUT}")
print(f"Rows: {len(df)}")
if len(df) > 0:
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Missing dates: {df['date'].isna().sum()} ({df['date'].isna().mean()*100:.1f}%)")
    print(f"Rounds: {df['round'].unique().tolist()}")
