import json
import boto3
import logging
import urllib.request
import urllib.error
from datetime import datetime

# Configure Logging (Standard for AWS CloudWatch)
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize AWS Client outside the handler (Best Practice for Connection Reuse)
s3_client = boto3.client('s3')

# Configuration
TARGET_URL = "https://api.fda.gov/drug/event.json?limit=100"
BUCKET_NAME = "healthcare-data-lake-ravinder-2026"  # Ensure this matches your S3 bucket name
RAW_FOLDER = "raw-data/"

def lambda_handler(event, context):
    """
    AWS Lambda function to ingest data from OpenFDA API and store it in S3.
    
    Trigger: Manual or Scheduled via EventBridge.
    Output: JSON file stored in S3 Raw Zone.
    """
    
    try:
        logger.info("Step 1: Initiating data fetch from OpenFDA API.")
        
        # 1. Fetch Data from API
        with urllib.request.urlopen(TARGET_URL) as response:
            if response.getcode() == 200:
                data = json.loads(response.read().decode())
                logger.info("Successfully fetched data from API.")
            else:
                raise Exception(f"API Request failed with status code: {response.getcode()}")

        # 2. Generate Unique Filename (Time-based partitioning)
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        file_key = f"{RAW_FOLDER}raw_data_{timestamp}.json"

        # 3. Upload to S3
        logger.info(f"Step 2: Uploading data to S3 Bucket: {BUCKET_NAME}")
        
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=file_key,
            Body=json.dumps(data),
            ContentType="application/json"
        )
        
        logger.info(f"Success: File uploaded to s3://{BUCKET_NAME}/{file_key}")

        # 4. Return Success Response
        return {
            'statusCode': 200,
            'body': json.dumps(f"Data ingestion successful. File: {file_key}")
        }

    except urllib.error.URLError as e:
        logger.error(f"Network/API Error: {e.reason}")
        return {
            'statusCode': 500,
            'body': json.dumps(f"API Error: {str(e.reason)}")
        }

    except Exception as e:
        logger.error(f"Internal Server Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps(f"Error: {str(e)}")
        }