"""
Scrape 2015-16 football fixtures from Wikipedia for 8 competitions.
Output: one CSV per competition in data/fixtures/raw/
Columns: date (YYYY-MM-DD), home_team, away_team, competition, round
"""

import re
import os
import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

BIG5_KEYWORDS = [
    # England
    "Arsenal","Chelsea","Liverpool","Manchester","Tottenham","Leicester",
    "Southampton","Everton","Swansea","Crystal Palace","West Ham","Newcastle",
    "Stoke","Watford","Norwich","Sunderland","Bournemouth","Aston Villa",
    "West Brom","West Bromwich",
    # Spain
    "Real Madrid","Barcelona","Atlético","Atletico","Valencia","Sevilla",
    "Villarreal","Athletic Club","Celta","Málaga","Malaga","Deportivo",
    "Sporting Gijón","Getafe","Granada","Rayo Vallecano","Espanyol","Betis",
    "Eibar","Levante","Las Palmas",
    # Germany
    "Bayern","Borussia Dortmund","Schalke","Bayer Leverkusen","Wolfsburg",
    "Hoffenheim","Mainz","Hamburger","Hertha","Augsburg","Werder",
    "Ingolstadt","FC Köln","Köln","Koeln","Stuttgart","Darmstadt",
    "Eintracht Frankfurt","Hannover","Borussia Mönchengladbach",
    # Italy
    "Juventus","Roma","Napoli","Inter","Internazionale","Milan","Lazio",
    "Fiorentina","Sampdoria","Atalanta","Palermo","Torino","Bologna",
    "Udinese","Chievo","Empoli","Frosinone","Hellas Verona","Genoa","Carpi",
    # France
    "Paris Saint-Germain","PSG","Olympique Lyonnais","Lyon","Marseille",
    "Monaco","Bordeaux","Lille","Nice","Rennes","Nantes","Reims","Toulouse",
    "Lorient","Guingamp","Montpellier","Caen","Angers","Troyes",
    "Gazélec Ajaccio","GFC Ajaccio","SC Bastia","Evian","Metz","Strasbourg",
]

def is_big5(team):
    for kw in BIG5_KEYWORDS:
        if kw.lower() in team.lower():
            return True
    return False

def clean_team(name):
    if not isinstance(name, str):
        return ""
    name = re.sub(r'\[.*?\]', '', name)
    name = re.sub(r'\(.*?\)', '', name)
    name = name.replace('\xa0', ' ')
    return name.strip()

def parse_date(s):
    if not isinstance(s, str) or not s.strip():
        return None
    s = re.sub(r'\[.*?\]', '', s).strip()
    # ISO in parens
    m = re.search(r'\((\d{4}-\d{2}-\d{2})\)', s)
    if m:
        return m.group(1)
    # bare ISO
    m = re.search(r'\b(\d{4}-\d{2}-\d{2})\b', s)
    if m:
        return m.group(1)
    # "17 February 2016"
    m = re.search(
        r'(\d{1,2})\s+(January|February|March|April|May|June|July|'
        r'August|September|October|November|December)\s+(\d{4})',
        s, re.IGNORECASE
    )
    if m:
        try:
            return datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", '%d %B %Y').strftime('%Y-%m-%d')
        except:
            pass
    # "February 17, 2016"
    m = re.search(
        r'(January|February|March|April|May|June|July|'
        r'August|September|October|November|December)\s+(\d{1,2}),?\s+(\d{4})',
        s, re.IGNORECASE
    )
    if m:
        try:
            return datetime.strptime(f"{m.group(2)} {m.group(1)} {m.group(3)}", '%d %B %Y').strftime('%Y-%m-%d')
        except:
            pass
    return None

def fetch_soup(url):
    time.sleep(0.5)  # polite
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return BeautifulSoup(r.text, 'lxml')

# ============================================================
# Core parsers
# ============================================================

def parse_footballboxes(soup, round_name, competition_id):
    """Extract fixtures from Wikipedia's div.footballbox elements."""
    rows = []
    last_date = None
    boxes = soup.find_all('div', class_='footballbox')
    for box in boxes:
        # Date from ftitle or fdate
        for cls in ['ftitle', 'fdate']:
            tag = box.find(class_=cls)
            if tag:
                d = parse_date(tag.get_text(' ', strip=True))
                if d:
                    last_date = d
                break
        home_tag = box.find(class_='fhome')
        away_tag = box.find(class_='faway')
        if not home_tag or not away_tag:
            continue
        home = clean_team(home_tag.get_text(' ', strip=True))
        away = clean_team(away_tag.get_text(' ', strip=True))
        if not home or not away:
            continue
        rows.append({
            'date': last_date,
            'home_team': home,
            'away_team': away,
            'competition': competition_id,
            'round': round_name,
        })
    return rows

def parse_footballboxes_with_headings(soup, competition_id, round_map, skip_patterns=None):
    """
    Parse footballboxes, tracking round from preceding headings.
    round_map: list of (search_str, round_label) pairs, matched case-insensitively.
    skip_patterns: list of strings — if heading matches, skip (no round set).
    """
    rows = []
    current_round = None
    last_date = None

    content = soup.find('div', class_='mw-parser-output') or soup

    for tag in content.descendants:
        if not hasattr(tag, 'name') or tag.name is None:
            continue

        if tag.name in ('h2', 'h3', 'h4'):
            txt = tag.get_text(' ', strip=True).lower()
            # Check skip patterns
            if skip_patterns and any(p.lower() in txt for p in skip_patterns):
                current_round = None
                continue
            # Match round
            for search, label in round_map:
                if search.lower() in txt:
                    current_round = label
                    last_date = None
                    break

        if tag.name == 'div' and 'footballbox' in tag.get('class', []):
            if current_round is None:
                continue
            for cls in ['ftitle', 'fdate']:
                dt = tag.find(class_=cls)
                if dt:
                    d = parse_date(dt.get_text(' ', strip=True))
                    if d:
                        last_date = d
                    break
            home_tag = tag.find(class_='fhome')
            away_tag = tag.find(class_='faway')
            if not home_tag or not away_tag:
                continue
            home = clean_team(home_tag.get_text(' ', strip=True))
            away = clean_team(away_tag.get_text(' ', strip=True))
            if not home or not away:
                continue
            rows.append({
                'date': last_date,
                'home_team': home,
                'away_team': away,
                'competition': competition_id,
                'round': current_round,
            })
    return rows

def parse_wikitable_fixtures(soup, round_name, competition_id):
    """Fallback: parse wikitable-style fixture tables."""
    rows = []
    for table in soup.find_all('table', class_='wikitable'):
        trows = table.find_all('tr')
        if not trows:
            continue
        headers = [th.get_text(strip=True).lower() for th in trows[0].find_all(['th','td'])]
        hstr = ' '.join(headers)
        if not any(x in hstr for x in ['home','away']):
            continue
        date_col = home_col = away_col = None
        for i, h in enumerate(headers):
            if 'date' in h and date_col is None: date_col = i
            elif 'home' in h and home_col is None: home_col = i
            elif 'away' in h and away_col is None: away_col = i
        if home_col is None or away_col is None:
            continue
        last_date = None
        for tr in trows[1:]:
            cells = tr.find_all(['td','th'])
            req = max(x for x in [date_col, home_col, away_col] if x is not None)
            if len(cells) <= req:
                continue
            home = clean_team(cells[home_col].get_text(strip=True))
            away = clean_team(cells[away_col].get_text(strip=True))
            if not home or not away:
                continue
            ds = cells[date_col].get_text(strip=True) if date_col is not None else ''
            d = parse_date(ds)
            if d: last_date = d
            else: d = last_date
            rows.append({'date': d, 'home_team': home, 'away_team': away,
                         'competition': competition_id, 'round': round_name})
    return rows

def follow_round_links(soup, base_url, competition_id, round_map, skip_patterns=None):
    """
    Find links to per-round sub-pages in a main competition page,
    then parse each sub-page.
    """
    rows = []
    links = soup.find_all('a', href=True)
    visited = set()
    for link in links:
        href = link['href']
        title = link.get('title', '') or link.get_text(strip=True)
        # Check if link title matches any round
        for search, label in round_map:
            if search.lower() in title.lower() or search.lower() in href.lower():
                full_url = f"https://en.wikipedia.org{href}" if href.startswith('/wiki/') else href
                if full_url in visited:
                    continue
                visited.add(full_url)
                if skip_patterns and any(p.lower() in full_url.lower() for p in skip_patterns):
                    continue
                try:
                    sub_soup = fetch_soup(full_url)
                    sub_rows = parse_footballboxes(sub_soup, label, competition_id)
                    if not sub_rows:
                        sub_rows = parse_wikitable_fixtures(sub_soup, label, competition_id)
                    rows.extend(sub_rows)
                    print(f"    Sub-page {label}: {len(sub_rows)} fixtures")
                except Exception as e:
                    print(f"    WARNING: failed to fetch {full_url}: {e}")
                break
    return rows

def save_csv(rows, competition_id):
    df = pd.DataFrame(rows, columns=['date','home_team','away_team','competition','round'])
    df = df.drop_duplicates(subset=['date','home_team','away_team'])
    df = df[df['home_team'].str.len() > 1]
    df = df[df['away_team'].str.len() > 1]
    path = os.path.join(OUT_DIR, f"{competition_id}.csv")
    df.to_csv(path, index=False)
    missing = df['date'].isna().sum()
    pct = missing / len(df) * 100 if len(df) > 0 else 0
    print(f"  Saved {competition_id}: {len(df)} rows, "
          f"{df['date'].min()} to {df['date'].max()}, "
          f"missing dates: {missing} ({pct:.1f}%)")
    return df


# ============================================================
# Competition scrapers
# ============================================================

def scrape_champions_league():
    cid = 'champions_league'
    print(f"\n{'='*50}\nScraping {cid}")
    rows = []

    # --- Group stage ---
    gs_url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_group_stage"
    gs_soup = fetch_soup(gs_url)

    GW_DATES = {
        '2015-09-15': 'GW1', '2015-09-16': 'GW1',
        '2015-09-29': 'GW2', '2015-09-30': 'GW2',
        '2015-10-20': 'GW3', '2015-10-21': 'GW3',
        '2015-11-03': 'GW4', '2015-11-04': 'GW4',
        '2015-11-24': 'GW5', '2015-11-25': 'GW5',
        '2015-12-08': 'GW6', '2015-12-09': 'GW6',
    }

    last_date = None
    for box in gs_soup.find_all('div', class_='footballbox'):
        for cls in ['ftitle', 'fdate']:
            dt = box.find(class_=cls)
            if dt:
                d = parse_date(dt.get_text(' ', strip=True))
                if d:
                    last_date = d
                break
        home_tag = box.find(class_='fhome')
        away_tag = box.find(class_='faway')
        if not home_tag or not away_tag:
            continue
        home = clean_team(home_tag.get_text(' ', strip=True))
        away = clean_team(away_tag.get_text(' ', strip=True))
        if not home or not away:
            continue
        gw = GW_DATES.get(last_date, '')
        rnd = f"Group Stage {gw}".strip() if gw else "Group Stage"
        rows.append({'date': last_date, 'home_team': home, 'away_team': away,
                     'competition': cid, 'round': rnd})
    print(f"  Group stage: {len(rows)} fixtures")

    # --- Knockout phase ---
    ko_url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_knockout_phase"
    ko_soup = fetch_soup(ko_url)
    ko_round_map = [
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    ko_rows = parse_footballboxes_with_headings(ko_soup, cid, ko_round_map)
    print(f"  Knockout: {len(ko_rows)} fixtures")
    rows.extend(ko_rows)

    # Filter Big 5
    df = pd.DataFrame(rows)
    before = len(df)
    df = df[(df['home_team'].apply(is_big5)) | (df['away_team'].apply(is_big5))]
    print(f"  Big5 filter: {before} -> {len(df)}")
    return save_csv(df.to_dict('records'), cid)


def scrape_europa_league():
    cid = 'europa_league'
    print(f"\n{'='*50}\nScraping {cid}")
    rows = []

    # --- Group stage ---
    gs_url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Europa_League_group_stage"
    gs_soup = fetch_soup(gs_url)

    GW_DATES = {
        '2015-09-17': 'GW1',
        '2015-10-01': 'GW2',
        '2015-10-22': 'GW3',
        '2015-11-05': 'GW4',
        '2015-11-26': 'GW5',
        '2015-12-10': 'GW6',
    }

    last_date = None
    for box in gs_soup.find_all('div', class_='footballbox'):
        for cls in ['ftitle', 'fdate']:
            dt = box.find(class_=cls)
            if dt:
                d = parse_date(dt.get_text(' ', strip=True))
                if d:
                    last_date = d
                break
        home_tag = box.find(class_='fhome')
        away_tag = box.find(class_='faway')
        if not home_tag or not away_tag:
            continue
        home = clean_team(home_tag.get_text(' ', strip=True))
        away = clean_team(away_tag.get_text(' ', strip=True))
        if not home or not away:
            continue
        gw = GW_DATES.get(last_date, '')
        rnd = f"Group Stage {gw}".strip() if gw else "Group Stage"
        rows.append({'date': last_date, 'home_team': home, 'away_team': away,
                     'competition': cid, 'round': rnd})
    print(f"  Group stage: {len(rows)} fixtures")

    # --- Knockout phase ---
    ko_url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Europa_League_knockout_phase"
    ko_soup = fetch_soup(ko_url)
    ko_round_map = [
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    ko_rows = parse_footballboxes_with_headings(ko_soup, cid, ko_round_map)
    print(f"  Knockout: {len(ko_rows)} fixtures")
    rows.extend(ko_rows)

    # Filter Big 5
    df = pd.DataFrame(rows)
    before = len(df)
    df = df[(df['home_team'].apply(is_big5)) | (df['away_team'].apply(is_big5))]
    print(f"  Big5 filter: {before} -> {len(df)}")
    return save_csv(df.to_dict('records'), cid)


def scrape_competition_with_subpages(main_url, cid, round_map, skip_qual=None):
    """
    Generic scraper: fetch main page, follow round sub-page links,
    and parse footballboxes on each sub-page.
    """
    print(f"\n{'='*50}\nScraping {cid}")
    print(f"  Main URL: {main_url}")
    main_soup = fetch_soup(main_url)

    rows = []
    visited_urls = set()

    # First try parsing the main page directly with heading-based round detection
    direct_rows = parse_footballboxes_with_headings(
        main_soup, cid, round_map, skip_patterns=skip_qual
    )
    rows.extend(direct_rows)
    print(f"  Direct parse (main page): {len(direct_rows)} fixtures")

    # Then follow links to sub-pages
    all_links = main_soup.find_all('a', href=True)
    for a in all_links:
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited_urls:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        matched_round = None
        for search, label in round_map:
            if search.lower() in link_text or search.lower() in href.lower():
                matched_round = label
                break
        if matched_round is None:
            continue
        if skip_qual and any(q.lower() in full_url.lower() or q.lower() in link_text
                             for q in skip_qual):
            continue
        visited_urls.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched_round, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched_round, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched_round} ({href}): {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: failed {full_url}: {e}")

    return save_csv(rows, cid)


def scrape_fa_cup():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_FA_Cup"
    cid = 'fa_cup'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    round_map = [
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
        ('third round', 'Third Round'),
        ('fourth round', 'Fourth Round'),
        ('fifth round', 'Fifth Round'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    skip = ['extra preliminary', 'preliminary', 'qualifying']

    # Try main page direct parse
    direct = parse_footballboxes_with_headings(main_soup, cid, round_map, skip_patterns=skip)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    # Follow sub-page links
    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if skip and any(q.lower() in link_text or q.lower() in href_lower for q in skip):
            continue
        if 'fa_cup' not in href_lower and 'fa-cup' not in href_lower and '2015' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if search.lower() in link_text or search.replace(' ', '_').lower() in href_lower:
                matched = label
                break
        if matched is None:
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    if len(rows) < 10:
        # Fallback: parse all wikitables on main page
        wt = parse_wikitable_fixtures(main_soup, 'Unknown Round', cid)
        rows.extend(wt)
        print(f"  Wikitable fallback: {len(wt)} fixtures")

    return save_csv(rows, cid)


def scrape_league_cup():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_Football_League_Cup"
    cid = 'league_cup'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    round_map = [
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
        ('third round', 'Third Round'),
        ('fourth round', 'Fourth Round'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]

    direct = parse_footballboxes_with_headings(main_soup, cid, round_map)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if '2015' not in href_lower and '2016' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if search.lower() in link_text or search.replace(' ', '_').lower() in href_lower:
                matched = label
                break
        if matched is None:
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    return save_csv(rows, cid)


def scrape_copa_del_rey():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_Copa_del_Rey"
    cid = 'copa_del_rey'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    round_map = [
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
    ]
    skip = ['qualifying', 'preliminary', 'pre-round']

    direct = parse_footballboxes_with_headings(main_soup, cid, round_map, skip_patterns=skip)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if 'copa' not in href_lower and '2015' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if (search.lower() in link_text or
                    search.replace(' ', '_').lower() in href_lower or
                    search.replace(' ', '-').lower() in href_lower):
                matched = label
                break
        if matched is None:
            continue
        if skip and any(q.lower() in full_url.lower() for q in skip):
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    return save_csv(rows, cid)


def scrape_dfb_pokal():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_DFB-Pokal"
    cid = 'dfb_pokal'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    round_map = [
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
        ('third round', 'Third Round'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]

    direct = parse_footballboxes_with_headings(main_soup, cid, round_map)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if 'dfb' not in href_lower and 'pokal' not in href_lower and '2015' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if (search.lower() in link_text or
                    search.replace(' ', '_').lower() in href_lower):
                matched = label
                break
        if matched is None:
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    return save_csv(rows, cid)


def scrape_coppa_italia():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_Coppa_Italia"
    cid = 'coppa_italia'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    round_map = [
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
        ('fifth round', 'Fifth Round'),
        ('fourth round', 'Fourth Round'),
        ('third round', 'Third Round'),
        ('second round', 'Second Round'),
        ('first round', 'First Round'),
    ]
    skip = ['qualifying', 'preliminary']

    direct = parse_footballboxes_with_headings(main_soup, cid, round_map, skip_patterns=skip)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if 'coppa' not in href_lower and 'italia' not in href_lower and '2015' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if (search.lower() in link_text or
                    search.replace(' ', '_').lower() in href_lower):
                matched = label
                break
        if matched is None:
            continue
        if skip and any(q.lower() in full_url.lower() for q in skip):
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    return save_csv(rows, cid)


def scrape_coupe_de_france():
    url = "https://en.wikipedia.org/wiki/2015%E2%80%9316_Coupe_de_France"
    cid = 'coupe_de_france'
    print(f"\n{'='*50}\nScraping {cid}")
    main_soup = fetch_soup(url)
    rows = []

    # Focus on later rounds with professional clubs
    round_map = [
        ('round of 64', 'Round of 64'),
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
        ('seventh round', 'Round of 64'),
        ('eighth round', 'Round of 32'),
        ('ninth round', 'Round of 16'),
    ]
    skip = ['first round', 'second round', 'third round', 'fourth round',
            'fifth round', 'sixth round', 'qualifying', 'preliminary',
            'regional', 'amateur']

    direct = parse_footballboxes_with_headings(main_soup, cid, round_map, skip_patterns=skip)
    rows.extend(direct)
    print(f"  Direct parse: {len(direct)} fixtures")

    visited = set()
    for a in main_soup.find_all('a', href=True):
        href = a['href']
        if not href.startswith('/wiki/'):
            continue
        full_url = f"https://en.wikipedia.org{href}"
        if full_url in visited:
            continue
        link_text = (a.get('title', '') + ' ' + a.get_text(strip=True)).lower()
        href_lower = href.lower()
        if 'coupe' not in href_lower and 'france' not in href_lower and '2015' not in href_lower:
            continue
        matched = None
        for search, label in round_map:
            if (search.lower() in link_text or
                    search.replace(' ', '_').lower() in href_lower):
                matched = label
                break
        if matched is None:
            continue
        if skip and any(q.lower() in link_text or q.lower() in href_lower for q in skip):
            continue
        visited.add(full_url)
        try:
            sub_soup = fetch_soup(full_url)
            sub_rows = parse_footballboxes(sub_soup, matched, cid)
            if not sub_rows:
                sub_rows = parse_wikitable_fixtures(sub_soup, matched, cid)
            rows.extend(sub_rows)
            print(f"    Sub-page {matched}: {len(sub_rows)} fixtures")
        except Exception as e:
            print(f"    WARNING: {e}")

    # If very few rows, try more permissive approach
    if len(rows) < 5:
        print("  Low row count — trying permissive parse...")
        all_direct = parse_footballboxes_with_headings(main_soup, cid, [
            ('round', 'Round'), ('final', 'Final'), ('quarter', 'Quarter-final'),
            ('semi', 'Semi-final')
        ])
        rows.extend(all_direct)

    return save_csv(rows, cid)


# ============================================================
# Validation
# ============================================================

def validate():
    print(f"\n{'='*60}")
    print("VALIDATION SUMMARY")
    print(f"{'='*60}")
    competitions = [
        'fa_cup', 'league_cup', 'copa_del_rey', 'dfb_pokal',
        'coppa_italia', 'coupe_de_france', 'coupe_de_la_ligue',
        'champions_league', 'europa_league'
    ]
    results = []
    for cid in competitions:
        path = os.path.join(OUT_DIR, f"{cid}.csv")
        if not os.path.exists(path):
            results.append({'competition': cid, 'n_fixtures': 0,
                           'date_min': 'MISSING', 'date_max': 'MISSING',
                           'missing_date_pct': 'N/A', 'status': 'MISSING'})
            continue
        df = pd.read_csv(path)
        n = len(df)
        if n == 0:
            results.append({'competition': cid, 'n_fixtures': 0,
                           'date_min': 'EMPTY', 'date_max': 'EMPTY',
                           'missing_date_pct': 'N/A', 'status': 'EMPTY'})
            continue
        missing = df['date'].isna().sum()
        pct = missing / n * 100
        status = 'OK' if n > 0 and pct <= 5 else ('WARN: missing dates' if pct > 5 else 'WARN: 0 rows')
        results.append({
            'competition': cid,
            'n_fixtures': n,
            'date_min': df['date'].min(),
            'date_max': df['date'].max(),
            'missing_date_pct': f"{pct:.1f}%",
            'status': status,
        })

    summary = pd.DataFrame(results)
    pd.set_option('display.max_colwidth', 30)
    pd.set_option('display.width', 120)
    print(summary.to_string(index=False))
    return summary


# ============================================================
# Main
# ============================================================

if __name__ == '__main__':
    print("Starting fixture scraping for 2015-16 season")
    print(f"Output directory: {OUT_DIR}")

    try:
        scrape_champions_league()
    except Exception as e:
        print(f"ERROR champions_league: {e}")

    try:
        scrape_europa_league()
    except Exception as e:
        print(f"ERROR europa_league: {e}")

    try:
        scrape_fa_cup()
    except Exception as e:
        print(f"ERROR fa_cup: {e}")

    try:
        scrape_league_cup()
    except Exception as e:
        print(f"ERROR league_cup: {e}")

    try:
        scrape_copa_del_rey()
    except Exception as e:
        print(f"ERROR copa_del_rey: {e}")

    try:
        scrape_dfb_pokal()
    except Exception as e:
        print(f"ERROR dfb_pokal: {e}")

    try:
        scrape_coppa_italia()
    except Exception as e:
        print(f"ERROR coppa_italia: {e}")

    try:
        scrape_coupe_de_france()
    except Exception as e:
        print(f"ERROR coupe_de_france: {e}")

    validate()
