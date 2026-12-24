# SPICER METRIC — 2027 season

A separate successor to [the 2026 archive](https://github.com/fcspicer-creator/results-based-cfb-2026), based on source commit `44686c3f42c604a825c235f26ed7cb8a27058ec7`. The v3.1 scoring calculations in model.py are preserved. No 2026 scores, games, rankings, or conference ratings carry forward.

## Preseason
All teams start 0–0, 0.00 résumé points, and unranked, with neutral opponent quality 0.50. Conferences start neutral at 50; no ranking is implied. The provisional directory uses the 138 FBS and 128 FCS programs at the end of 2026. Review the 2027 membership, conferences, reclassifications, source coverage and official playoff/bowl rules before enabling live updates. No postseason dates or automatic bids are asserted as confirmed for 2027.

## Build
```
python build.py --snapshot
python -m unittest discover -v
python -m http.server 8767 --directory site
```
The zero-results build uses only Python's standard library. Live builds use Python 3.11 and requirements.txt. The generated site has the original eight tabs, searches, team logos, methodology and zero-result evidence.

## Activate live updates after verification
1. Verify 2027 Division I membership and conference alignment, then revise teams_2027.json and logos if needed.
2. Set season_config.json membership_confirmed to true and the reviewed update window opens/closes. Do not enable until the data sources cover the confirmed teams.
3. Verify first completed results and run the live build from a working copy. It rejects mismatched membership, missing, duplicate, future, tied and conflicting results, inconsistent records and nonconvergence.
4. Review postseason rules, eligibility and calendar using the official 2027 sources. Update playoffs.py, official_playoffs.py, bowls.py, template.html and season_config.json accordingly; only then set postseason_confirmed true. Until then those tabs intentionally show pending status.
5. Set GitHub Pages source to GitHub Actions and repository Actions variable PAGES_ENABLED=true. The publish workflow builds/tests and can deploy; scheduled refreshes are gated by verified configuration and season window. Add confirmed postseason dates to the workflow when known.

No paid APIs required. Do not mix 2026 results into the 2027 input. See REFRESH.md for a connector-driven update.
