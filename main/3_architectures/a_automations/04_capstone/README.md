# Capstone: Automated Data Pipeline 🚀

This project is the culmination of the **Automations Layer**. It combines everything you've learned about file management, data processing, and system tasks into a single, production-grade application.

## 🏗️ Project Architecture

We've moved from a single script to a **Modular Package Structure**. This is how real-world Python applications are built.

- **`main.py`**: The entry point. It sets up the environment and runs the show.
- **`pipeline/`**: The core package.
    - **`config.py`**: Pydantic-based configuration (Layer 2 Module 07).
    - **`models.py`**: Data validation schemas.
    - **`tasks.py`**: Reusable automation tasks (Archive, Cleanup, Checks).
    - **`engine.py`**: The "brain" that orchestrates the flow.

## 📊 Pipeline Flow

```mermaid
graph TD
    A[main.py] --> B[Pipeline Engine]
    B --> C{Health Check}
    C -->|Fail| D[Abort & Log]
    C -->|Pass| E[Extract CSV Files]
    E --> F[Transform & Validate]
    F --> G[Load to JSON]
    G --> H[Archive Files]
    H --> I[Cleanup Old Archives]
```

## 🎯 Key Learning Outcomes

1.  **Separation of Concerns**: Each file has ONE job (Single Responsibility Principle).
2.  **Schema Validation**: Ensuring data is 100% correct before processing.
3.  **Auditability**: Tracking every step in a log file for later troubleshooting.
4.  **Configuration**: Moving hardcoded paths into a central config file.

## 🚀 Running the Demo

```bash
cd main/3_architectures/a_automations/04_capstone
python main.py
```

Check the generated `capstone_demo/` folder to see the pipeline in action!
