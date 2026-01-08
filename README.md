# End-to-End Serverless Data Pipeline on AWS 

Hi! This is my personal project where I built a fully automated ETL pipeline using AWS Cloud.
I wanted to understand how data engineering works in the real world, so I created this system to fetch and analyze medicine side-effects data from the **OpenFDA API**.

The best part? It is 100% Serverless (No EC2 managed).

## 🛠️ Architecture & Tools
* **Python (AWS Lambda):** Wrote a script to automatically fetch data from the API.
* **Amazon S3:** Used as a Data Lake to store both Raw (JSON) and Processed (Parquet) data.
* **AWS Glue:** Created an ETL job to clean the data and convert it into Parquet format (for faster queries).
* **Amazon Athena:** Ran SQL queries to analyze the data directly from S3.

## 🚀 What I accomplished
* Built a pipeline that takes data from an API and makes it ready for analytics.
* Optimized storage by converting heavy JSON files into efficient Parquet format.
* **Result:** Successfully queried the data to find medicines that have "Headache" as a side effect.

*(You can check the screenshots folder in this repo to see the actual results from the AWS Console)*
