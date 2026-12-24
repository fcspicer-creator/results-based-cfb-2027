"""Season-specific configuration. Dates and membership must be reviewed before live use."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CONFIG=json.loads((ROOT/'season_config.json').read_text())
SEASON=int(CONFIG['season'])
ROSTER=json.loads((ROOT/f'teams_{SEASON}.json').read_text())

def require_live(now):
    from datetime import date
    if not CONFIG['membership_confirmed']:
        raise ValueError('Live refresh is locked until 2027 membership and conference alignment are verified.')
    window=CONFIG['update_window']
    if not window['opens'] or not window['closes']:
        raise ValueError('Review and set the official season update window first.')
    if not date.fromisoformat(window['opens']) <= now.date() <= date.fromisoformat(window['closes']):
        raise ValueError('Outside the reviewed live-update window.')

def pending_playoffs(stamp):
    return dict(as_of=stamp,rules_season=SEASON,**{d:dict(mode='pending',field=[],rounds=[],updated_at=None) for d in ('fbs','fcs')})
