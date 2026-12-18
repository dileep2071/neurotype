# NeuroType — Project 02

# Machine Learning-Based Prediction of Human Cognitive Fatigue Using Typing Behaviour and Interaction Patterns

**Read the rhythm behind the words.**  
**Domain:** Human-computer interaction lab  
**Default local port:** `5002`  
**Data notice:** **Synthetic educational data only.** Synthetic interaction patterns for education only. This is not a medical, psychological, employment-screening or diagnostic tool; real fatigue requires qualified assessment.

## What this project actually does

This is a standalone Python/Flask application, not a static mockup. It provides a complete local workflow:

1. Download or upload the project-specific dataset ZIP/CSV.
2. Securely extract data files and profile the actual CSV schema with pandas.
3. Populate **exactly ten feature dropdowns** and a separate target dropdown from that schema.
4. Accept the user's reference/site details and ten prediction values (numeric or categorical).
5. Run real preprocessing, three domain-specific feature interactions, a 78/22 holdout and 3-fold cross-validation.
6. Train **Balanced Random Forest** with scikit-learn and calculate holdout metrics.
7. Show ten processing sections whose animation follows actual background-job state.
8. Save the prediction and metrics in **SQLite**, persist the joblib pipeline/model card and download a real **ReportLab PDF**.

No cloud API, external database, CDN, API key or internet connection is used by the application.

## Windows student-laptop setup

1. Install **Python 3.12 64-bit** from <https://www.python.org/downloads/> and enable **Add python.exe to PATH**.
2. Open this folder in File Explorer.
3. Double-click **`setup_windows.bat`** once. It creates `.venv` and installs `requirements.txt`.
4. Double-click **`start_windows.bat`**. Keep the console window open.
5. Open **http://127.0.0.1:5002** in Chrome or Edge.

If the port is busy, open Command Prompt in this folder and run:

```bat
set PORT=5102
start_windows.bat
```

See **`docs/Installation_Guide.pdf`** and **`docs/Requirements.pdf`** for manual commands and troubleshooting.

## Manual setup (Windows / macOS / Linux)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python run.py
```

For a local network preview only, set `HOST=0.0.0.0`; the default is safer `127.0.0.1`.

## Included dataset

- **`data/cognitive_fatigue_dataset.zip`** — upload this file in the studio.
- **`data/bundle/cognitive_fatigue_synthetic.csv`** — readable CSV copy.
- **`data/bundle/data_dictionary.csv`** — column roles, units and descriptions.
- **`data/bundle/validation_summary.json`** — seed, target distribution and missing-value summary.


The generator is deterministic (seed `7494`), with 1150 rows and intentional missing feature values. It does **not** contain real sensor observations, personal data, payment accounts or satellite measurements.

### Default ten inputs

| Column | Label | Unit | Meaning |
|---|---|---|---|
| `keystrokes_per_minute` | Typing speed | keys/min | Number of keystrokes observed per minute. |
| `avg_keystroke_interval_ms` | Mean key interval | ms | Average time between consecutive keystrokes. |
| `keystroke_interval_std_ms` | Rhythm variability | ms | Variation in the typing rhythm. |
| `backspace_rate` | Backspace rate | % | Corrections as a percentage of keystrokes. |
| `pause_duration_sec` | Mean pause duration | seconds | Average pause between typing bursts. |
| `mouse_travel_px` | Pointer travel | pixels | Pointer movement during the interaction window. |
| `click_precision_pct` | Click precision | % | Accuracy of pointer targeting. |
| `scroll_reversal_count` | Scroll reversals | count | Direction changes during scrolling. |
| `session_duration_min` | Session duration | minutes | Length of the observed work session. |
| `error_correction_rate` | Error-correction rate | % | Rate of detected and corrected input errors. |

**Target:** `cognitive_fatigue` — Synthetic fatigue-pattern label; not a medical diagnosis.  
**Target type:** `binary`  
**Prediction output:** cognitive fatigue pattern

## Model and validation

- **Algorithm:** Balanced Random Forest
- **Task:** classification
- **Deep learning claim:** No deep-learning claim; a validated ensemble pipeline is used.
- **Preprocessing:** median imputation + standardization for numeric columns; most-frequent imputation + one-hot encoding for categorical columns.
- **Domain interactions:** `rhythm_correction_index`, `pause_speed_ratio`, `precision_duration_balance`.
- **Evaluation:** unseen 22% holdout plus 3-fold cross-validation on the training partition.
- **Reproducibility:** model split/training random state 42; dataset seed 7494.

`artifacts/` contains a model trained from the bundled data, its actual metrics and a model card. The app always trains a new model from the dataset you upload; it does not hardcode a prediction.

## Ten real processing stages

1. **Interaction vault**
2. **Behaviour-schema scan**
3. **Ten-rhythm mapping**
4. **Signal quality check**
5. **Rhythm feature fusion**
6. **Person-wise holdout**
7. **Forest training**
8. **Fatigue validation**
9. **Model serialization**
10. **SQLite result commit**

The browser polls `/api/jobs/<job_id>`; it does not use a fabricated progress timer.

## Project structure

```text
02_Cognitive_Fatigue_Typing/
├── app.py                  # Flask routes, CSRF, secure upload, jobs and SQLite
├── ml_pipeline.py          # Real preprocessing/training/evaluation/prediction
├── project_config.py       # Domain, theme, features, target and model configuration
├── pdf_reports.py          # ReportLab prediction and documentation PDFs
├── run.py                  # Waitress local server
├── bootstrap.py            # Rebuild bundled model and actual-metrics report
├── data/                   # Specific synthetic dataset ZIP + readable bundle
├── artifacts/              # Bundled trained model, metrics and model card
├── templates/              # Cinematic opening, studio, processing and results
├── static/                 # Local hero image, CSS, JavaScript and SVG icons
├── docs/                   # Requirements, installation and project-report PDFs
├── tests/smoke_test.py     # Real upload → train → SQLite → PDF acceptance test
├── requirements.txt
├── setup_windows.bat
└── start_windows.bat
```

## Run the acceptance test

After installing requirements:

```bash
python tests/smoke_test.py
```

The test deletes only this project's local `instance/` test runtime, uploads the real ZIP, verifies ten dropdowns, waits for the real job, checks all ten stages, downloads the PDF/model and verifies exactly one SQLite prediction. It also checks malformed-upload rejection.

For the renamed-column and categorical-input path, run `python tests/custom_schema_test.py`.

## Local data and security

- Runtime files are under `instance/` and are not included in the release ZIP.
- ZIP extraction rejects traversal, absolute paths, executables and oversized archives.
- Forms use session CSRF tokens; security headers and safe file names are applied.
- The default server is local HTTP. Use HTTPS and a strong `SECRET_KEY` before any real deployment.
- Background jobs are daemon threads for a single local demo server, not a distributed production queue.

## Responsible use

Synthetic interaction patterns for education only. This is not a medical, psychological, employment-screening or diagnostic tool; real fatigue requires qualified assessment.

Metrics describe the uploaded/synthetic dataset and this particular split only. They do not prove causality, real-world accuracy or safety. For a production system, use representative timestamped data, external validation, drift monitoring, domain-expert review and appropriate security/privacy controls.
