# GridShield — Smart Grid Cyber-Resilience Platform

Python desktop system: **ML threat detection**, **SQLite persistence**, **SOC dashboard**, **NIST CSF governance**, **exports**, and **audit trail**. Academic / demonstration use with **NSL-KDD** telemetry and synthetic grid narratives.

## Quick start

```bash
cd project
pip install -r requirements.txt
python -m database.db_setup
python -m ml_model.train_model
python main.py
```

The UI is built with **CustomTkinter** (dark SOC theme): **Threats**, **Map**, **Intelligence** (KPIs + heatmap + ML), **Governance** (NIST radar + gaps/remediation text), **Audit log**, **Reports** (CSV/PDF/HTML export), **Scenarios** (three drill scripts).

After login, **`model.pkl` is loaded first** (splash screen), then the dashboard opens. See **`FRONTEND_VERIFICATION.md`** for a step-by-step checklist to validate every module from the UI.

**Login (demo)**

| Username  | Password        |
|-----------|-----------------|
| `operator` | `GridSecure2024!` |
| `analyst`  | `WatchTower#88`   |
| `admin`    | `AdminSOC-2026`   |

Skip login (development / screenshots): `python main.py --dev`

Legacy Tkinter modules (`dashboard/app.py`, `theme.py`) remain for reference but **`main.py` launches the CTk app** by default.

## Module map

| Module | Role |
|--------|------|
| `ml_model/` | Train `model.pkl`, classify events (`train_model.py`, `predict.py`). |
| `database/` | Schema + queries + `smart_grid.db`. |
| `dashboard/` | Tkinter SOC UI, login, themed panels. |
| `governance/` | `nist_csf_controls.json` + `governance_engine.py`. |
| `export/` | CSV/PDF/HTML exports + audit viewer. |
| `scenarios/` | Attack scenario scripts — OT (1–3) + IT (4); see below. |
| `logs/` | `audit_logger.py` — append-only audit rows. |

## Scenario scripts (Methodology validation)

From `project` root:

```bash
python -m scenarios.scenario_1_false_data_injection
python -m scenarios.scenario_2_dos_scada
python -m scenarios.scenario_3_insider_plc
python -m scenarios.scenario_4_it_noc_phishing
```

Then refresh the dashboard **Threat intelligence** tab — new rows and incidents appear; **audit_logs** records each insert.

## Governance CLI

```bash
python -m governance.governance_engine
python -m governance.governance_engine --sync
```

## Export bundle

```bash
python -m export.report_generator --out export/output
python -m export.audit_viewer
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Screenshots (Chapter 4)

Use `python main.py` (login screen + dashboard). For static captures without auth, `python main.py --dev`.
