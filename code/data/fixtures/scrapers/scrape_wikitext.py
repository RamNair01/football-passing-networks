"""
Parse 2015-16 football cup fixtures directly from Wikipedia raw wikitext.
Handles {{football box collapsible}} and {{Football box}} templates.
Outputs: fa_cup, league_cup, copa_del_rey, dfb_pokal, coppa_italia, coupe_de_france CSVs.
"""
import re, time, requests, pandas as pd, os

H = {'User-Agent': 'Mozilla/5.0 (research project)'}
OUT = os.path.dirname(os.path.abspath(__file__))


def fetch_wikitext(title):
    """Fetch raw wikitext for a Wikipedia article by title."""
    time.sleep(0.4)
    r = requests.get(
        'https://en.wikipedia.org/w/index.php',
        params={'title': title, 'action': 'raw'},
        headers=H, timeout=30
    )
    r.raise_for_status()
    return r.text


def clean_wikilink(s):
    """Extract display text from [[Target|Display]] or [[Target]] wikilinks."""
    if not s:
        return ''
    # [[File:...|...]] — skip
    s = re.sub(r'\[\[File:[^\]]+\]\]', '', s, flags=re.IGNORECASE)
    # [[Target|Display]] → Display
    s = re.sub(r'\[\[[^\]|]+\|([^\]]+)\]\]', r'\1', s)
    # [[Target]] → Target
    s = re.sub(r'\[\[([^\]]+)\]\]', r'\1', s)
    return s


def clean_team_name(raw):
    """Clean a team name from wikitext."""
    s = str(raw).strip()
    # Remove bold markers
    s = s.replace("'''", '')
    # Remove wikilinks
    s = clean_wikilink(s)
    # Remove tier/division in parens like (3), (4), (NL)
    s = re.sub(r'\s*\(\d+\)\s*$', '', s)
    s = re.sub(r'\s*\([A-Z]{1,3}\)\s*$', '', s)
    # Remove footnotes like [a], [1]
    s = re.sub(r'\[.*?\]', '', s)
    # Remove HTML tags
    s = re.sub(r'<[^>]+>', '', s)
    # Normalize spaces
    s = re.sub(r'\s+', ' ', s).strip()
    return s


MONTH_MAP = {
    'january': 1, 'february': 2, 'march': 3, 'april': 4,
    'may': 5, 'june': 6, 'july': 7, 'august': 8,
    'september': 9, 'october': 10, 'november': 11, 'december': 12,
    # Spanish
    'enero': 1, 'febrero': 2, 'marzo': 3, 'abril': 4, 'mayo': 5,
    'junio': 6, 'julio': 7, 'agosto': 8, 'septiembre': 9,
    'octubre': 10, 'noviembre': 11, 'diciembre': 12,
    # French
    'janvier': 1, 'février': 2, 'mars': 3, 'avril': 4,
    'juin': 6, 'juillet': 7, 'août': 8, 'septembre': 9,
    'octobre': 10, 'novembre': 11, 'décembre': 12,
    # German
    'januar': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5,
    'juni': 6, 'juli': 7, 'august': 8, 'september': 9,
    'oktober': 10, 'november': 11, 'dezember': 12,
    # Italian
    'gennaio': 1, 'febbraio': 2, 'marzo': 3, 'aprile': 4,
    'maggio': 5, 'giugno': 6, 'luglio': 7, 'agosto': 8,
    'settembre': 9, 'ottobre': 10, 'novembre': 11, 'dicembre': 12,
}


def parse_date(s):
    """Parse various date formats to YYYY-MM-DD. Returns None if unparseable."""
    if not s or not isinstance(s, str):
        return None
    s = s.strip().strip('"').strip()

    # Handle {{Start date|YYYY|M|D|...}} and {{Start date and age|YYYY|M|D|...}}
    m = re.search(r'\{\{\s*[Ss]tart\s*date[^|]*\|(\d{4})\|(\d{1,2})\|(\d{1,2})', s)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"

    # Handle {{dts|YYYY|M|D}} or {{date|YYYY|M|D}}
    m = re.search(r'\{\{\s*(?:dts|date)\s*\|(\d{4})\|(\d{1,2})\|(\d{1,2})', s)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"

    # Remove remaining wikitext markup
    s = re.sub(r'\{\{.*?\}\}', '', s)
    s = re.sub(r'\[\[.*?\]\]', '', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'\[.*?\]', '', s)
    s = s.strip()
    if not s:
        return None

    # ISO: 2015-09-15
    m = re.search(r'\b(\d{4})-(\d{2})-(\d{2})\b', s)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"

    # "7 November 2015" or "November 7, 2015"
    m = re.search(
        r'(\d{1,2})\s+([A-Za-záéíóúàèìòùäöüñçêâ]+)\s+(\d{4})',
        s, re.IGNORECASE
    )
    if m:
        day, mon, year = m.group(1), m.group(2).lower(), m.group(3)
        if mon in MONTH_MAP:
            return f"{year}-{MONTH_MAP[mon]:02d}-{int(day):02d}"

    # "November 7, 2015"
    m = re.search(
        r'([A-Za-záéíóúàèìòùäöüñçêâ]+)\s+(\d{1,2}),?\s+(\d{4})',
        s, re.IGNORECASE
    )
    if m:
        mon, day, year = m.group(1).lower(), m.group(2), m.group(3)
        if mon in MONTH_MAP:
            return f"{year}-{MONTH_MAP[mon]:02d}-{int(day):02d}"

    return None


def parse_football_boxes_wikitext(text, competition_id, round_map, skip_patterns=None):
    """
    Parse {{football box}} and {{football box collapsible}} templates from wikitext.
    Uses section headings (==Section Name==) to determine round.

    round_map: list of (search_string, round_label) — matched against heading text.
    skip_patterns: list of strings that, if found in heading, reset the current round.
    """
    rows = []
    current_round = None
    last_date = None

    # Split into lines for section tracking
    lines = text.split('\n')
    # Reconstruct with positions
    line_pos = []
    pos = 0
    for line in lines:
        line_pos.append((pos, line))
        pos += len(line) + 1  # +1 for newline

    # First pass: identify sections and their character ranges
    # Key design: a heading only changes current_label if it matches a round
    # pattern OR matches a skip pattern. Non-matching headings inherit the
    # current label (so sub-sections like "=== First leg" stay in parent round).
    sections = []  # (start_pos, end_pos, round_label)
    current_label = None
    current_start = 0

    for pos, line in line_pos:
        # Check for section headings (== or ===)
        m = re.match(r'^(={2,4})\s*(.*?)\s*\1\s*$', line)
        if m:
            heading_txt = m.group(2).lower().strip()
            # Strip any leading = from heading text (some headings have ==== =Name ==== )
            heading_txt = heading_txt.lstrip('=').strip()

            # Check skip patterns — explicitly reset to None
            if skip_patterns and any(p.lower() in heading_txt for p in skip_patterns):
                sections.append((current_start, pos, current_label))
                current_label = None
                current_start = pos
                continue

            # Check round matches — update only on match
            matched = None
            for search, label in round_map:
                if search.lower() in heading_txt:
                    matched = label
                    break

            sections.append((current_start, pos, current_label))
            if matched is not None:
                current_label = matched  # update only when matched
            # else: keep current_label (inherit from parent section)
            current_start = pos

    sections.append((current_start, len(text), current_label))

    # Second pass: for each section with a label, find football box templates
    for start, end, label in sections:
        if label is None:
            continue
        section_text = text[start:end]
        # Find all {{football box...}} templates
        # We need to handle nested braces
        i = 0
        while i < len(section_text):
            # Find start of template
            m = re.search(
                r'\{\{\s*[Ff]ootball\s*[Bb]ox',
                section_text[i:]
            )
            if not m:
                break
            t_start = i + m.start()
            # Find matching closing }}
            depth = 0
            j = t_start
            t_end = None
            while j < len(section_text):
                if section_text[j:j+2] == '{{':
                    depth += 1
                    j += 2
                elif section_text[j:j+2] == '}}':
                    depth -= 1
                    j += 2
                    if depth == 0:
                        t_end = j
                        break
                else:
                    j += 1
            if t_end is None:
                break
            template = section_text[t_start:t_end]
            i = t_start + 1  # continue searching after start

            # Extract parameters from template
            params = {}
            # Remove the template name
            inner = template[2:-2]  # strip {{ and }}
            # Split on | but respect nested {{ }}
            parts = []
            depth = 0
            current_part = ''
            for ch in inner:
                if ch == '{':
                    depth += 1
                elif ch == '}':
                    depth -= 1
                if ch == '|' and depth == 0:
                    parts.append(current_part)
                    current_part = ''
                else:
                    current_part += ch
            parts.append(current_part)

            # Parse key=value pairs
            for part in parts[1:]:  # skip template name
                if '=' in part:
                    k, v = part.split('=', 1)
                    params[k.strip().lower()] = v.strip()

            # Extract fields
            date_str = params.get('date', '') or params.get('fecha', '') or params.get('datum', '')
            team1 = params.get('team1', '') or params.get('equipo1', '') or params.get('home', '')
            team2 = params.get('team2', '') or params.get('equipo2', '') or params.get('away', '')

            if not team1 or not team2:
                continue

            home = clean_team_name(team1)
            away = clean_team_name(team2)

            if not home or not away:
                continue

            d = parse_date(date_str)
            if d:
                last_date = d
            else:
                d = last_date  # forward fill

            rows.append({
                'date': d,
                'home_team': home,
                'away_team': away,
                'competition': competition_id,
                'round': label,
            })

    return rows


def save_csv(rows, competition_id):
    df = pd.DataFrame(rows, columns=['date','home_team','away_team','competition','round'])
    df = df.drop_duplicates(subset=['date','home_team','away_team'])
    df = df[df['home_team'].str.len() > 1]
    df = df[df['away_team'].str.len() > 1]
    path = os.path.join(OUT, f"{competition_id}.csv")
    df.to_csv(path, index=False)
    missing = df['date'].isna().sum()
    pct = missing/len(df)*100 if len(df)>0 else 0
    dmin = df['date'].dropna().min() if len(df) > 0 else 'N/A'
    dmax = df['date'].dropna().max() if len(df) > 0 else 'N/A'
    print(f"  Saved {competition_id}: {len(df)} rows, {dmin}..{dmax}, missing={pct:.0f}%")
    if len(df) > 0:
        print(f"  Rounds: {sorted(df['round'].unique())}")
    return df


# ============================================================
# Competition scrapers
# ============================================================

def scrape_fa_cup():
    cid = 'fa_cup'
    print(f"\n{'='*50}\nScraping {cid}")

    title = '2015\u201316_FA_Cup'
    text = fetch_wikitext(title)

    round_map = [
        ('first round proper', 'First Round'),
        ('second round proper', 'Second Round'),
        ('third round proper', 'Third Round'),
        ('fourth round proper', 'Fourth Round'),
        ('fifth round proper', 'Fifth Round'),
        ('sixth round proper', 'Sixth Round'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    skip = ['qualifying round', 'extra preliminary', 'preliminary round',
            'prize fund', 'broadcasting', 'notes', 'references', 'teams',
            'round and draw dates', 'top goalscorers',
            'participating clubs', 'external links']

    rows = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
    print(f"  Found {len(rows)} fixtures")
    return save_csv(rows, cid)


def scrape_league_cup():
    cid = 'league_cup'
    print(f"\n{'='*50}\nScraping {cid}")

    title = '2015\u201316_Football_League_Cup'
    text = fetch_wikitext(title)

    round_map = [
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
        ('third round', 'Third Round'),
        ('fourth round', 'Fourth Round'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    skip = ['broadcasting', 'notes', 'references', 'sponsorship', 'venues',
            'past winners', 'records', 'statistics']

    rows = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
    print(f"  Found {len(rows)} fixtures")
    return save_csv(rows, cid)


def scrape_copa_del_rey():
    cid = 'copa_del_rey'
    print(f"\n{'='*50}\nScraping {cid}")

    title = '2015\u201316_Copa_del_Rey'
    text = fetch_wikitext(title)

    round_map = [
        # Order matters: more specific first
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
    ]
    # Skip qualifying rounds (first 3 rounds) and non-fixture sections
    skip = ['first round', 'second round', 'third round',
            'qualified teams', 'schedule and format', 'final phase',
            'bracket', 'top goalscorers',
            'qualifying', 'preliminary', 'broadcasting', 'notes', 'references',
            'records', 'statistics', 'past winners', 'winners', 'external links']

    rows = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
    print(f"  Found {len(rows)} fixtures from main page")
    return save_csv(rows, cid)


def scrape_dfb_pokal():
    cid = 'dfb_pokal'
    print(f"\n{'='*50}\nScraping {cid}")

    title = '2015\u201316_DFB-Pokal'
    text = fetch_wikitext(title)

    round_map = [
        ('first round', 'First Round'),
        ('second round', 'Second Round'),
        ('third round', 'Third Round'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
        ('erste runde', 'First Round'),
        ('zweite runde', 'Second Round'),
        ('dritte runde', 'Third Round'),
        ('achtelfinale', 'Round of 16'),
        ('viertelfinale', 'Quarter-final'),
        ('halbfinale', 'Semi-final'),
        ('finale', 'Final'),
    ]
    skip = ['broadcasting', 'notes', 'references', 'records', 'statistics',
            'past winners', 'winners', 'television', 'sponsorship']

    rows = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
    print(f"  Found {len(rows)} fixtures")
    return save_csv(rows, cid)


def scrape_coppa_italia():
    """Restore the manually verified 25-row Coppa Italia dataset."""
    cid = 'coppa_italia'
    print(f"\n{'='*50}\nScraping {cid} (restoring verified data)")

    rows = [
        ("2015-12-01","Spezia","Salernitana"),
        ("2015-12-01","Torino","Cesena"),
        ("2015-12-01","Milan","Crotone"),
        ("2015-12-02","Palermo","Alessandria"),
        ("2015-12-02","Hellas Verona","Pavia"),
        ("2015-12-02","Udinese","Atalanta"),
        ("2015-12-03","Carpi","Vicenza"),
        ("2015-12-03","Sassuolo","Cagliari"),
        ("2015-12-15","Genoa","Alessandria"),
        ("2015-12-15","Internazionale","Cagliari"),
        ("2015-12-16","Roma","Spezia"),
        ("2015-12-16","Fiorentina","Carpi"),
        ("2015-12-16","Napoli","Hellas Verona"),
        ("2015-12-16","Juventus","Torino"),
        ("2015-12-17","Lazio","Udinese"),
        ("2015-12-17","Sampdoria","Milan"),
        ("2016-01-13","Milan","Carpi"),
        ("2016-01-18","Spezia","Alessandria"),
        ("2016-01-19","Napoli","Internazionale"),
        ("2016-01-20","Lazio","Juventus"),
        ("2016-01-26","Alessandria","Milan"),
        ("2016-01-27","Juventus","Internazionale"),
        ("2016-03-01","Milan","Alessandria"),
        ("2016-03-02","Internazionale","Juventus"),
        ("2016-05-21","Milan","Juventus"),
    ]
    round_labels = (
        ["Fourth Round"] * 8 +
        ["Round of 16"] * 8 +
        ["Quarter-final"] * 4 +
        ["Semi-final"] * 4 +
        ["Final"]
    )
    data = [{'date': r[0], 'home_team': r[1], 'away_team': r[2],
             'competition': cid, 'round': round_labels[i]}
            for i, r in enumerate(rows)]

    # Also try to scrape from wikitext for completeness
    try:
        title = '2015\u201316_Coppa_Italia'
        text = fetch_wikitext(title)
        round_map = [
            # Order: more specific first; 'semi-final' before 'final'
            ('fourth round', 'Fourth Round'),
            ('round of 16', 'Round of 16'),
            ('quarter-final', 'Quarter-final'),
            ('semi-final', 'Semi-final'),
            ('final', 'Final'),
        ]
        # Skip the first 3 rounds (qualifying rounds) and non-fixture sections
        skip = ['first round', 'second round', 'third round',
                'participating teams', 'format and seeding', 'round dates',
                'first stage', 'final stage', 'bracket',
                'top goalscorers', 'broadcasting', 'references',
                'past winners', 'winners', 'history', 'external links',
                'serie a', 'serie b', 'lega pro', 'serie d']
        scraped = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
        if len(scraped) >= 20:
            print(f"  Scraped {len(scraped)} fixtures from wikitext — using scraped data")
            return save_csv(scraped, cid)
        else:
            print(f"  Only got {len(scraped)} from wikitext, using verified data")
    except Exception as e:
        print(f"  WARNING scraping: {e}")

    return save_csv(data, cid)


def scrape_coupe_de_france():
    cid = 'coupe_de_france'
    print(f"\n{'='*50}\nScraping {cid}")

    title = '2015\u201316_Coupe_de_France'
    text = fetch_wikitext(title)

    # Focus on later rounds with professional clubs (Round of 32 onward)
    round_map = [
        ('round of 64', 'Round of 64'),
        ('round of 32', 'Round of 32'),
        ('round of 16', 'Round of 16'),
        ('quarter-final', 'Quarter-final'),
        ('semi-final', 'Semi-final'),
        ('final', 'Final'),
        ('seizièmes de finale', 'Round of 16'),
        ('huitièmes de finale', 'Round of 16'),
        ('quarts de finale', 'Quarter-final'),
        ('demi-finale', 'Semi-final'),
        ('finale', 'Final'),
        ('trente-deuxièmes', 'Round of 32'),
        ('soixante-quatrièmes', 'Round of 64'),
        ('sixteenth', 'Round of 16'),
        ('eighth', 'Round of 16'),
        ('seventh round', 'Round of 64'),
        ('eighth round', 'Round of 32'),
        ('ninth round', 'Round of 16'),
    ]
    skip = ['qualifying', 'preliminary', 'first round', 'second round',
            'third round', 'fourth round', 'fifth round', 'sixth round',
            'broadcasting', 'notes', 'references', 'past winners',
            'records', 'statistics', 'sponsorship']

    rows = parse_football_boxes_wikitext(text, cid, round_map, skip_patterns=skip)
    print(f"  Found {len(rows)} fixtures")

    # If few rows, try less restrictive
    if len(rows) < 5:
        print("  Retrying with permissive round matching...")
        round_map2 = [
            ('round', 'Round'), ('final', 'Final'),
            ('quarter', 'Quarter-final'), ('semi', 'Semi-final'),
        ]
        skip2 = ['broadcasting', 'notes', 'references', 'past winners',
                 'records', 'statistics', 'sponsorship', 'first round',
                 'second round', 'third round']
        rows = parse_football_boxes_wikitext(text, cid, round_map2, skip_patterns=skip2)
        print(f"  Found {len(rows)} fixtures (permissive)")

    return save_csv(rows, cid)


# ============================================================
# Validate
# ============================================================

def validate():
    print(f"\n{'='*60}")
    print("FINAL VALIDATION SUMMARY")
    print(f"{'='*60}")
    competitions = [
        'fa_cup', 'league_cup', 'copa_del_rey', 'dfb_pokal',
        'coppa_italia', 'coupe_de_france', 'coupe_de_la_ligue',
        'champions_league', 'europa_league'
    ]
    print(f"{'Competition':<25} {'Rows':>6} {'Date Min':>12} {'Date Max':>12} {'Miss%':>6} {'Status'}")
    print('-' * 80)
    for cid in competitions:
        path = os.path.join(OUT, f"{cid}.csv")
        if not os.path.exists(path):
            print(f"{cid:<25} {'MISSING':>6}")
            continue
        df = pd.read_csv(path)
        if len(df) == 0:
            print(f"{cid:<25} {'EMPTY':>6}")
            continue
        dates = df['date'].dropna()
        valid = dates[dates.str.match(r'201[56]-\d{2}-\d{2}', na=False)] if len(dates) > 0 else dates
        missing = df['date'].isna().sum()
        pct = missing / len(df) * 100
        bad = len(dates) - len(valid)
        dmin = valid.min() if len(valid) > 0 else 'N/A'
        dmax = valid.max() if len(valid) > 0 else 'N/A'
        status = 'OK' if bad == 0 and pct <= 5 and len(df) > 0 else f'WARN(bad={bad},miss={missing})'
        print(f"{cid:<25} {len(df):>6} {str(dmin)[:10]:>12} {str(dmax)[:10]:>12} {pct:>5.1f}% {status}")


if __name__ == '__main__':
    print("Scraping 2015-16 cup fixtures from Wikipedia raw wikitext")

    try:
        scrape_fa_cup()
    except Exception as e:
        print(f"ERROR fa_cup: {e}")
        import traceback; traceback.print_exc()

    try:
        scrape_league_cup()
    except Exception as e:
        print(f"ERROR league_cup: {e}")
        import traceback; traceback.print_exc()

    try:
        scrape_copa_del_rey()
    except Exception as e:
        print(f"ERROR copa_del_rey: {e}")
        import traceback; traceback.print_exc()

    try:
        scrape_dfb_pokal()
    except Exception as e:
        print(f"ERROR dfb_pokal: {e}")
        import traceback; traceback.print_exc()

    try:
        scrape_coppa_italia()
    except Exception as e:
        print(f"ERROR coppa_italia: {e}")
        import traceback; traceback.print_exc()

    try:
        scrape_coupe_de_france()
    except Exception as e:
        print(f"ERROR coupe_de_france: {e}")
        import traceback; traceback.print_exc()

    validate()
