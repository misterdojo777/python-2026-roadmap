# Module 02: Data Processing & ETL 📊

Learn how to build reliable data pipelines that transform raw, messy inputs into structured, valuable information. This module covers the **ETL** (Extract, Transform, Load) pattern.

## 🚀 Learning Path

1.  **`01_csv_to_json.py`**: The basics of moving data between formats.
2.  **`02_data_cleaner.py`**: Functional programming patterns for cleaning and normalizing strings and numbers.
3.  **`03_validated_pipeline.py`**: Use **Pydantic** (from Layer 2) to build a robust validation layer for your data.
4.  **`04_etl_service.py`**: A complete, reusable Object-Oriented service with reporting and aggregation capabilities.

## 📊 The ETL Workflow

```mermaid
graph TD
    A[Raw Source: CSV/JSON] --> B{Extract}
    B --> C{Transform & Clean}
    C --> D{Validate}
    D -->|Invalid| E[Error Log]
    D -->|Valid| F[Load to Sink]
    F --> G[Aggregate & Report]
```

## 🛠️ Key Concepts

- **Extraction**: Reading safely from different file formats.
- **Normalization**: Ensuring strings (names, emails) follow a consistent format.
- **Validation**: Using schemas to ensure data integrity.
- **Aggregation**: Summarizing data (e.g., counting by category).
- **Resilience**: Designing pipelines that don't crash on the first error.

## 🎯 Challenges

Check the bottom of each file for a "Challenge" task to apply what you've learned!
