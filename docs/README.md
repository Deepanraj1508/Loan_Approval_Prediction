# Documentation

This folder contains a report-style project documentation split into Markdown sections and a script to export it into a Word document.

## Generate `.docx`

Install dependency:

```bash
pip install python-docx
```

Export:

```bash
python docs/export_docx.py
```

Output:
- `docs/Loan_Approval_Prediction_Documentation.docx`

## Editing

Edit or add sections inside:
- `docs/sections/`

Files are exported in filename order (e.g., `01_...md`, `02_...md`).

