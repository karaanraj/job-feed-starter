# Notes

- **What broke:** `normalize_city` missed mixed-case aliases, `min_years` took the last number (`nums[-1]`) instead of the smallest, `dedupe` was case-sensitive and kept `utm_*` URL duplicates, and bare `pytest` lacked `jobfeed` on `sys.path`.
- **What I changed:** Made `normalize_city` and `dedupe` case-insensitive (plus city-alias and tracking-param normalization), switched `min_years` to `min(...)`, added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest-first in `jobfeed/feed.py`, and added Flask `GET /jobs` (`app.py`), `pytest.ini`, `requirements.txt`, `vercel.json`, and `tests/test_search_api.py`.
- **What I threw away / skipped:** Chose the Backend track so no frontend UI was built; left `tests/test_feed.py` untouched; replaced `pyproject.toml` with `pytest.ini` so Vercel installs dependencies cleanly from `requirements.txt`.
- **Deployment:** Live on Vercel at `https://job-feed-starter-beta-three.vercel.app/` (e.g., `/jobs?city=Pune&q=analyst`).
