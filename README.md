# Python for Data Science Engineering

A structured set of Python exercises covering core language features, array and image processing, tabular data analysis, object-oriented programming, decorators, and closures. Exercise directories have been flattened into numbered module folders; colliding exercise filenames carry numeric suffixes.

## Modules

- `00_python_foundations/`: Python basics, functions, typing, filters, and the `ft_package` sample package.
- `01_array_image_processing/`: NumPy arrays, BMI calculations, slicing, and image transformations. `load_image.py` is the shared implementation; two distinct historical variants remain as `load_image_1.py` and `load_image_2.py`.
- `02_data_tables_eda/`: CSV loading, life expectancy and population tables, and projections. Identical CSV loaders are shared as one module after deduplication.
- `03_oop_and_design_patterns/`: classes, inheritance, calculator exercises, and the diamond inheritance example. The repeated `S1E9.py` source is identical across exercises and is shared as `s1_e9.py`.
- `04_decorators_and_closures/`: statistics, closures, call limits, and dataclasses.

## Setup

Install dependencies with `python -m pip install -r requirements.txt`. Run an exercise from its module directory with `python <script_name>.py`. Some original exercises expect external CSV or image input files; pass the appropriate file path where supported.

The sample package can be installed from its project directory:

```bash
cd 00_python_foundations/ft_package
python -m pip install .
```

Then use `from ft_package import count_in_list`.
