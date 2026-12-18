import json

CONFIG = json.loads(r'''{
  "index": 2,
  "slug": "cognitive_fatigue",
  "folder": "02_Cognitive_Fatigue_Typing",
  "short": "NeuroType",
  "title": "Machine Learning-Based Prediction of Human Cognitive Fatigue Using Typing Behaviour and Interaction Patterns",
  "tagline": "Read the rhythm behind the words.",
  "domain": "Human-computer interaction lab",
  "layout": "keystroke",
  "icon": "activity",
  "colors": {
    "bg": "#140f27",
    "surface": "#241a3d",
    "surface2": "#322251",
    "text": "#f7f1ff",
    "muted": "#b7a8cf",
    "accent": "#c9a7ff",
    "accent2": "#ff7b9c",
    "warm": "#ffd38a"
  },
  "features": [
    {
      "name": "keystrokes_per_minute",
      "label": "Typing speed",
      "unit": "keys/min",
      "range": [
        20,
        180
      ],
      "default": 62,
      "description": "Number of keystrokes observed per minute.",
      "kind": "numeric"
    },
    {
      "name": "avg_keystroke_interval_ms",
      "label": "Mean key interval",
      "unit": "ms",
      "range": [
        80,
        1800
      ],
      "default": 720,
      "description": "Average time between consecutive keystrokes.",
      "kind": "numeric"
    },
    {
      "name": "keystroke_interval_std_ms",
      "label": "Rhythm variability",
      "unit": "ms",
      "range": [
        10,
        1200
      ],
      "default": 410,
      "description": "Variation in the typing rhythm.",
      "kind": "numeric"
    },
    {
      "name": "backspace_rate",
      "label": "Backspace rate",
      "unit": "%",
      "range": [
        0,
        35
      ],
      "default": 18,
      "description": "Corrections as a percentage of keystrokes.",
      "kind": "numeric"
    },
    {
      "name": "pause_duration_sec",
      "label": "Mean pause duration",
      "unit": "seconds",
      "range": [
        0.2,
        18
      ],
      "default": 7.5,
      "description": "Average pause between typing bursts.",
      "kind": "numeric"
    },
    {
      "name": "mouse_travel_px",
      "label": "Pointer travel",
      "unit": "pixels",
      "range": [
        100,
        18000
      ],
      "default": 11200,
      "description": "Pointer movement during the interaction window.",
      "kind": "numeric"
    },
    {
      "name": "click_precision_pct",
      "label": "Click precision",
      "unit": "%",
      "range": [
        35,
        100
      ],
      "default": 68,
      "description": "Accuracy of pointer targeting.",
      "kind": "numeric"
    },
    {
      "name": "scroll_reversal_count",
      "label": "Scroll reversals",
      "unit": "count",
      "range": [
        0,
        40
      ],
      "default": 22,
      "description": "Direction changes during scrolling.",
      "kind": "numeric"
    },
    {
      "name": "session_duration_min",
      "label": "Session duration",
      "unit": "minutes",
      "range": [
        2,
        180
      ],
      "default": 96,
      "description": "Length of the observed work session.",
      "kind": "numeric"
    },
    {
      "name": "error_correction_rate",
      "label": "Error-correction rate",
      "unit": "%",
      "range": [
        0,
        45
      ],
      "default": 26,
      "description": "Rate of detected and corrected input errors.",
      "kind": "numeric"
    }
  ],
  "target": {
    "name": "cognitive_fatigue",
    "label": "Cognitive fatigue",
    "kind": "binary",
    "classes": [
      "Lower fatigue pattern",
      "Higher fatigue pattern"
    ],
    "unit": "risk class",
    "description": "Synthetic fatigue-pattern label; not a medical diagnosis."
  },
  "model": {
    "family": "random_forest",
    "label": "Balanced Random Forest",
    "task": "classification",
    "deep": false
  },
  "stages": [
    "Interaction vault",
    "Behaviour-schema scan",
    "Ten-rhythm mapping",
    "Signal quality check",
    "Rhythm feature fusion",
    "Person-wise holdout",
    "Forest training",
    "Fatigue validation",
    "Model serialization",
    "SQLite result commit"
  ],
  "engineering": [
    {
      "name": "rhythm_correction_index",
      "op": "multiply",
      "left": 2,
      "right": 3
    },
    {
      "name": "pause_speed_ratio",
      "op": "ratio",
      "left": 4,
      "right": 0
    },
    {
      "name": "precision_duration_balance",
      "op": "subtract",
      "left": 8,
      "right": 6
    }
  ],
  "hero_prompt": "Moody cinematic close-up of a backlit mechanical keyboard and a human hand in a dark violet creative studio, flowing neon typing waveform and subtle neural nodes, shallow depth of field, premium technology editorial, no text, no logos, wide hero composition",
  "prediction_noun": "cognitive fatigue pattern",
  "disclaimer": "Synthetic interaction patterns for education only. This is not a medical, psychological, employment-screening or diagnostic tool; real fatigue requires qualified assessment.",
  "port": 5002,
  "rows": 1150,
  "seed": 7494,
  "dataset_file": "cognitive_fatigue_synthetic.csv",
  "dataset_zip": "cognitive_fatigue_dataset.zip",
  "multimodal": false,
  "version": "1.0.0"
}''')
