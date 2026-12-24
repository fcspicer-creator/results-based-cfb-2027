"""2027 build entry point. Offline empty-season builds do not require dependencies."""
import argparse,csv,json,sys
from datetime import datetime,timezone
from season import ROOT,SEASON,CONFIG,require_live
from prepare import prepare

def main():
    p=argparse.ArgumentParser();p.add_argument('--snapshot',action='store_true');p.add_argument('--refresh',action='store_true')
    p.add_argument('--brackets-only',action='store_true');args=p.parse_args()
    saved=json.loads((ROOT/'latest.json').read_text()) if (ROOT/'latest.json').exists() else {}
    if args.refresh or args.brackets_only:require_live(datetime.now(timezone.utc))
    if not args.refresh and not args.brackets_only and not saved.get('games_count',0):
        prepare();return
    from live_build import main as live_main
    live_main()

if __name__=='__main__':main()
