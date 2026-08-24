"""
Build the 2015-16 DFB-Pokal fixture CSV from scraped Wikipedia data.
Run: python build_dfb_pokal.py
Output: dfb_pokal.csv (same directory)
"""

import pandas as pd
import os

# ---------------------------------------------------------------------------
# All fixture data scraped from:
# https://en.wikipedia.org/wiki/2015%E2%80%9316_DFB-Pokal
# ---------------------------------------------------------------------------

fixtures = [
    # -----------------------------------------------------------------------
    # FIRST ROUND  (7-10 August 2015)
    # -----------------------------------------------------------------------
    ("2015-08-07", "TuS Erndtebrück",        "Darmstadt 98",             "First Round"),
    ("2015-08-07", "BFC Dynamo",              "FSV Frankfurt",             "First Round"),
    ("2015-08-07", "SV Elversberg",           "FC Augsburg",               "First Round"),
    ("2015-08-08", "Viktoria Köln",           "Union Berlin",              "First Round"),
    ("2015-08-08", "SV Meppen",               "1. FC Köln",                "First Round"),
    ("2015-08-08", "Hallescher FC",           "Eintracht Braunschweig",    "First Round"),
    ("2015-08-08", "Stuttgarter Kickers",     "VfL Wolfsburg",             "First Round"),
    ("2015-08-08", "Sportfreunde Lotte",      "Bayer Leverkusen",          "First Round"),
    ("2015-08-08", "MSV Duisburg",            "Schalke 04",                "First Round"),
    ("2015-08-08", "Würzburger Kickers",      "Werder Bremen",             "First Round"),
    ("2015-08-08", "Erzgebirge Aue",          "Greuther Fürth",            "First Round"),
    ("2015-08-08", "Bremer SV",               "Eintracht Frankfurt",       "First Round"),
    ("2015-08-08", "1860 Munich",             "TSG Hoffenheim",            "First Round"),
    ("2015-08-08", "SSV Reutlingen",          "Karlsruher SC",             "First Round"),
    ("2015-08-08", "Holstein Kiel",           "VfB Stuttgart",             "First Round"),
    ("2015-08-09", "Carl Zeiss Jena",         "Hamburger SV",              "First Round"),
    ("2015-08-09", "Bahlinger SC",            "SV Sandhausen",             "First Round"),
    ("2015-08-09", "HSV Barmbek-Uhlenhorst",  "SC Freiburg",               "First Round"),
    ("2015-08-09", "FSV Salmrohr",            "VfL Bochum",                "First Round"),
    ("2015-08-09", "Chemnitzer FC",           "Borussia Dortmund",         "First Round"),
    ("2015-08-09", "VfB Lübeck",              "SC Paderborn",              "First Round"),
    ("2015-08-09", "Rot-Weiss Essen",         "Fortuna Düsseldorf",        "First Round"),
    ("2015-08-09", "FK Pirmasens",            "1. FC Heidenheim",          "First Round"),
    ("2015-08-09", "SpVgg Unterhaching",      "FC Ingolstadt",             "First Round"),
    ("2015-08-09", "FC Nöttingen",            "Bayern Munich",             "First Round"),
    ("2015-08-09", "Hansa Rostock",           "1. FC Kaiserslautern",      "First Round"),
    ("2015-08-09", "Hessen Kassel",           "Hannover 96",               "First Round"),
    ("2015-08-09", "Energie Cottbus",         "Mainz 05",                  "First Round"),
    ("2015-08-10", "Arminia Bielefeld",       "Hertha BSC",                "First Round"),
    ("2015-08-10", "VfL Osnabrück",           "RB Leipzig",                "First Round"),
    ("2015-08-10", "VfR Aalen",               "1. FC Nürnberg",            "First Round"),
    ("2015-08-10", "FC St. Pauli",            "Borussia Mönchengladbach",  "First Round"),

    # -----------------------------------------------------------------------
    # SECOND ROUND  (27-28 October 2015)
    # -----------------------------------------------------------------------
    ("2015-10-27", "Erzgebirge Aue",          "Eintracht Frankfurt",       "Second Round"),
    ("2015-10-27", "FSV Frankfurt",            "Hertha BSC",                "Second Round"),
    ("2015-10-27", "Mainz 05",                "1860 Munich",               "Second Round"),
    ("2015-10-27", "1. FC Nürnberg",          "Fortuna Düsseldorf",        "Second Round"),
    ("2015-10-27", "SpVgg Unterhaching",      "RB Leipzig",                "Second Round"),
    ("2015-10-27", "Darmstadt 98",            "Hannover 96",               "Second Round"),
    ("2015-10-27", "VfL Bochum",              "1. FC Kaiserslautern",      "Second Round"),
    ("2015-10-27", "VfL Wolfsburg",           "Bayern Munich",             "Second Round"),
    ("2015-10-28", "Viktoria Köln",           "Bayer Leverkusen",          "Second Round"),
    ("2015-10-28", "SV Sandhausen",           "1. FC Heidenheim",          "Second Round"),
    ("2015-10-28", "Borussia Dortmund",       "SC Paderborn",              "Second Round"),
    ("2015-10-28", "SC Freiburg",             "FC Augsburg",               "Second Round"),
    ("2015-10-28", "Carl Zeiss Jena",         "VfB Stuttgart",             "Second Round"),
    ("2015-10-28", "SSV Reutlingen",          "Eintracht Braunschweig",    "Second Round"),
    ("2015-10-28", "Schalke 04",              "Borussia Mönchengladbach",  "Second Round"),
    ("2015-10-28", "Werder Bremen",           "1. FC Köln",                "Second Round"),

    # -----------------------------------------------------------------------
    # ROUND OF 16  (15-16 December 2015)
    # -----------------------------------------------------------------------
    ("2015-12-15", "SpVgg Unterhaching",      "Bayer Leverkusen",          "Round of 16"),
    ("2015-12-15", "Borussia Mönchengladbach","Werder Bremen",             "Round of 16"),
    ("2015-12-15", "Erzgebirge Aue",          "1. FC Heidenheim",          "Round of 16"),
    ("2015-12-15", "Bayern Munich",           "Darmstadt 98",              "Round of 16"),
    ("2015-12-16", "1. FC Nürnberg",          "Hertha BSC",                "Round of 16"),
    ("2015-12-16", "VfB Stuttgart",           "Eintracht Braunschweig",    "Round of 16"),
    ("2015-12-16", "FC Augsburg",             "Borussia Dortmund",         "Round of 16"),
    ("2015-12-16", "1860 Munich",             "VfL Bochum",                "Round of 16"),

    # -----------------------------------------------------------------------
    # QUARTER-FINALS  (9-10 February 2016)
    # -----------------------------------------------------------------------
    ("2016-02-09", "Bayer Leverkusen",        "Werder Bremen",             "Quarter-finals"),
    ("2016-02-09", "VfB Stuttgart",           "Borussia Dortmund",         "Quarter-finals"),
    ("2016-02-10", "1. FC Heidenheim",        "Hertha BSC",                "Quarter-finals"),
    ("2016-02-10", "VfL Bochum",              "Bayern Munich",             "Quarter-finals"),

    # -----------------------------------------------------------------------
    # SEMI-FINALS  (19-20 April 2016)
    # -----------------------------------------------------------------------
    ("2016-04-19", "Bayern Munich",           "Werder Bremen",             "Semi-finals"),
    ("2016-04-20", "Hertha BSC",              "Borussia Dortmund",         "Semi-finals"),

    # -----------------------------------------------------------------------
    # FINAL  (21 May 2016)
    # -----------------------------------------------------------------------
    ("2016-05-21", "Bayern Munich",           "Borussia Dortmund",         "Final"),
]

# ---------------------------------------------------------------------------
# Build DataFrame
# ---------------------------------------------------------------------------
df = pd.DataFrame(fixtures, columns=["date", "home_team", "away_team", "round"])
df["competition"] = "dfb_pokal"

# Reorder columns to match specification
df = df[["date", "home_team", "away_team", "competition", "round"]]

# ---------------------------------------------------------------------------
# Save
# ---------------------------------------------------------------------------
out_dir = os.path.dirname(os.path.abspath(__file__))
out_path = os.path.join(out_dir, "dfb_pokal.csv")
df.to_csv(out_path, index=False)

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
print(f"Saved: {out_path}")
print(f"Total rows : {len(df)}")
print(f"Date range : {df['date'].min()} → {df['date'].max()}")
print(f"\nRounds found:")
for rnd, cnt in df["round"].value_counts().reindex(
    ["First Round", "Second Round", "Round of 16",
     "Quarter-finals", "Semi-finals", "Final"]
).items():
    print(f"  {rnd:<25} {cnt} fixtures")
