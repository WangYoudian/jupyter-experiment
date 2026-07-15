# Jupyter Experiments with uv

This project uses [uv](https://docs.astral.sh/uv/) to manage multiple Python virtual environments for Jupyter experiments.

## Structure

```
.
├── pyproject.toml              # uv dependency groups
├── .venv-ex01-runtime/         # Runtime env — jupyter + notebook
├── .venv-ex01-custom-kernel/   # Custom kernel env
└── experiments/
    └── 01-custom-kernel/       # First experiment
```

## Setup

```bash
# 1. Create runtime environment
uv venv .venv-ex01-runtime
uv pip install --python .venv-ex01-runtime jupyter notebook ipykernel

# 2. Create custom kernel environment
uv venv .venv-ex01-custom-kernel
uv pip install --python .venv-ex01-custom-kernel ipykernel numpy

# 3. Register custom kernel
.venv-ex01-custom-kernel/bin/python -m ipykernel install --user --name=custom-kernel --display-name="Python (Custom)"

# 4. Launch Jupyter
.venv-ex01-runtime/bin/jupyter notebook
```
