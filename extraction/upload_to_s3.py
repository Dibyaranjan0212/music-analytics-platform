import boto3
import os
from dotenv import load_dotenv

# ---------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------

load_dotenv()

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")


# ---------------------------------------------------
# Create S3 Client
# ---------------------------------------------------

def create_s3_client():

    s3_client = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION
    )

    return s3_client


# ---------------------------------------------------
# Upload Single File
# ---------------------------------------------------

def upload_file_to_s3(
    s3_client,
    file_path,
    s3_key,
    bucket_name=S3_BUCKET_NAME
):

    try:

        s3_client.upload_file(
            file_path,
            bucket_name,
            s3_key
        )

        print(
            f"Uploaded Successfully:\n"
            f"s3://{bucket_name}/{s3_key}"
        )

    except Exception as e:

        print(f"Error Uploading File:\n{e}")


# ---------------------------------------------------
# Upload Bronze Data
# ---------------------------------------------------

def upload_bronze_data_to_s3():

    s3_client = create_s3_client()

    local_file_path = "data/raw/tracks/"

    for root, dirs, files in os.walk(local_file_path):

        for file in files:

            if file.endswith(".parquet"):

                file_path = os.path.join(root, file)

                relative_path = os.path.relpath(
                    file_path,
                    local_file_path
                )

                # Convert Windows paths to S3 paths
                relative_path = relative_path.replace("\\", "/")

                s3_key = f"bronze/tracks/{relative_path}"

                upload_file_to_s3(
                    s3_client,
                    file_path,
                    s3_key
                )


# ---------------------------------------------------
# Main
# ---------------------------------------------------

if __name__ == "__main__":

    print("\nStarting Bronze Layer Upload Pipeline...\n")

    upload_bronze_data_to_s3()

    print("\nBronze Layer Upload Completed Successfully!")