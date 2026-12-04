# RetailX — End-to-End Data Engineering Platform

## Project Overview

RetailX is an end-to-end Data Engineering project that demonstrates how retail data can be ingested, processed, stored, transformed, and presented through batch and streaming pipelines.

The project implements two data processing workflows:

1. **Batch Data Pipeline** — Processes historical retail datasets and generates analytical outputs.
2. **Streaming Data Pipeline** — Simulates real-time order events, publishes them to Kafka, processes them using Spark Structured Streaming, and stores the results in Delta Lake.

The project demonstrates practical Junior Data Engineer concepts, including ETL, API ingestion, incremental extraction, Kafka, Spark, data quality, cloud storage, data warehousing, and BI reporting.

---

## Architecture

### 1. Batch Data Pipeline

**Data Flow:**

Source CSV Files → Python/Pandas → AWS S3 → Data Processing → DuckDB Warehouse → BI Dashboard

Implementation:
- Generated retail datasets for customers, products, orders, payments, and shipping.
- Ingested raw datasets into Amazon S3.
- Performed data cleaning, transformations, joins, and validation using Pandas.
- Generated a processed retail orders dataset.
- Loaded processed data into DuckDB.
- Calculated business KPIs and category-level sales metrics.
- Created a dashboard using Matplotlib.

### 2. Streaming Data Pipeline

**Data Flow:**

Simulated Retail Application → FastAPI → Python API Consumer → Apache Kafka → Spark Structured Streaming → Delta Lake → BI Dashboard

Implementation:
- Developed a simulated retail application using FastAPI.
- Created REST API endpoints to generate and retrieve order events.
- Used Python Requests to extract events from the API.
- Implemented cursor-based incremental extraction.
- Used logging, request timeouts, and retry handling.
- Published order events to Apache Kafka using Aiven.
- Consumed Kafka events using Spark Structured Streaming in Databricks.
- Parsed and transformed incoming JSON events.
- Stored processed events in Delta Lake.
- Used checkpointing to support streaming recovery and track processed Kafka data.
- Performed data quality checks and enriched streaming data using product reference data.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and API integration |
| Pandas | Batch transformations |
| Requests | API data extraction |
| FastAPI | Simulated retail application |
| AWS S3 | Cloud object storage |
| Apache Kafka | Event streaming |
| Aiven | Managed Kafka service |
| PySpark | Distributed data processing |
| Databricks | Spark execution environment |
| Delta Lake | Processed streaming data storage |
| DuckDB | Analytical data warehouse |
| SQL | Data querying and analysis |
| Matplotlib | Dashboard visualisation |
| Git and GitHub | Version control and project storage |

---

## Batch Pipeline Results

The batch pipeline processed 1,000 retail orders.

| KPI | Result |
|---|---:|
| Total Orders | 1,000 |
| Total Revenue | ₹54,417,291 |
| Average Order Value | ₹54,417.29 |

### Batch Dashboard

![RetailX Batch Dashboard](architecture/retailx_bi_dashboard.png)

---

## Streaming Pipeline Results

The streaming pipeline successfully processed six order events in the demonstrated run.

| KPI | Result |
|---|---:|
| Total Orders | 6 |
| Total Revenue | ₹17,500 |
| Average Order Value | ₹2,916.67 |
| Duplicate Event IDs | 0 |
| Missing Event IDs | 0 |

The streaming events were enriched with product reference data and aggregated into category-level metrics.

### Combined Batch and Streaming Dashboard

![RetailX Combined Dashboard](architecture/retailx_combined_bi_dashboard.png)

---

## Data Engineering Practices Demonstrated

- Batch ETL processing.
- API-based data ingestion.
- Incremental extraction using cursors.
- Request timeout and retry handling.
- Kafka-based event ingestion.
- Structured Streaming.
- Delta Lake storage.
- Checkpoint-based streaming recovery.
- Data quality validation.
- Duplicate event ID checks.
- Data enrichment using reference datasets.
- Analytical aggregations and KPI generation.
- Git-based version control.

---

## Project Structure

```text
End-to-end Data Engineering Project/
│
├── 01_RetailX_Batch_Pipeline.ipynb
├── 02_RetailX_Streaming_Pipeline.ipynb
│
├── architecture/
│   ├── retailx_bi_dashboard.png
│   └── retailx_combined_bi_dashboard.png
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 03_RetailX_Spark_Streaming.ipynb
│
├── streaming_pipeline/
│   └── retailx_api.py
│
├── batch_pipeline/
├── sql/
├── tests/
├── docs/
│
└── .gitignore
```

---

## Running the Project

### Prerequisites

- Python
- Anaconda or Jupyter Notebook
- Git
- AWS account and S3 access
- Aiven Kafka account
- Databricks workspace

### Batch Pipeline

1. Clone the repository.
2. Install the required Python dependencies.
3. Configure AWS credentials.
4. Open `01_RetailX_Batch_Pipeline.ipynb`.
5. Execute the notebook cells in sequence.

### Streaming Pipeline

1. Configure the FastAPI application.
2. Start the API:

```bash
cd streaming_pipeline
uvicorn retailx_api:app --reload
```

3. Open the API documentation at:

```text
http://127.0.0.1:8000/docs
```

4. Configure the Aiven Kafka connection.
5. Execute `02_RetailX_Streaming_Pipeline.ipynb` to extract and publish events.
6. Open the Databricks workspace.
7. Configure Kafka connection credentials securely.
8. Execute `03_RetailX_Spark_Streaming.ipynb` to process Kafka events and write them to Delta Lake.

---

## Security and Configuration

- Do not commit Kafka passwords, cloud credentials, or private certificates.
- Keep sensitive configuration outside source code.
- Use environment variables or secure credential prompts for authentication.
- The Kafka CA certificate is excluded from Git tracking.

---

## Project Limitations

- The RetailX application is simulated using FastAPI; it is not a production retail application.
- The API currently uses in-memory storage, so its data resets when the application restarts.
- Databricks uses the `AvailableNow` trigger, which processes available events and terminates. It is not an always-running streaming job.
- The streaming dashboard represents a snapshot of the processed events, not a continuously refreshing dashboard.
- The datasets and streaming events are created for project demonstration purposes.

---

## Learning Outcomes

This project demonstrates practical understanding of:

- Designing batch and streaming data pipelines.
- Connecting cloud storage with data processing workflows.
- Extracting data from REST APIs.
- Integrating Kafka with Spark Structured Streaming.
- Processing and storing data using Delta Lake.
- Building analytical datasets and dashboards.
- Applying data quality and reliability practices.
- Managing project code using Git and GitHub.


## Automated Testing

The project includes automated data quality tests using Pytest.

### Validation checks
- Verifies that all required CSV files exist.
- Checks that datasets are not empty.
- Validates missing values.
- Detects duplicate rows.

### Run Tests

Install Pytest:

```bash
pip install pytest
```

Execute tests:

```bash
pytest -v
```

Expected result: 1 test passed.


**Repository:** [End-to-End Data Engineering Project](https://github.com/AbhayManhas26/end-to-end-data-engineering)


