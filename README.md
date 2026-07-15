# Jupyter Experiments with uv

This project uses [uv](https://docs.astral.sh/uv/) to manage multiple Python virtual environments for Jupyter experiments.

## Structure

```
.
├── pyproject.toml              # uv dependency groups
├── .venv-runtime/              # Runtime env — jupyter + notebook
├── .venv-custom-kernel/        # Custom kernel env
└── experiments/
    └── 01-custom-kernel/       # First experiment
```

## Setup

```bash
# 1. Create runtime environment
uv venv .venv-runtime
uv pip install --python .venv-runtime jupyter notebook ipykernel

# 2. Create custom kernel environment
uv venv .venv-custom-kernel
uv pip install --python .venv-custom-kernel ipykernel numpy

# 3. Register custom kernel
.venv-custom-kernel/bin/python -m ipykernel install --user --name=custom-kernel --display-name="Python (Custom)"

# 4. Launch Jupyter
.venv-runtime/bin/jupyter notebook
```
