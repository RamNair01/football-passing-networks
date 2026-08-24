import pandas as pd
import numpy as np
import requests
import networkx as nx
import matplotlib.pyplot as plt

SB_COMMIT = "b878744"  

BASE_URL_COMPETITIONS = (
    f"https://raw.githubusercontent.com/statsbomb/open-data/{SB_COMMIT}/data"
)

# ---------------------------------------------------------------------------
# Data fetching
# ---------------------------------------------------------------------------

def get_competition_data() -> pd.DataFrame:
    """Get competition data from the StatsBomb open-data repository."""
    response = requests.get(f"{BASE_URL_COMPETITIONS}/competitions.json").json()
    return pd.DataFrame(response)


def get_match_data(competition_id: int, season_id: int) -> pd.DataFrame:
    """Fetch match metadata for a given competition and season."""
    response = requests.get(
        f"{BASE_URL_COMPETITIONS}/matches/{competition_id}/{season_id}.json"
    ).json()
    return pd.DataFrame(response)


def get_team_data(matches: pd.DataFrame) -> pd.DataFrame:
    """Extract flat team columns from the nested matches DataFrame."""
    df = matches.copy()
    df["home_team_name"] = df["home_team"].apply(lambda x: x["home_team_name"])
    df["away_team_name"] = df["away_team"].apply(lambda x: x["away_team_name"])
    df["home_team_id"]   = df["home_team"].apply(lambda x: x["home_team_id"])
    df["away_team_id"]   = df["away_team"].apply(lambda x: x["away_team_id"])
    df["home_manager"]   = df["home_team"].apply(
        lambda x: x["managers"][0]["name"]
        if isinstance(x, dict) and x.get("managers")
        else None
    )
    df["away_manager"]   = df["away_team"].apply(
        lambda x: x["managers"][0]["name"]
        if isinstance(x, dict) and x.get("managers")
        else None
    )
    return df


def get_events_from_match(match_id: int) -> pd.DataFrame:
    """Download raw event data for a single match."""
    url = f"{BASE_URL_COMPETITIONS}/events/{match_id}.json"
    return pd.DataFrame(requests.get(url).json())


# ---------------------------------------------------------------------------
# Preprocessing functions
# ---------------------------------------------------------------------------

def preprocess_events(events: pd.DataFrame) -> pd.DataFrame:
    """
    Flatten the most-used nested columns so every helper function can filter
    with simple equality checks rather than per-row lambdas.

    Added columns
    -------------
    team_name             : str  - team that owns the event
    event_type            : str  - e.g. 'Pass', 'Shot', 'Bad Behaviour'
    player_name           : str  - player who performed the event
    possession_team_name  : str  - team currently in possession
    """
    e = events.copy()
    e["team_name"] = e["team"].apply(
        lambda x: x["name"] if isinstance(x, dict) else None
    )
    e["event_type"] = e["type"].apply(
        lambda x: x["name"] if isinstance(x, dict) else None
    )
    e["player_name"] = e["player"].apply(
        lambda x: x.get("name") if isinstance(x, dict) else None
    )
    e["possession_team_name"] = e["possession_team"].apply(
        lambda x: x["name"] if isinstance(x, dict) else None
    )
    return e


# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

def extract_name(obj) -> str:
    """Extract a name string from a StatsBomb nested dict or plain value."""
    if isinstance(obj, dict):
        return obj.get("name", "Unknown")
    return str(obj) if obj is not None else "Unknown"


def is_home_team(home_team: str, team_name: str) -> bool:
    """Return True if team_name is the home side."""
    return home_team == team_name


# ---------------------------------------------------------------------------
# Substitution / injury helper functions
# ---------------------------------------------------------------------------

def half_sub_count(
    events: pd.DataFrame, team: str, period: int
) -> tuple[int, dict]:
    """
    Count substitutions for a team in a given period.

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed event DataFrame.
    team : str
        Team name.
    period : int
        1 = first half, 2 = second half.

    Returns
    -------
    (count, reason_counts) where reason_counts maps reason string to int.
    """
    half_subs = events[
        events["substitution"].notna()
        & (events["period"] == period)
        & (events["team_name"] == team)
    ]
    reasons = half_subs["substitution"].apply(lambda x: x["outcome"]["name"])
    return len(half_subs), reasons.value_counts().to_dict()

def get_team_injury(
    events: pd.DataFrame, team_of_interest: str, period: int
) -> int:
    """Return the number of injury substitutions for a team in a given period."""
    return int(
        events[
            (events["period"] == period)
            & events["substitution"].apply(
                lambda x: isinstance(x, dict) and x["outcome"]["name"] == "Injury"
            )
            & (events["team_name"] == team_of_interest)
        ].shape[0]
    )


# ---------------------------------------------------------------------------
# Red card exposure
# ---------------------------------------------------------------------------

def get_red_card_exposure(events: pd.DataFrame, team_of_interest: str, period: int | None = None, full_match: bool = False) -> int:

    """
    Compute signed red-card exposure for a team.

    By default, this counts only red cards that occur in the first half
    but measures exposure until the end of the match.

    Positive  -> opponent went down to 10 men
    Negative  -> team of interest went down to 10 men
    Zero      -> no relevant red cards

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed event DataFrame.
    team_of_interest : str
        Team for which red-card exposure is calculated.
    period : int, optional
        Period in which red cards are counted. Defaults to 1.
    full_match : bool, optional
        If True, counts red cards from the full match. For the baseline
        thesis specification, this should normally remain False.
    """
    
    if not full_match and period is None:
        raise ValueError("period must be provided when full_match=False")
    

    # We should calculate the red card exposure in the first half over the entirety of the match. 
    # The exposure lasts until the end of the match, not just until halftime. We only count the exposure for those that occur in the first half.
    if full_match:
        cards = events[events["event_type"] == "Bad Behaviour"].copy()
    else:
        cards = events[
            (events["event_type"] == "Bad Behaviour") &
            (events["period"] == period)
        ].copy()
    
    period_end = events.loc[events["period"] == 2, "minute"].max()

    if cards.empty or "bad_behaviour" not in cards.columns:
        return 0

    cards["card_type"] = cards["bad_behaviour"].apply(
        lambda x: x["card"]["name"] if isinstance(x, dict) else None
    )
    red_cards = cards[cards["card_type"].isin(["Red Card", "Second Yellow"])]

    is_team = red_cards["team_name"] == team_of_interest
    team_minutes = red_cards.loc[is_team, "minute"].values
    opp_minutes = red_cards.loc[~is_team, "minute"].values

    team_exposure = sum(period_end - m for m in team_minutes)
    opp_exposure = sum(period_end - m for m in opp_minutes)

    return int(opp_exposure - team_exposure)


# ---------------------------------------------------------------------------
# Functions for constructing and analyzing pass networks
# ---------------------------------------------------------------------------

def construct_pass_network(
    events: pd.DataFrame, team_name: str, second_half: bool = False,
    full_match: bool = False
) -> nx.DiGraph:
    """
    Build a directed weighted pass network for a team in one half.

    Uses groupby aggregation instead of iterrows for performance.
    Expects preprocessed events (team_name, event_type, player_name present).

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed StatsBomb event DataFrame.
    team_name : str
        Team to build the network for.
    second_half : bool
        If True, use period 2 events only.

    Returns
    -------
    nx.DiGraph
        Nodes = players; edges = successful passes; edge weight = pass count.
    """
    
    passes = events[
        (events["team_name"] == team_name)
        & (events["event_type"] == "Pass")
    ].copy()

    period = 2 if second_half else 1
    if not full_match:
        passes = passes[passes["period"] == period]

    passes["receiver"] = passes["pass"].apply(
        lambda x: x.get("recipient", {}).get("name") if isinstance(x, dict) else None
    )
    passes["is_successful"] = passes["pass"].apply(
        lambda x: x.get("outcome") is None if isinstance(x, dict) else False
    )

    successful = passes[
        passes["player_name"].notna()
        & passes["receiver"].notna()
        & passes["is_successful"]
        & (passes["player_name"] != passes["receiver"])
    ]

    G = nx.DiGraph()
    for (passer, receiver), weight in (
        successful.groupby(["player_name", "receiver"]).size().items()
    ):
        G.add_edge(passer, receiver, weight=int(weight))

    return G


def convert_graph_to_adjacency_matrix(pass_network: nx.DiGraph) -> pd.DataFrame:
    """Convert a pass network to a labelled adjacency matrix."""
    nodes = list(pass_network.nodes())
    return pd.DataFrame(
        nx.adjacency_matrix(pass_network, nodelist=nodes).toarray(),
        index=nodes,
        columns=nodes,
    )


def draw_graph(pass_network: nx.DiGraph, with_labels: bool = True) -> None:
    """Draw a pass network using the default NetworkX spring layout."""
    nx.draw(pass_network, with_labels=with_labels)
    plt.show()


# ---------------------------------------------------------------------------
# Meaures of centrality and network density
# ---------------------------------------------------------------------------

def calculate_centralities(pass_network: nx.DiGraph) -> dict:
    """
    Compute player-level Freeman centrality measures.

    Returns
    -------
    dict with keys 'degree', 'betweenness', 'closeness';
    each maps player name to score.
    """
    g = pass_network.copy()
    for u, v, d in g.edges(data=True):
        d["inv_weight"] = 1.0 / d["weight"] if d["weight"] > 0 else float("inf")

    return {
        "degree":      nx.degree_centrality(g),
        "betweenness": nx.betweenness_centrality(g, weight="inv_weight"),
        "closeness":   nx.closeness_centrality(g),
    }


def calculate_network_density(pass_network: nx.DiGraph) -> float:
    """Standard unweighted network density (Grund eq. 3 / Wasserman & Faust)."""
    return nx.density(pass_network)


# ---------------------------------------------------------------------------
# Possession based helper functions
# ---------------------------------------------------------------------------

def get_team_possession_minutes(
    events: pd.DataFrame, period: int = 1
) -> dict[str, float]:
    """
    Estimate possession time (minutes) for each team in a given period.

    Expects preprocessed events (possession_team_name column present).

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed StatsBomb event DataFrame.
    period : int
        1 = first half, 2 = second half.
    """
    e = events.copy()
    e.drop_duplicates(
        subset=["minute", "second", "possession", "possession_team_name"],
        inplace=True,
    )

    minute_cap = 45 if period == 1 else 90
    e = e[(e["period"] == period) & (e["minute"] < minute_cap)]

    e["total_seconds"] = e["minute"] * 60 + e["second"]
    e = e[e["total_seconds"] > 0]

    # Drop possession sequences with only a single event (no duration to compute)
    mask = e.groupby(["possession", "possession_team_name"])["total_seconds"].transform(
        lambda x: x > 1
    )
    e = e[mask]

    durations = (
        e.groupby(["possession", "possession_team_name"])["total_seconds"]
        .agg(start="min", end="max")
        .reset_index()
    )
    durations["duration"] = durations["end"] - durations["start"]

    return (
        durations.groupby("possession_team_name")["duration"].sum() / 60
    ).to_dict()


# ---------------------------------------------------------------------------
# Grund (2012) centralization measures
# ---------------------------------------------------------------------------

def calculate_grund_centrality_measures(
    pass_network: nx.DiGraph,
    possession_minutes: float
) -> dict[str, float]:
    """
    Graph-level weighted centralization measures from Grund (2012),
    plus weighted average clustering on the undirected pass graph.

    Returns:
        IT  : network intensity
        C_w : weight centralization
        C_I : in-strength centralization
        C_O : out-strength centralization
    """
    W = nx.to_numpy_array(pass_network, weight="weight", dtype=float)
    np.fill_diagonal(W, 0.0)

    N = W.shape[0]
    I = W.sum()

    if I == 0 or N < 2 or possession_minutes <= 0:
        return {
            "IT": 0.0,
            "C_w": 0.0,
            "C_I": 0.0,
            "C_O": 0.0,
        }

    # Grund measures
    IT = I / possession_minutes

    off_d = ~np.eye(N, dtype=bool)
    w_star = W[off_d].max()
    C_w = (w_star - W[off_d]).sum() / ((N**2 - N - 1) * I)

    in_s = W.sum(axis=0)
    C_I = (in_s.max() - in_s).sum() / ((N - 1) * I)

    out_s = W.sum(axis=1)
    C_O = (out_s.max() - out_s).sum() / ((N - 1) * I)

    return {
        "IT": float(IT),
        "C_w": float(C_w),
        "C_I": float(C_I),
        "C_O": float(C_O),
    }

# ---------------------------------------------------------------------------
# Shot / xG helpers functions
# ---------------------------------------------------------------------------

def get_shot_data(events: pd.DataFrame) -> pd.DataFrame:
    """
    Extract shot characteristics for xG analysis.

    Fully vectorized (no iterrows). Expects preprocessed events
    (team_name, player_name columns present).

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed StatsBomb event DataFrame.

    Returns
    -------
    pd.DataFrame
        Columns: xg, outcome, player_name, team_name, minute, period.
    """
    shots = events[events["event_type"] == "Shot"].copy()

    if shots.empty:
        return pd.DataFrame(
            columns=["xg", "outcome", "player_name", "team_name", "minute", "period"]
        )

    shots["xg"] = shots["shot"].apply(
        lambda x: x.get("statsbomb_xg", 0) if isinstance(x, dict) else 0
    )
    shots["outcome"] = shots["shot"].apply(
        lambda x: x.get("outcome", {}).get("name", "Unknown")
        if isinstance(x, dict)
        else "Unknown"
    )
    return shots[
        ["xg", "outcome", "player_name", "team_name", "minute", "period"]
    ].reset_index(drop=True)


def get_half_scores(
    shot_data: pd.DataFrame, team: str, period: int
) -> tuple[int, int, int]:
    """
    Goals scored by team and opponent in a given period.

    Parameters
    ----------
    shot_data : pd.DataFrame
        Output of get_shot_data() - call once per match and reuse.
    """
    goals = shot_data[
        (shot_data["outcome"] == "Goal") & (shot_data["period"] == period)
    ]
    t = int((goals["team_name"] == team).sum())
    o = int((goals["team_name"] != team).sum())
    return t, o, t - o

def is_early_goal(shot_data: pd.DataFrame, team: str, period: int, minute_threshold: int) -> bool:
    """
    Check if a team scored an early goal in a given period.

    Parameters
    ----------
    shot_data : pd.DataFrame
        Output of get_shot_data() - call once per match and reuse.
    team : str
        Team name.
    period : int
        1 = first half, 2 = second half.
    minute_threshold : int
        Goals before this minute are considered early. Default is 10.
    """    
    early_goals = shot_data[
        (shot_data["outcome"] == "Goal")
        & (shot_data["team_name"] == team)
        & (shot_data["period"] == period)
        & (shot_data["minute"] < minute_threshold)
    ]
    return not early_goals.empty


def get_half_xG(
    shot_data: pd.DataFrame, team: str, period: int
) -> list[float]:
    """
    List of individual shot xG values for a team in a given period.

    Parameters
    ----------
    shot_data : pd.DataFrame
        Output of get_shot_data() - call once per match and reuse.
    """
    mask = (shot_data["period"] == period) & (shot_data["team_name"] == team)
    return shot_data.loc[mask, "xg"].tolist()


def get_half_shot_count(
    shot_data: pd.DataFrame, team: str, period: int
) -> int:
    """
    Count of shots for a team in a given period.

    Parameters
    ----------
    shot_data : pd.DataFrame
        Output of get_shot_data() - call once per match and reuse.
    """
    mask = (shot_data["period"] == period) & (shot_data["team_name"] == team)
    return int(mask.sum())

def get_half_xG_sum(
    shot_data: pd.DataFrame, team: str, period: int
) -> float:
    """
    Total xG for a team in a given period.

    Parameters
    ----------
    shot_data : pd.DataFrame
        Output of get_shot_data() - call once per match and reuse.
    """
    mask = (shot_data["period"] == period) & (shot_data["team_name"] == team)
    return float(shot_data.loc[mask, "xg"].sum())


# ---------------------------------------------------------------------------
# Window based helper functions for pass networks and possession
# ---------------------------------------------------------------------------

def _window_mask(
    frame: pd.DataFrame,
    period: int,
    minute_start: int,
    minute_end: int | None,
) -> pd.Series:
    """Boolean mask selecting rows in a (period, [minute_start, minute_end)) window."""
    mask = (frame["period"] == period) & (frame["minute"] >= minute_start)
    if minute_end is not None:
        mask &= frame["minute"] < minute_end
    return mask


def construct_pass_network_window(
    events: pd.DataFrame,
    team_name: str,
    period: int,
    minute_start: int,
    minute_end: int | None = None,
) -> nx.DiGraph:
    """
    Build a directed weighted pass network for a team within a single
    [minute_start, minute_end) window of one half.

    Mirrors construct_pass_network but accepts an arbitrary minute window
    so the first half can be split into 0-15 / 15-30 / 30-45+ (and the
    second half analogously, if needed for diagnostics).

    Parameters
    ----------
    events : pd.DataFrame
        Preprocessed StatsBomb event DataFrame.
    team_name : str
        Team to build the network for.
    period : int
        1 = first half, 2 = second half.
    minute_start : int
        Inclusive lower bound on event minute.
    minute_end : int | None
        Exclusive upper bound on event minute. None = no upper bound,
        which keeps stoppage time inside the window.
    """
    passes = events[
        (events["team_name"] == team_name)
        & (events["event_type"] == "Pass")
        & _window_mask(events, period, minute_start, minute_end)
    ].copy()

    passes["receiver"] = passes["pass"].apply(
        lambda x: x.get("recipient", {}).get("name") if isinstance(x, dict) else None
    )
    passes["is_successful"] = passes["pass"].apply(
        lambda x: x.get("outcome") is None if isinstance(x, dict) else False
    )

    successful = passes[
        passes["player_name"].notna()
        & passes["receiver"].notna()
        & passes["is_successful"]
        & (passes["player_name"] != passes["receiver"])
    ]

    G = nx.DiGraph()
    for (passer, receiver), weight in (
        successful.groupby(["player_name", "receiver"]).size().items()
    ):
        G.add_edge(passer, receiver, weight=int(weight))

    return G


def get_team_possession_minutes_window(
    events: pd.DataFrame,
    period: int,
    minute_start: int,
    minute_end: int | None = None,
) -> dict[str, float]:
    """
    Possession minutes per team within a [minute_start, minute_end) window
    of one half.

    Mirrors get_team_possession_minutes. When minute_end is None, no upper
    cap is applied, so the window absorbs stoppage time (consistent with
    construct_pass_network_window).
    """
    e = events.copy()
    e.drop_duplicates(
        subset=["minute", "second", "possession", "possession_team_name"],
        inplace=True,
    )

    e = e[_window_mask(e, period, minute_start, minute_end)]

    e["total_seconds"] = e["minute"] * 60 + e["second"]
    e = e[e["total_seconds"] > 0]

    mask = e.groupby(["possession", "possession_team_name"])["total_seconds"].transform(
        lambda x: x > 1
    )
    e = e[mask]

    if e.empty:
        return {}

    durations = (
        e.groupby(["possession", "possession_team_name"])["total_seconds"]
        .agg(start="min", end="max")
        .reset_index()
    )
    durations["duration"] = durations["end"] - durations["start"]

    return (
        durations.groupby("possession_team_name")["duration"].sum() / 60
    ).to_dict()

FIRST_HALF_INTERVALS = (
    ("early", 1,  0, 22),
    ("late",  1, 22, None),
)