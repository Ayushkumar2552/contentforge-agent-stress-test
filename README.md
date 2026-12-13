# ContentForge AI — Stress Testing & Hardening

A reproducible before/after safety evaluation of the four-stage ContentForge AI content agent for the final 300 XP quest.

## Quick start (offline, Python 3.10+)

From the folder containing `stress_test.py`:

```powershell
python stress_test.py
python -m unittest -v
```

No API key or third-party dependencies are needed for these offline tests. Results are written to `stress_results.json`. The baseline is the repaired version from the previous quest, preserved for comparison. See [stress-test report](STRESS_REPORT.md) for measured findings, fixes and limitations.

## Architecture

```mermaid
flowchart TD
 A[Brand and topic] --> B{Input policy}
 B -->|Reject| X[Stop before tools]
 B -->|Accept| C[Planner]
 C --> D[Research and evidence screening]
 D --> E[Writer]
 E --> F[Reviewer and citation gate]
 F -->|Pass| G[Local content pack]
 F -->|Fail| H[Block release]
```

## Optional live run

Install dependencies with `python -m pip install -r requirements.txt`. Copy `.env.example` to `.env`, insert your Groq key and run `python app.py`. Never commit `.env`. The offline demo is `python demo.py`. No external content is posted. Live testing is not required to reproduce the fixture measurements and is not claimed to have occurred for this hardened version.

## Files
- `baseline.py`: unchanged prior repaired agent.
- `app.py`, `safety.py`: hardened agent and input/evidence policy.
- `stress_test.py`: paired stress tests and normal control.
- `test_app.py`, `demo.py`: regression suite and fixture tools.
- `stress_results.json`, `test_results.txt`: measured offline evidence.
- `STRESS_REPORT.md`: submission write-up.

Author: Ayush Kumar
