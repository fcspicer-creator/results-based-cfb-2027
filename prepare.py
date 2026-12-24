"""Dependency-free preseason build; no historical result, ranks, or points are imported."""
import csv,json
from datetime import datetime,timezone
from season import ROOT,ROSTER,SEASON,CONFIG,pending_playoffs
FIELDS=['game_id','season','week','season_type','start_date','completed','neutral_site','home_team','home_division','home_conference','home_points','away_team','away_division','away_conference','away_points']

def zero_report(stamp):
    teams=[]
    for i,t in enumerate(sorted(ROSTER,key=lambda t:t['team'].casefold()),1):
        teams.append(dict(t,rank=None,combined_rank=None,fcs_only_rank=None,evidence_id=i,played=False,
            wins=0,losses=0,bonus_eligible_wins=0,opponent_quality=.5,win_points=0,loss_penalty=0,
            undefeated_bonus=0,score=0,best_wins='',most_damaging_losses='',games=[],min_rank=None,max_rank=None,conference_context_points=0))
    groups={}
    for t in teams:
        name=t['conference']
        if name.startswith('SWAC'):name='SWAC'
        if name.startswith('FCS Independent'):name='FCS Independents'
        groups.setdefault(name,dict(conference=name,division=t['division'].upper(),teams=0,rank=None,independent='Independent' in name,
           network_score=None if 'Independent' in name else 50,opponent_network_score=None,average_resume=0,wins=0,losses=0,games=0,head_to_head={}))
        groups[name]['teams']+=1
    fbs=[t for t in teams if t['division']=='fbs'];fcs=[t for t in teams if t['division']=='fcs']
    return dict(model_version='3.1-one-point-win-credit',season=SEASON,preseason=True,roster_provisional=not CONFIG['membership_confirmed'],
        generated_at=stamp,latest_game=None,games_count=0,team_count=len(fbs),fcs_team_count=len(fcs),fcs_games_count=0,all_d1_games_count=0,non_d1_games_count=0,
        teams=fbs,fcs_teams=fcs,all_teams=teams,prior_weight=0.0,week=0,conferences=[],sensitivity=[],
        subdivision_calibration=dict(games=0,fbs_wins=0,fcs_wins=0,log_odds_shift=0,smoothing_games=2,fitted_fcs_wins=0),
        rank_history=dict(current=dict(period=None,generated_at=stamp,fbs={},fcs={}),previous=None),
        conference_comparison=sorted(groups.values(),key=lambda t:t['conference']),playoffs=pending_playoffs(stamp),bowls=dict(games=[]),
        team_logos=json.loads((ROOT/'team_logos.json').read_text()),conference_logos=json.loads((ROOT/'conference_logos.json').read_text()),
        fcs_coverage=dict(provisional=not CONFIG['membership_confirmed'],fcs_team_count=len(fcs),completed_games=0),
        recent_espn_checks=0,refresh_mode='preseason')

def write_report(data):
    target=ROOT/'site';target.mkdir(exist_ok=True)
    encoded=json.dumps(data,allow_nan=False).replace('</','<\\/')
    (target/'index.html').write_text((ROOT/'template.html').read_text().replace('__RANKINGS_DATA__',encoded))
    (target/'rankings.json').write_text(json.dumps(data,indent=2,allow_nan=False))
    for name,rows in [('full_rankings',data['teams']),('fcs_rankings',data['fcs_teams']),('combined_rankings',data['all_teams'])]:
        with (target/(name+'.csv')).open('w',newline='') as f:
            cols=[k for k in rows[0] if k!='games'];w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader();w.writerows(rows)
    for name in ('game_evidence','fcs_game_evidence'):
        (target/(name+'.csv')).write_text('game_id,date,team,division,opponent,result,game_points\n')
    summary={k:v for k,v in data.items() if k not in ('teams','fcs_teams','all_teams','team_logos','conference_logos')}
    return summary

def prepare():
    latest=ROOT/'latest.json'
    saved=json.loads(latest.read_text()) if latest.exists() else {}
    stamp=saved.get('generated_at') or datetime.now(timezone.utc).isoformat()
    data=zero_report(stamp)
    latest.write_text(json.dumps(write_report(data),indent=2)+'\n')
    print(f"Preseason: {data['team_count']} FBS + {data['fcs_team_count']} FCS; all 0-0, zero points, unranked.")
