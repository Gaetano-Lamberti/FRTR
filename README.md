# From Reactions to Reactors — companion repository

Companion repository of the textbook

> G. Lamberti, *From Reactions to Reactors. Extent, Rate and Design: Basics of Chemical Reaction Engineering*, 1st edition (in preparation).

Every worked example and end-of-chapter problem of the book has its own script here.
The scripts are in **Python**. The examples of Chapters 4–8 that the book prints as listings are also in **MATLAB**.
Every example and every numerical problem also has an **Excel** workbook with the same solution, built with live formulas.

## Contents

All the material is in `Scripts/`, one subfolder per chapter:

| Folder | Book chapter | Contents |
|---|---|---|
| `Scripts/ch01` | 1 – Reacting Systems | 3 examples, 7 problems |
| `Scripts/ch02` | 2 – Extent, Rate and Balances | 8 examples, 13 problems |
| `Scripts/ch03` | 3 – Rate Laws | 8 examples, 10 problems |
| `Scripts/ch04` | 4 – Kinetic Data Analysis | 23 examples (Python and MATLAB), 12 problems |
| `Scripts/ch05` | 5 – Single Reactions | 7 examples (Python and MATLAB), 10 problems |
| `Scripts/ch06` | 6 – Multiple Reactions | 4 examples (Python and MATLAB), 11 problems |
| `Scripts/ch07` | 7 – Thermal Effects | 6 examples (Python and MATLAB), 10 problems |
| `Scripts/ch08` | 8 – Design Case Studies | case studies 8.1–8.7, step-by-step listings of case 8.1 (Python and MATLAB) |
| `Scripts/chA3` | Appendix A3 – Numerical Methods | Examples A3.1–A3.5: Newton–Raphson, finite differences, explicit Euler, rectangles and trapezoids, linear regression |

Each chapter folder has the same layout:

```
chNN/
  examples/   ex_N_K.py    -> Example N.K (ex_N_K.m: MATLAB version, where the book prints a listing)
  problems/   pr_N_K.py    -> Problem N.K (statement in the docstring; solution in Appendix A4)
  excel/      ex_N_K.xlsx, pr_N_K.xlsx, case_8_K.xlsx -> the same solutions in Excel
```

The problem scripts also write the figures of the solutions (`fig_A4_K.png`, Figure A4.K of the book).
In `ch08/examples`, the files whose name starts with `_` are helper modules (thermodynamics of Appendix A1, kinetics, models) imported by the case-study scripts: they are not meant to be run on their own.

Other files in `Scripts/`:

- `rc_common.py` – the graphic style of the book and the numerical methods of the text (`trapz`, `euler`, `ctr`, `fit0`, `linreg`);
- `run_all.py` – runs every script and writes the printed outputs in `results/` and a report in `run_report.md`;
- `excel_build/` – the Python scripts that build the Excel workbooks and check them against the Python results.

## How to use

**Without git:** click the green **Code** button → **Download ZIP**, then unzip.

**Python** (3.10 or later):

```
python -m pip install -r requirements.txt
python Scripts/ch04/examples/ex_4_20.py
```

A script can be run from any folder: the figures it draws are saved next to the script.
To run everything, or a part of it:

```
python Scripts/run_all.py              everything
python Scripts/run_all.py 5 6          only Chapters 5 and 6 (A3 for the appendix)
python Scripts/run_all.py --problems   only the problems (also --examples)
```

The slowest scripts take one or two minutes each: `ex_4_21_montecarlo.py` (a Monte Carlo study on 2000 data sets), `pr_4_12.py` and `case_8_5.py` (optimization of the three adiabatic beds).
The Carlito or Calibri font is optional: without it, matplotlib uses DejaVu Sans.

**MATLAB:** open the `.m` file and press **Run** (F5). Most scripts need no toolbox. The exceptions are:

| Script (chapter) | Toolbox | Use |
|---|---|---|
| `ex_4_4.m`, `ex_4_8.m` (4) | Optimization | `lsqcurvefit`, nonlinear regression |
| `ex_4_20.m`, `ex_4_21.m` (4) | Optimization | `lsqnonlin`, nonlinear regression |
| `ex_4_7.m`, `ex_4_21.m` (4) | Statistics and Machine Learning | `tinv`, confidence intervals |
| `ex_6_4.m` (6) | Optimization | `fsolve`, CSTR steady state |

**Excel:** open the workbook. Every number is a live formula, with a colour code:

- blue text: the data, which can be changed to explore the problem;
- yellow cell: the Goal Seek or Solver variable, already set to the solution;
- pink cell: the result.

The *Read me* sheet of each workbook describes the sheets and, where needed, how to run Goal Seek or Solver again; the Solver models are saved in the sheets.
Named cells make the formulas readable (`=k_*CA0^2` instead of `=B5*B7^2`). Names that would look like a cell reference, such as `k1` or `T2`, get a trailing underscore (`k1_`).

The numerical methods in the workbooks are those of the book:

- integrals by the trapezoidal rule;
- ODEs by the explicit Euler method; where more accuracy is needed, RK4 with the stage slopes in separate columns (case studies 8.3, 8.6 and 8.7, Examples 4.20, 7.4 and 7.6);
- linear regression with LINEST (REGR.LIN), with standard errors and 95% confidence intervals;
- nonlinear regression with Solver, with confidence intervals from the Jacobian.

Problems that are derivations or discussions (2.7, 2.11, 2.13, 3.3, 3.4, 3.6, 5.5, 6.3, 6.4, 6.10, 7.10) have no workbook. Neither has the Monte Carlo study of Example 4.21.

**Rebuilding the workbooks:** `python Scripts/excel_build/build_all.py` rebuilds every workbook (except `case_8_1.xlsx`). If LibreOffice is installed, it then recalculates them and compares the key cells with the Python results (`verify.py`, `checks.json`).

## Errata and questions

Errors in the book or in the code are listed in [`ERRATA.md`](ERRATA.md).
To report a new one, open an [issue](../../issues).

## How to cite

Use the **Cite this repository** button (top right), or the DOI badge of the Zenodo archive.

## License

Code: [MIT](LICENSE). Data and workbooks: CC BY 4.0.
