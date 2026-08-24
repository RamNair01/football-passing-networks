import requests, re, pandas as pd, os, time

H = {'User-Agent': 'Mozilla/5.0 research'}
RAW = os.path.dirname(os.path.abspath(__file__))

MONTH_MAP = {
    'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,
    'july':7,'august':8,'september':9,'october':10,'november':11,'december':12
}

def get_wikitext(title):
    time.sleep(0.35)
    r = requests.get('https://en.wikipedia.org/w/index.php',
        params={'title': title, 'action': 'raw'}, headers=H, timeout=30)
    r.raise_for_status()
    return r.text

def parse_date(s):
    if not s: return None
    m = re.search(r'\{\{\s*[Ss]tart\s*date[^|]*\|(\d{4})\|(\d{1,2})\|(\d{1,2})', s)
    if m: return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m = re.search(r'(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', s)
    if m and m.group(2).lower() in MONTH_MAP:
        return f"{m.group(3)}-{MONTH_MAP[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    return None

def clean(s):
    if not s: return ''
    s = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r'\1', s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r'\1', s)
    s = s.replace("'''", '').replace("''", '')
    s = re.sub(r"\s*\(\w+\)\s*$", '', s.strip())
    s = re.sub(r'\[.*?\]', '', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip()

def extract_boxes(section_text, round_name):
    rows = []
    pattern = re.compile(r'\{\{[Ff]ootball\s*[Bb]ox', re.IGNORECASE)
    i = 0
    last_date = None
    while i < len(section_text):
        m = pattern.search(section_text, i)
        if not m:
            break
        t_start = m.start()
        depth = 0; j = t_start; t_end = None
        while j < len(section_text):
            if section_text[j:j+2] == '{{':
                depth += 1; j += 2
            elif section_text[j:j+2] == '}}':
                depth -= 1; j += 2
                if depth == 0:
                    t_end = j
                    break
            else:
                j += 1
        if not t_end:
            i = t_start + 2
            continue
        tmpl = section_text[t_start:t_end]
        params = {}
        inner = tmpl[2:-2]
        parts = []; d2 = 0; sq = 0; cur = ''
        for ch in inner:
            if ch == '{': d2 += 1
            elif ch == '}': d2 -= 1
            elif ch == '[': sq += 1
            elif ch == ']': sq -= 1
            if ch == '|' and d2 == 0 and sq == 0:
                parts.append(cur); cur = ''
            else:
                cur += ch
        parts.append(cur)
        for p in parts[1:]:
            if '=' in p:
                k, v = p.split('=', 1)
                params[k.strip().lower()] = v.strip()
        d = parse_date(params.get('date', ''))
        if d:
            last_date = d
        else:
            d = last_date
        home = clean(params.get('team1', ''))
        away = clean(params.get('team2', ''))
        if home and away and len(home) > 1 and len(away) > 1:
            rows.append({'date': d, 'home_team': home, 'away_team': away,
                         'competition': 'coppa_italia', 'round': round_name})
        i = t_end
    return rows

text = get_wikitext('2015\u201316_Coppa_Italia')

sections = [
    ('First Round',  '===First round===',  '===Second round==='),
    ('Second Round', '===Second round===', '===Third round==='),
    ('Third Round',  '===Third round===',  '===Fourth round==='),
]

all_rows = []
for rname, start, end in sections:
    s_idx = text.find(start)
    e_idx = text.find(end)
    if s_idx < 0:
        print(f"WARNING: '{start}' not found")
        continue
    section = text[s_idx:e_idx] if e_idx > s_idx else text[s_idx:]
    rows = extract_boxes(section, rname)
    dates = [r['date'] for r in rows if r['date']]
    rng = (min(dates) + ' to ' + max(dates)) if dates else 'no dates'
    print(f"{rname}: {len(rows)} fixtures  {rng}")
    all_rows.extend(rows)

df_existing = pd.read_csv(os.path.join(RAW, 'coppa_italia.csv'))
df_new = pd.DataFrame(all_rows, columns=['date','home_team','away_team','competition','round'])
df_combined = pd.concat([df_new, df_existing], ignore_index=True)
df_combined = df_combined.drop_duplicates(subset=['date','home_team','away_team'])
df_combined.to_csv(os.path.join(RAW, 'coppa_italia.csv'), index=False)
print(f"\nTotal: {len(df_combined)} rows")
print(f"Rounds: {sorted(df_combined['round'].unique())}")
print(f"Date range: {df_combined['date'].dropna().min()} to {df_combined['date'].dropna().max()}")
