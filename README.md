# Enterprise Lakehouse Migration Simulator

## Project Overview

This project simulates a real-world enterprise migration from legacy ETL pipelines to a modern Databricks Lakehouse architecture using **PySpark**, **Delta Lake**, **Databricks Workflows**, and **Bronze-Silver-Gold (Medallion) design**.

It is inspired by production-style data engineering environments where existing legacy jobs are modernized into scalable Spark pipelines with parameterized execution, data quality checks, audit logging, reject handling, and incremental processing patterns.

<img width="856" height="449" alt="image" src="https://github.com/user-attachments/assets/d404f809-aa70-4b30-859d-662bf575e648" />

---

## Business Problem

Many enterprises still run legacy ETL tools for batch ingestion and transformations. As data volume grows, organizations migrate these workloads to cloud-native lakehouse platforms.

This project demonstrates how such pipelines can be re-engineered into Databricks using modular notebook jobs and scalable PySpark transformations.

---

## Architecture

```text
Source Landing Data
      ↓
Bronze Layer (Raw Ingestion)
      ↓
Silver Layer (Validated + Merged Data)
      ↓
Gold Layer (Business Aggregates / KPIs)
```

### Layers

* **Bronze** → Raw source ingestion with metadata columns
* **Silver** → Cleansed data, DQ checks, merge/upsert logic
* **Gold** → Reporting-ready aggregated tables

---

## Tech Stack

* Databricks
* PySpark
* Spark SQL
* Delta Lake
* Databricks Workflows / Jobs
* GitHub Integration
* SQL
* Medallion Architecture

---

## Key Features

### 1. Parameterized Job Execution

Runtime widgets used for scheduler-driven execution:

```python
dbutils.widgets.text("run_id", "1001")
RUN_ID = dbutils.widgets.get("run_id")
```

---

### 2. Bronze Raw Ingestion

* Reads landing/source data
* Adds:

  * `run_id`
  * `ingestion_ts`
* Appends historical raw data

---

### 3. Silver Validation + Merge

Implements:

* Schema standardization
* Type casting
* Null checks
* Invalid amount checks
* Reject data capture
* Upsert / Merge into target table

---

### 4. Reject Handling

Invalid records stored separately with lineage fields:

* `run_id`
* `reject_ts`
* `reject_reason`

---

### 5. Gold Reporting Layer

Builds daily business KPIs such as:

* order count
* total revenue
* customer activity summaries

---

### 6. Audit Logging

Tracks pipeline execution metadata:

* run_id
* job_name
* layer
* source_count
* target_count
* reject_count
* status
* created_ts

---

### 7. Workflow Orchestration

Databricks Workflow executes dependent tasks:

```text
Bronze → Silver → Gold
```

---

## Project Structure

```text
enterprise-lakehouse-migration-simulator/
│── setup/
│   └── 01_setup_tables.py
│
│── data_generation/
│   └── 02_generate_fake_data.py
│
│── bronze/
│   └── bronze_orders_ingestion.py
│
│── silver/
│   └── silver_orders_merge.py
│
│── gold/
│   └── gold_daily_sales.py
│
│── common/
│   └── dq_engine.py
│
└── README.md
```

---

## Sample Pipeline Flow

### Example Run

```text
run_id = 1001
```

### Workflow Tasks

1. Generate landing data
2. Bronze ingestion
3. Silver merge + rejects
4. Gold KPI build
5. Audit logging

---

## Sample SQL Validation

```sql
SELECT * FROM workspace.gold.daily_sales;

SELECT * FROM workspace.metadata.job_audit;

SELECT * FROM workspace.bronze.orders_rejects;
```

---

## Real-World Concepts Demonstrated

* Legacy ETL modernization
* Batch pipeline orchestration
* Data quality framework
* Medallion architecture
* Delta merge patterns
* Historical raw retention
* Reject lineage handling
* Production audit logging

---

## Future Enhancements

Planned next versions:

* SCD Type 2 dimensions
* Incremental watermark processing
* Structured Streaming pipelines
* Airflow orchestration
* AWS S3 data lake integration
* Snowflake warehouse serving layer
* CI/CD deployment pipeline
* Performance tuning with OPTIMIZE / ZORDER

---

## Why This Project

This project was built to simulate practical enterprise data engineering experience beyond tutorial examples and demonstrate production-style implementation patterns.

---

