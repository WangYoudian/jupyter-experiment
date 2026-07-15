# Experiment 01: Custom Jupyter Kernel with Separate uv Environment

## Goal

Replace Jupyter's default `python3` kernel with a custom kernel backed by a **different uv-managed virtual environment**. This lets you:

- Keep the notebook runtime (Jupyter server, UI) in one venv
- Run notebook code in a **separate, isolated** venv with different packages
- Avoid conflicts between Jupyter dependencies and experiment dependencies

## How it works

```
┌───────────────────────────────────────────────────────────┐
│  .venv-ex01-runtime/  (uv)                                │
│  ├─ jupyter, notebook, ipykernel                          │
│  ├─ share/jupyter/kernels/python3       (→ custom-kernel) │
│  └─ share/jupyter/kernels/custom-kernel (→ custom-kernel) │
│                                                           │
│  .venv-ex01-custom-kernel/  (uv)                               │
│  └─ ipykernel, numpy                                      │
│     ▲ BOTH kernel specs point here via kernel.json        │
└───────────────────────────────────────────────────────────┘
```

🔑 **Key design choices:**
- Kernel specs are registered **inside the runtime venv** (`--prefix=.venv-ex01-runtime`) — no global `~/Library/Jupyter/kernels/` pollution.
- The `python3` kernel **overrides** ipykernel's built-in native fallback. See the notebook for the full debugging story.

## Setup steps (already done)

```bash
# 1. Create & populate runtime venv
uv venv .venv-ex01-runtime
uv pip install --python .venv-ex01-runtime jupyter notebook ipykernel

# 2. Create & populate custom kernel venv
uv venv .venv-ex01-custom-kernel
uv pip install --python .venv-ex01-custom-kernel ipykernel numpy

# 3. Register custom kernel under the runtime venv
.venv-ex01-custom-kernel/bin/python -m ipykernel install \
  --prefix=.venv-ex01-runtime \
  --name=custom-kernel \
  --display-name="Python (Custom Kernel)"

# 4. Override the default python3 kernel to also point to custom-kernel
#    (This prevents ipykernel's built-in native fallback from appearing)
.venv-ex01-custom-kernel/bin/python -m ipykernel install \
  --prefix=.venv-ex01-runtime \
  --name=python3 \
  --display-name="Python 3 (→ Custom Kernel)"
```

## Verifying

Run `.venv-ex01-runtime/bin/jupyter kernelspec list` to see both kernels. Both point to `.venv-ex01-custom-kernel/bin/python` — the native "Python 3 (ipykernel)" fallback is fully overridden.

## How the override works

The `python3` kernel isn't just a file you can delete. `jupyter_client.KernelSpecManager` has a built-in fallback:

```python
if self.ensure_native_kernel and "python3" not in d:
    from ipykernel.kernelspec import RESOURCES
    d["python3"] = RESOURCES  # programmatic, no kernel.json
```

It generates the kernel spec **on the fly** from `ipykernel.kernelspec.get_kernel_dict()`. Deleting `share/jupyter/kernels/python3/` does nothing because there's nothing to delete.

The fix: register a file-based `python3` kernel spec in the same directory. File discovery runs **before** the native fallback, so the fallback never fires.
