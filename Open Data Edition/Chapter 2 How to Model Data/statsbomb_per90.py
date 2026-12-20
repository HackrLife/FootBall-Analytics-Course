"""Chapter 2 - StatsBomb open data to a per-90 player table.

Data: StatsBomb open data, https://github.com/statsbomb/open-data
Credit StatsBomb and show their logo on anything you publish from it.
Do not redistribute the raw data. This code downloads it straight from StatsBomb.
"""
from __future__ import annotations

import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
DATA_DIR = Path("data")  # created in the folder you run from; keep it out of git


def _fetch_bytes(url: str, retries: int = 4) -> bytes:
    """Download one URL, retrying a few times with a growing pause."""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "football-analytics-course"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                return resp.read()
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def _cached_file(kind: str, name, url: str, data_dir: Path = DATA_DIR) -> Path:
    """Return the local path for a StatsBomb file, downloading it only the first time."""
    path = Path(data_dir) / "raw" / kind / f"{name}.json"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(_fetch_bytes(url))
    return path


def get_competitions(data_dir: Path = DATA_DIR) -> pd.DataFrame:
    """Every competition and season in the open data."""
    path = _cached_file("competitions", "competitions", f"{BASE}/competitions.json", data_dir)
    comps = pd.DataFrame(json.loads(path.read_text()))
    return comps[["competition_id", "season_id", "competition_name", "season_name",
                  "competition_gender", "match_available_360"]]


def get_matches(competition_id: int, season_id: int, data_dir: Path = DATA_DIR) -> pd.DataFrame:
    """One row per match in a competition season."""
    url = f"{BASE}/matches/{competition_id}/{season_id}.json"
    path = _cached_file("matches", f"{competition_id}_{season_id}", url, data_dir)
    raw = json.loads(path.read_text())
    return pd.DataFrame({
        "match_id": [m["match_id"] for m in raw],
        "date": [m["match_date"] for m in raw],
        "home_team": [m["home_team"]["home_team_name"] for m in raw],
        "away_team": [m["away_team"]["away_team_name"] for m in raw],
        "home_score": [m["home_score"] for m in raw],
        "away_score": [m["away_score"] for m in raw],
    }).sort_values("date").reset_index(drop=True)


def download_season(competition_id: int, season_id: int, data_dir: Path = DATA_DIR, workers: int = 8) -> pd.DataFrame:
    """Download the events and lineups for every match in a season (about 3.5 MB per match)."""
    matches = get_matches(competition_id, season_id, data_dir)
    jobs = []
    for match_id in matches["match_id"]:
        jobs.append(("events", match_id, f"{BASE}/events/{match_id}.json"))
        jobs.append(("lineups", match_id, f"{BASE}/lineups/{match_id}.json"))
    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(lambda job: _cached_file(job[0], job[1], job[2], data_dir), jobs))
    return matches


def minutes_played(events: list[dict]) -> pd.DataFrame:
    """Minutes on the pitch for every player who appeared in one match."""
    events = [e for e in events if e["period"] <= 4]  # ignore penalty shootouts (period 5)
    match_end = max(e["minute"] + e["second"] / 60 for e in events if e["type"]["name"] == "Half End")
    on, off, team, name = {}, {}, {}, {}
    for e in events:
        kind = e["type"]["name"]
        clock = e["minute"] + e["second"] / 60
        if kind == "Starting XI":
            for entry in e["tactics"]["lineup"]:
                pid = entry["player"]["id"]
                on[pid], team[pid], name[pid] = 0.0, e["team"]["name"], entry["player"]["name"]
        elif kind == "Substitution":
            off[e["player"]["id"]] = clock
            incoming = e["substitution"]["replacement"]
            on[incoming["id"]], team[incoming["id"]], name[incoming["id"]] = clock, e["team"]["name"], incoming["name"]
        else:
            card = ((e.get("foul_committed") or {}).get("card") or {}).get("name") \
                or ((e.get("bad_behaviour") or {}).get("card") or {}).get("name")
            if card in ("Red Card", "Second Yellow") and e["player"]["id"] not in off:
                off[e["player"]["id"]] = clock
    rows = [(pid, name[pid], team[pid], off.get(pid, match_end) - start) for pid, start in on.items()]
    return pd.DataFrame(rows, columns=["player_id", "player_name", "team", "minutes"])


WON = {"Won", "Success", "Success In Play", "Success Out"}
ON_TARGET = {"Goal", "Saved", "Saved To Post"}


def _col(df: pd.DataFrame, name: str) -> pd.Series:
    """A column if it exists in this match, otherwise a column of missing values."""
    return df[name] if name in df.columns else pd.Series(np.nan, index=df.index, dtype="object")


def _xy(series: pd.Series) -> tuple[np.ndarray, np.ndarray]:
    """Split a column of [x, y] lists into two arrays (missing locations become NaN)."""
    pts = np.array([[v[0], v[1]] if isinstance(v, list) and len(v) >= 2 else [np.nan, np.nan] for v in series],
                   dtype=float).reshape(-1, 2)
    return pts[:, 0], pts[:, 1]


def _dist_to_goal(x, y):
    """Distance in yards to the centre of the goal being attacked at (120, 40)."""
    return np.hypot(120 - x, 40 - y)


def _in_box(x, y):
    """True where a point is inside the attacking penalty area."""
    return (x >= 102) & (y >= 18) & (y <= 62)


def event_counts(events: list[dict]) -> pd.DataFrame:
    """Count every metric for every player in one match."""
    df = pd.json_normalize(events, sep=".")
    df = df[df["period"] <= 4].reset_index(drop=True)  # ignore penalty shootouts (period 5)
    t = df["type.name"]
    x, y = _xy(_col(df, "location"))
    px, py = _xy(_col(df, "pass.end_location"))
    cx, cy = _xy(_col(df, "carry.end_location"))

    # shooting
    is_shot = t == "Shot"
    is_pen = _col(df, "shot.type.name") == "Penalty"
    shot_xg = pd.to_numeric(_col(df, "shot.statsbomb_xg"), errors="coerce").fillna(0.0).where(is_shot, 0.0)
    is_goal = is_shot & (_col(df, "shot.outcome.name") == "Goal")

    # passing
    is_pass = t == "Pass"
    done = is_pass & _col(df, "pass.outcome.name").isna()
    gain = _dist_to_goal(x, y) - _dist_to_goal(px, py)
    xa_by_pass = shot_xg[is_shot & _col(df, "shot.key_pass_id").notna()].groupby(
        df.loc[is_shot & _col(df, "shot.key_pass_id").notna(), "shot.key_pass_id"]).sum()
    xa = df["id"].map(xa_by_pass).fillna(0.0).where(is_pass, 0.0)

    # carrying
    is_carry = t == "Carry"
    carry_gain = _dist_to_goal(x, y) - _dist_to_goal(cx, cy)

    # duels
    duel_type = _col(df, "duel.type.name")
    duel_result = _col(df, "duel.outcome.name")
    is_tackle = (t == "Duel") & (duel_type == "Tackle")
    aerial_won = sum(_col(df, c).eq(True) for c in
                     ["pass.aerial_won", "shot.aerial_won", "clearance.aerial_won", "miscontrol.aerial_won"])

    m = pd.DataFrame({
        "shots": is_shot,
        "shots_on_target": is_shot & _col(df, "shot.outcome.name").isin(ON_TARGET),
        "goals": is_goal,
        "npg": is_goal & ~is_pen,
        "own_goals": t == "Own Goal Against",
        "xg": shot_xg,
        "npxg": shot_xg.where(~is_pen, 0.0),
        "passes": is_pass,
        "passes_completed": done,
        "key_passes": is_pass & (_col(df, "pass.shot_assist").eq(True) | _col(df, "pass.goal_assist").eq(True)),
        "assists": is_pass & _col(df, "pass.goal_assist").eq(True),
        "xa": xa,
        "progressive_passes": done & (gain >= 10) & (px >= 40),
        "passes_final_third": done & (x < 80) & (px >= 80),
        "passes_into_box": done & ~_in_box(x, y) & _in_box(px, py),
        "carries": is_carry,
        "progressive_carries": is_carry & (carry_gain >= 10) & (cx >= 40),
        "carries_into_box": is_carry & ~_in_box(x, y) & _in_box(cx, cy),
        "dribbles": t == "Dribble",
        "dribbles_completed": (t == "Dribble") & (_col(df, "dribble.outcome.name") == "Complete"),
        "dispossessed": t == "Dispossessed",
        "miscontrols": t == "Miscontrol",
        "receptions": (t == "Ball Receipt*") & _col(df, "ball_receipt.outcome.name").isna(),
        "tackles": is_tackle,
        "tackles_won": is_tackle & duel_result.isin(WON),
        "interceptions": (t == "Interception") & _col(df, "interception.outcome.name").isin(WON),
        "blocks": t == "Block",
        "clearances": t == "Clearance",
        "recoveries": (t == "Ball Recovery") & ~_col(df, "ball_recovery.recovery_failure").eq(True),
        "pressures": t == "Pressure",
        "dribbled_past": t == "Dribbled Past",
        "aerials_won": aerial_won,
        "aerials_lost": (t == "Duel") & (duel_type == "Aerial Lost"),
        "fouls_committed": t == "Foul Committed",
        "fouls_won": t == "Foul Won",
    })
    m = m.astype({c: "float64" if c in ("xg", "npxg", "xa") else "int64" for c in m.columns})
    m["player_id"] = df["player.id"]
    m["position"] = df["position.name"]
    m = m[m["player_id"].notna()].copy()
    m["player_id"] = m["player_id"].astype(int)
    position = m.groupby("player_id")["position"].agg(lambda s: s.dropna().mode().iat[0] if s.notna().any() else None)
    counts = m.drop(columns="position").groupby("player_id").sum()
    counts["position"] = position
    return counts.reset_index()


POSITION_GROUPS = [
    ("Goalkeeper", "GK"), ("Center Back", "CB"), ("Back", "FB"), ("Defensive Midfield", "DM"),
    ("Attacking Midfield", "AM"), ("Midfield", "CM"), ("Wing", "W"), ("Forward", "FW"), ("Striker", "FW"),
]


def position_group(position: str | None) -> str | None:
    """Collapse StatsBomb's 25 position names into eight roles."""
    if not isinstance(position, str):  # players with no located events have a missing (NaN) position
        return None
    for fragment, group in POSITION_GROUPS:
        if fragment in position:
            return group
    return None


def player_match_stats(events: list[dict]) -> pd.DataFrame:
    """Minutes plus every metric, one row per player who appeared in the match."""
    table = minutes_played(events).merge(event_counts(events), on="player_id", how="left")
    count_cols = [c for c in table.columns if c not in ("player_id", "player_name", "team", "minutes", "position")]
    table[count_cols] = table[count_cols].fillna(0)
    table["position_group"] = table["position"].map(position_group)
    return table


COUNT_COLUMNS = [
    "shots", "shots_on_target", "goals", "npg", "own_goals", "xg", "npxg", "passes", "passes_completed",
    "key_passes", "assists", "xa", "progressive_passes", "passes_final_third", "passes_into_box", "carries",
    "progressive_carries", "carries_into_box", "dribbles", "dribbles_completed", "dispossessed", "miscontrols",
    "receptions", "tackles", "tackles_won", "interceptions", "blocks", "clearances", "recoveries", "pressures",
    "dribbled_past", "aerials_won", "aerials_lost", "fouls_committed", "fouls_won",
]


def _display_names(match_ids, data_dir: Path = DATA_DIR) -> dict:
    """Map player id to the name fans use (the nickname when StatsBomb has one)."""
    names = {}
    for match_id in match_ids:
        for side in json.loads((Path(data_dir) / "raw" / "lineups" / f"{match_id}.json").read_text()):
            for p in side["lineup"]:
                names[p["player_id"]] = p.get("player_nickname") or p["player_name"]
    return names


def build_season_tables(competition_id: int, season_id: int, data_dir: Path = DATA_DIR):
    """Return (player_match, player_season) for a downloaded season."""
    matches = get_matches(competition_id, season_id, data_dir)
    parts = []
    for match_id in matches["match_id"]:
        events = json.loads((Path(data_dir) / "raw" / "events" / f"{match_id}.json").read_text())
        part = player_match_stats(events)
        part["match_id"] = match_id
        parts.append(part)
    player_match = pd.concat(parts, ignore_index=True)

    names = _display_names(matches["match_id"], data_dir)
    player_match["label"] = player_match["player_id"].map(names).fillna(player_match["player_name"])

    # the team and role a player spent the most minutes in
    team_minutes = player_match.groupby(["player_id", "team"])["minutes"].sum().reset_index()
    main_team = team_minutes.sort_values("minutes").groupby("player_id").tail(1).set_index("player_id")["team"]
    role_minutes = player_match.dropna(subset=["position_group"]).groupby(["player_id", "position_group"])["minutes"].sum().reset_index()
    main_role = role_minutes.sort_values("minutes").groupby("player_id").tail(1).set_index("player_id")["position_group"]

    season = player_match.groupby("player_id").agg(
        player_name=("player_name", "first"), label=("label", "first"),
        matches=("match_id", "nunique"), minutes=("minutes", "sum"),
        **{c: (c, "sum") for c in COUNT_COLUMNS},
    )
    season["team"] = main_team
    season["position_group"] = main_role
    for c in COUNT_COLUMNS:
        season[f"{c}_p90"] = season[c] / season["minutes"] * 90
    season["pass_pct"] = season["passes_completed"] / season["passes"].replace(0, np.nan) * 100
    season["dribble_pct"] = season["dribbles_completed"] / season["dribbles"].replace(0, np.nan) * 100
    season["tackle_pct"] = season["tackles_won"] / season["tackles"].replace(0, np.nan) * 100
    season["aerial_pct"] = season["aerials_won"] / (season["aerials_won"] + season["aerials_lost"]).replace(0, np.nan) * 100
    return player_match, season.reset_index()


def check_season(player_match: pd.DataFrame, matches: pd.DataFrame) -> pd.DataFrame:
    """Two sanity checks: goals must equal the real scores, and each team must have about 11 players on the pitch."""
    goals = player_match.groupby("match_id")[["goals", "own_goals"]].sum().sum(axis=1)
    real = matches.set_index("match_id")[["home_score", "away_score"]].sum(axis=1)
    team_minutes = player_match.groupby(["match_id", "team"])["minutes"].sum()
    report = pd.DataFrame({"events_goals": goals, "real_goals": real})
    report["match_ok"] = report["events_goals"] == report["real_goals"]
    report["fewest_team_minutes"] = team_minutes.groupby("match_id").min()
    return report
