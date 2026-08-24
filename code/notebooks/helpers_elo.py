
import pandas as pd
import numpy as np
import os

def get_elo_data(league: str, team_base_name: str, team_elo_name: str) -> None:
    league = league.lower().replace(" ", "_")

    os.makedirs(f"../data/elo/{league}", exist_ok=True)

    url = f"http://api.clubelo.com/{team_elo_name}"

    df = pd.read_csv(url)
    if len(df) == 0:
        print(f"Warning: No data found for {team_base_name}")
        print(f"SKIPPING {team_base_name}")
        return
    
    df_processed = process_elo_data(df)
    df_processed.to_csv(f"../data/elo/{league}/{team_elo_name}.csv", index=False)
    print(f"Saved: {team_base_name}")

def process_elo_data(elo_team_data: pd.DataFrame) -> pd.DataFrame:
    elo_team_data['From'] = pd.to_datetime(elo_team_data['From'])
    elo_team_data['To'] = pd.to_datetime(elo_team_data['To'])

    season_2015_16 = elo_team_data[
        (elo_team_data['From'] >= '2015-08-01') & 
        (elo_team_data['To'] <= '2016-06-01')
    ]
    
    return season_2015_16
