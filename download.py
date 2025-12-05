import boto3
import botocore
import os

def download_file_from_s3(bucket_name, s3_file_key, local_file_path):
    """
    Downloads a single file from an S3 bucket.

    Args:
        bucket_name (str): The name of the S3 bucket.
        s3_file_key (str): The key (path/filename) of the file in S3.
        local_file_path (str): The path to save the file locally.
    """
    # Create an S3 client object
    # The client object is stored in the variable 'client'
    client = boto3.client(
        's3',
        aws_access_key_id=os.getenv('aws_access_key_id'),
        aws_secret_access_key=os.getenv('aws_secret_access_key'),
        region_name=os.getenv('aws_region')
    )

    print(f"Attempting to download {s3_file_key} from bucket {bucket_name}...")

    try:
        # 🐛 FIX: Changed 's3' to 'client' to match the variable name above
        client.download_file(bucket_name, s3_file_key, local_file_path)
        print(f"✅ Download successful! File saved to: {local_file_path}")

    except botocore.exceptions.ClientError as e:
        if e.response['Error']['Code'] == "404":
            print(f"❌ Error: The file {s3_file_key} was not found in bucket {bucket_name}.")
        elif e.response['Error']['Code'] == "403":
            print(f"❌ Error: Access denied. Check your AWS credentials and bucket permissions.")
        else:
            print(f"❌ An unexpected error occurred: {e}")
    except Exception as e:
        print(f"❌ A general error occurred during download: {e}")

# --- Example Usage (Replace with your own information) ---
# NOTE: Use your own, authorized bucket name and file paths.
# The placeholder values below are for demonstration only.
MY_BUCKET_NAME = 'flask-upload-bucket-easy-pick'
S3_OBJECT_KEY = 'test_folder.zip' # The full path to the file in S3
LOCAL_SAVE_PATH = 'download.zip' # Where the file will be saved locally

download_file_from_s3(MY_BUCKET_NAME, S3_OBJECT_KEY, LOCAL_SAVE_PATH)