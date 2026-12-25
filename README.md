# Databricks E-commerce Data Engineering Project

An end-to-end e-commerce data engineering project built using **Databricks, PySpark, Spark SQL, Delta Lake, and GitHub Actions**.

## 1. Project Overview

This project demonstrates the development of a scalable data engineering pipeline that processes e-commerce data through the Medallion Architecture (Bronze, Silver, and Gold).

The pipeline handles raw data ingestion, data cleansing, data quality validation, incremental processing, dimensional modeling, analytical transformations, workflow orchestration, and CI/CD deployment.

## 2. Architecture

```text
E-commerce Source Data
        |
        v
   Bronze Layer
   (Raw Ingestion)
        |
        v
   Silver Layer
(Cleansing & Validation)
        |
        v
    Gold Layer
(Dimensional Modeling)
        |
        v
 Analytics & Reporting
```

## 3. Technologies Used

| Technology               | Purpose                               |
| ------------------------ | ------------------------------------- |
| Databricks               | Data engineering platform             |
| PySpark                  | Distributed data processing           |
| Spark SQL                | Data transformations and analytics    |
| Delta Lake               | Reliable storage and MERGE operations |
| Auto Loader              | Incremental data ingestion            |
| Unity Catalog            | Data governance                       |
| Lakeflow Jobs            | Workflow orchestration                |
| GitHub                   | Version control                       |
| GitHub Actions           | CI/CD automation                      |
| Databricks Asset Bundles | Deployment management                 |
| Pytest                   | Unit testing                          |

## 4. Medallion Architecture

### Bronze Layer

- Ingest raw customer, product, order, payment, and delivery data.
- Implement batch and incremental ingestion.
- Use Auto Loader for incremental file ingestion.

### Silver Layer

- Perform data cleansing and standardization.
- Remove duplicate records.
- Handle null values and invalid records.
- Implement data quality validations.
- Apply SCD Type 1 and Type 2.
- Implement incremental processing using `foreachBatch()` and Delta MERGE.

### Gold Layer

- Build dimension tables:
  - dim_customer
  - dim_product
  - dim_date
  - dim_payment
  - dim_delivery
- Build the fact_sales table.
- Create analytical aggregations for reporting.

## 5. Advanced Implementations

- Window functions and advanced SQL queries.
- Incremental data processing.
- Delta Lake MERGE operations.
- Spark performance optimization.
- Automated data pipeline orchestration.
- CI/CD using GitHub Actions.
- PySpark unit testing using Pytest.

## 6. Repository Structure

```text
databricks-ecommerce-project/
│
├── Notebooks/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   └── incremental/
│
├── Workflows/
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── databricks.yml
└── README.md
```

## 7. CI/CD Implementation

**Continuous Integration (CI)**

- Validate project changes.
- Execute automated tests using Pytest.
- Run tests through GitHub Actions.

**Continuous Deployment (CD)**

- Authenticate with Databricks using a service principal.
- Validate Databricks Asset Bundles.
- Deploy project notebooks to the Databricks workspace.

## 8. Project Outcome

Developed an end-to-end data engineering pipeline that transforms raw e-commerce data into analytics-ready datasets using Databricks and Apache Spark, with incremental processing, data quality validation, workflow orchestration, automated testing, and CI/CD deployment.                


## 9.Architecture diagram
<img width="2384" height="2148" alt="image" src="https://github.com/user-attachments/assets/9e0bebc6-3cbe-4e7b-b57f-3cc4511f5a82" />
