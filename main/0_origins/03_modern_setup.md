# 🛠️ Modern Python Setup

Gone are the days of managing global installations and breaking your system Python. The modern Python developer uses tools that prioritize **isolation** and **speed**.

## 1. The Editor: VS Code
Visual Studio Code (VS Code) is the industry standard.
*   **Extensions**: Install the "Python" extension by Microsoft.
*   **Debugger**: Built-in and powerful.
*   **Terminal**: Integrated right into your workspace.

## 2. The Package Manager: `uv`
We use **`uv`** (by Astral), a blazing fast replacement for `pip`, `poetry`, and `venv`.
*   **Speed**: Written in Rust, it's 10-100x faster than pip.
*   **Simplicity**: It manages Python versions, virtual environments, and dependencies in one tool.

### Installation
```bash
# MacOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 3. Virtual Environments (The "Box" Metaphor)
A **Virtual Environment** is a self-contained directory that contains a specific Python installation and a set of packages.
*   **Without venv**: You install libraries globally. Project A needs `pandas==1.0`, Project B needs `pandas==2.0`. Conflict! 💥
*   **With venv**: Project A has its own box. Project B has its own box. Peace. 🕊️

## 4. Quick Workflow with `uv`

**Initialize a project:**
```bash
uv init my-project
cd my-project
```

**Add a dependency (e.g., requests):**
```bash
uv add requests
# This automatically creates a virtual environment (.venv) and installs the package.
```

**Run a script:**
```bash
uv run hello.py
# Runs the script inside the project's virtual environment automatically.