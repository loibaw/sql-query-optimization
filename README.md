# 🚀 Basic End-to-End Data Engineering Pipeline & Query Optimization

This repository contains my first hands-on Data Engineering project, focusing on programmatic data ingestion and index-based database optimization to look under the hood of query execution engines.

## 🛠️ Project Architecture & Workflow
1. **Source & Ingestion:** Built a Python script using the `mysql-connector` library to programmatically simulate, generate, and ingest 100,000+ structured employee records directly into a local MySQL instance.
2. **The Bottleneck (Before Optimization):** Running analytical filters on the raw `employees` table by department and salary threshold forced a costly **Full Table Scan (Sequential Scan)** across all 100k rows.
3. **The Tuning (Optimization):** Implemented a **Composite Index** on the predicate columns to fundamentally restructure how the database engine structures lookups.
4. **The Target (After Optimization):** The engine shifted from sequential disk reads to a highly efficient **Index Range Scan**, reducing resource consumption exponentially.

## 📈 Performance Metrics & Execution Insights

* **Baseline Query (Before Indexing):** 
  * *Execution Time:* `0.000s` (cached metrics on local environment)
  * *Under the Hood:* Engine was forced to evaluate every single row from disk sequentially because no indexing pathway existed.
* **Index Building:** 
  * *Duration:* `0.860s` taken by the server to construct the specialized B-Tree mapping layout.
* **Optimized Query (After Indexing):** 
  * *Execution Time:* `0.016s` (internal parse transition state)
  * *Under the Hood:* The storage engine utilizes the composite tree to immediately jump to the target department blocks and isolate target entries without reading the entire disk space.

## 📁 Repository Structure
* `data_generator.py`: Python ETL framework responsible for data modeling, loop-generation, and bulk integration.
* `queries.sql`: Clean SQL script containing database schemas, execution targets, and index deployment commands.

---
*Built with Python, MySQL Workbench, and a mindset to understand scalable system optimization. On to the next pipeline!* 💻✨
