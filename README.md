# RePlay Alexandria Python & AI Development Workshop

Public, free learning materials for the two-day workshop in Alexandria, Egypt, 16–17 July 2027, organized by Revivals Egypt.

**60 learners · 6 mentors · 12 hours of practical instruction.** This beginner-friendly course introduces Python from first principles before progressing to data analysis, machine learning and a working digit-recognition application. No paid AI API or cloud account is necessary.

[Event information](https://revivalsegypt.com/replay-python.html) · [Registration](https://luma.com/2ef05ayr) · [Code of conduct](CODE_OF_CONDUCT.md)

## Setup

Use Python 3.11 or 3.12. Download this repository as a ZIP or clone it, then open a terminal in its root.

```sh
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows PowerShell (use this instead):
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m jupyter lab
```

If PowerShell activation is restricted, run `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe -m jupyter lab` directly. Install dependencies before arriving. Once installed, all lessons run offline. The digits dataset is bundled with scikit-learn; the workshop practice CSV contains fictional data.

## Curriculum and schedule

Each session lasts 90 minutes and includes guided coding and independent practice. Breaks and lunch are separate from the six hours of instruction each day.

| Time (Egypt local) | Friday 16 July | Saturday 17 July |
|---|---|---|
| 09:30–11:00 | [Python fundamentals](day-01/01-python-fundamentals.ipynb) | [Introduction to ML](day-02/01-introduction-to-ml.ipynb) |
| 11:00–11:15 | Break | Break |
| 11:15–12:45 | [Functions and debugging](day-01/02-functions-and-exercises.ipynb) | [Model training and evaluation](day-02/02-model-training.ipynb) |
| 12:45–13:30 | Lunch | Lunch |
| 13:30–15:00 | [Data analysis](day-01/03-data-analysis.ipynb) | [Build an AI application](day-02/03-ai-application.ipynb) |
| 15:00–15:15 | Break | Break |
| 15:15–16:45 | [Visualization and mini-project](day-01/04-data-visualization.ipynb) | [Final project and demos](day-02/04-final-project.ipynb) |

## Resources
- [Instructor guide](MENTOR_GUIDE.md) includes pacing, formative assessment, and support for beginners.
- [Exercise checklist](exercises/README.md) and [reference solutions](solutions/README.md).
- [Final project](final-project/README.md), [starter app](final-project/starter_app.py) and [complete app](final-project/app.py).
- [Sample data](data/README.md) and [shared model functions](model_utils.py).
- [Code of conduct](CODE_OF_CONDUCT.md).

To run the completed app from the repository root:

```sh
python -m streamlit run final-project/app.py
```

To check the core model without opening an app:

```sh
python -m unittest discover -s tests -v
```

The model is an educational demonstration using 8×8 grayscale images of digits. It is not an OCR service or a production decision system. Results on the validation and test subsets do not establish real-world reliability.
