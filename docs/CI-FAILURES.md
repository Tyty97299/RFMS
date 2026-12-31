# CI failures log

## 2026-12-31 18:00 UTC - import-refs - main

- Run: 53012982831 (https://github.com/Tyty97299/RFMS/actions/runs/53012982831)
- Commit: b169ffa
- Job: fetch-reference-images
- Failed step: Fetch curated MSFS reference images
- What failed: `python3 docs/research/fetch_reference_images.py` exited with code 2. The file `docs/research/fetch_reference_images.py` does not exist in the repository at this commit, so the script could not be opened.
- Fix: commit `docs/research/fetch_reference_images.py` to main (or point the workflow at the correct existing path), then re-run the job. Until then the "Commit images" step is skipped.
