"""
Replace team names in all fixture CSVs so they match the keys in
data/team_elo_name_mapping.json.

Mapping built manually by matching Wikipedia/display names → JSON keys.
Any team not in the mapping is left unchanged.
"""

import pandas as pd, os, glob

RAW = os.path.dirname(os.path.abspath(__file__))

# -----------------------------------------------------------------
# Mapping: CSV name → JSON key
# Order within a group doesn't matter; more-specific entries first
# where there could be ambiguity.
# -----------------------------------------------------------------
NAME_MAP = {

    # ── Premier League ────────────────────────────────────────────
    "Arsenal F.C.":              "Arsenal",
    "Aston Villa F.C.":         "Aston Villa",
    "Chelsea F.C.":             "Chelsea",
    "Crystal Palace F.C.":      "Crystal Palace",
    "Everton F.C.":             "Everton",
    "Leicester City F.C.":      "Leicester City",
    "Liverpool F.C.":           "Liverpool",
    "Manchester City F.C.":     "Manchester City",
    "Manchester United F.C.":   "Manchester United",
    "Newcastle United F.C.":    "Newcastle United",
    "Norwich City F.C.":        "Norwich City",
    "Southampton F.C.":         "Southampton",
    "Stoke City F.C.":          "Stoke City",
    "Sunderland A.F.C.":        "Sunderland",
    "Swansea City A.F.C.":      "Swansea City",
    "Tottenham Hotspur F.C.":   "Tottenham Hotspur",
    "Tottenham Hotspur":        "Tottenham Hotspur",
    "Watford F.C.":             "Watford",
    "West Bromwich Albion F.C.":"West Bromwich Albion",
    "West Ham United F.C.":     "West Ham United",
    # short/alternative forms
    "Liverpool":                "Liverpool",
    "Chelsea":                  "Chelsea",
    "Arsenal":                  "Arsenal",
    "Manchester City":          "Manchester City",
    "Manchester United":        "Manchester United",
    "Crystal Palace":           "Crystal Palace",

    # ── Bundesliga ────────────────────────────────────────────────
    "FC Bayern Munich":         "Bayern Munich",
    "Bayern Munich":            "Bayern Munich",
    "Bayer 04 Leverkusen":      "Bayer Leverkusen",
    "Bayer Leverkusen":         "Bayer Leverkusen",
    "Borussia Dortmund":        "Borussia Dortmund",
    "Borussia Mönchengladbach": "Borussia Mönchengladbach",
    "SV Darmstadt 98":          "Darmstadt 98",
    "Darmstadt 98":             "Darmstadt 98",
    "Eintracht Frankfurt":      "Eintracht Frankfurt",
    "1. FC Köln":               "FC Köln",
    "FC Schalke 04":            "Schalke 04",
    "Schalke 04":               "Schalke 04",
    "TSG 1899 Hoffenheim":      "Hoffenheim",
    "Hoffenheim":               "Hoffenheim",
    "FC Ingolstadt 04":         "Ingolstadt",
    "Ingolstadt":               "Ingolstadt",
    "Hertha BSC":               "Hertha Berlin",
    "SV Werder Bremen":         "Werder Bremen",
    "Werder Bremen":            "Werder Bremen",
    "VfL Wolfsburg":            "Wolfsburg",
    "Wolfsburg":                "Wolfsburg",
    "FC Augsburg":              "Augsburg",
    "Augsburg":                 "Augsburg",
    "Hamburger SV":             "Hamburger SV",
    "Hannover 96":              "Hannover 96",
    "FSV Mainz 05":             "FSV Mainz 05",
    "VfB Stuttgart":            "VfB Stuttgart",

    # ── La Liga ───────────────────────────────────────────────────
    "Athletic Bilbao":          "Athletic Club",
    "FC Barcelona":             "Barcelona",
    "Barcelona":                "Barcelona",
    "Atlético Madrid":          "Atlético Madrid",
    "RC Celta de Vigo":         "Celta Vigo",
    "Celta Vigo":               "Celta Vigo",
    "SD Eibar":                 "Eibar",
    "Eibar":                    "Eibar",
    "RCD Espanyol":             "Espanyol",
    "Espanyol":                 "Espanyol",
    "Getafe CF":                "Getafe",
    "Getafe":                   "Getafe",
    "Granada CF":               "Granada",
    "Granada":                  "Granada",
    "UD Las Palmas":            "Las Palmas",
    "Las Palmas":               "Las Palmas",
    "Levante UD":               "Levante UD",
    "Málaga CF":                "Málaga",
    "Málaga":                   "Málaga",
    "Deportivo de La Coruña":   "RC Deportivo La Coruña",
    "RC Deportivo La Coruña":   "RC Deportivo La Coruña",
    "Rayo Vallecano":           "Rayo Vallecano",
    "Real Betis":               "Real Betis",
    "Real Madrid CF":           "Real Madrid",
    "Real Madrid":              "Real Madrid",
    "Real Sociedad":            "Real Sociedad",
    "Sevilla FC":               "Sevilla",
    "Sevilla":                  "Sevilla",
    "Sporting de Gijón":        "Sporting Gijón",
    "Valencia CF":              "Valencia",
    "Valencia":                 "Valencia",
    "Villarreal CF":            "Villarreal",
    "Villarreal":               "Villarreal",

    # ── Ligue 1 ───────────────────────────────────────────────────
    "AS Monaco FC":             "AS Monaco",
    "Monaco":                   "AS Monaco",
    "Angers SCO":               "Angers",
    "SC Bastia":                "Bastia",
    "FC Girondins de Bordeaux": "Bordeaux",
    "Bordeaux":                 "Bordeaux",
    "Stade Malherbe Caen":      "Caen",
    "SM Caen":                  "Caen",
    "GFC Ajaccio":              "Gazélec Ajaccio",
    "Gazélec Ajaccio":          "Gazélec Ajaccio",
    "En Avant Guingamp":        "Guingamp",
    "EA Guingamp":              "Guingamp",
    "Lille OSC":                "Lille",
    "Lille":                    "Lille",
    "FC Lorient":               "Lorient",
    "Lorient":                  "Lorient",
    "Olympique Lyonnais":       "Lyon",
    "Lyon":                     "Lyon",
    "Olympique de Marseille":   "Marseille",
    "Marseille":                "Marseille",
    "Montpellier HSC":          "Montpellier",
    "FC Nantes":                "Nantes",
    "Nantes":                   "Nantes",
    "OGC Nice":                 "OGC Nice",
    "Paris Saint-Germain F.C.": "Paris Saint-Germain",
    "Paris Saint-Germain":      "Paris Saint-Germain",
    "Stade Rennais F.C.":       "Rennes",
    "AS Saint-Étienne":         "Saint-Étienne",
    "Saint-Étienne":            "Saint-Étienne",
    "Stade de Reims":           "Stade de Reims",
    "Toulouse FC":              "Toulouse",
    "Toulouse":                 "Toulouse",
    "ES Troyes AC":             "Troyes",
    "Troyes AC":                "Troyes",

    # ── Serie A ───────────────────────────────────────────────────
    "A.C. Milan":               "AC Milan",
    "Milan":                    "AC Milan",
    "A.S. Roma":                "AS Roma",
    "Roma":                     "AS Roma",
    "Atalanta B.C.":            "Atalanta",
    "Atalanta":                 "Atalanta",
    "Carpi F.C. 1909":          "Carpi",
    "Carpi":                    "Carpi",
    "ACF Fiorentina":           "Fiorentina",
    "Fiorentina":               "Fiorentina",
    "Genoa C.F.C.":             "Genoa",
    "Genoa":                    "Genoa",
    "Hellas Verona F.C.":       "Hellas Verona",
    "Hellas Verona":            "Hellas Verona",
    "Inter Milan":              "Inter Milan",
    "Juventus FC":              "Juventus",
    "Juventus":                 "Juventus",
    "S.S. Lazio":               "Lazio",
    "Lazio":                    "Lazio",
    "S.S.C. Napoli":            "Napoli",
    "Napoli":                   "Napoli",
    "U.S. Città di Palermo":    "Palermo",
    "Palermo":                  "Palermo",
    "U.C. Sampdoria":           "Sampdoria",
    "Sampdoria":                "Sampdoria",
    "U.S. Sassuolo Calcio":     "Sassuolo",
    "Sassuolo":                 "Sassuolo",
    "Torino F.C.":              "Torino",
    "Torino":                   "Torino",
    "Udinese Calcio":           "Udinese",
    "Udinese":                  "Udinese",
    "Bologna":                  "Bologna",
    "Chievo":                   "Chievo",
    "Empoli":                   "Empoli",
    "Frosinone":                "Frosinone",
}

# -----------------------------------------------------------------
# Apply to all CSVs
# -----------------------------------------------------------------
csv_files = sorted(glob.glob(os.path.join(RAW, "*.csv")))
for path in csv_files:
    df = pd.read_csv(path)
    if "home_team" not in df.columns:
        continue

    before_home = df["home_team"].copy()
    before_away = df["away_team"].copy()

    df["home_team"] = df["home_team"].map(lambda x: NAME_MAP.get(x, x))
    df["away_team"] = df["away_team"].map(lambda x: NAME_MAP.get(x, x))

    changed = ((df["home_team"] != before_home) | (df["away_team"] != before_away)).sum()
    df.to_csv(path, index=False)

    fname = os.path.basename(path)
    print(f"{fname:<40} {changed:>4} cells renamed")

    # Print what changed (for review)
    mask = (df["home_team"] != before_home) | (df["away_team"] != before_away)
    for _, row in df[mask].iterrows():
        oh = before_home[row.name]
        oa = before_away[row.name]
        nh = row["home_team"]
        na = row["away_team"]
        changes = []
        if oh != nh: changes.append(f"  home: {oh!r} → {nh!r}")
        if oa != na: changes.append(f"  away: {oa!r} → {na!r}")
        for c in changes:
            print(c)
