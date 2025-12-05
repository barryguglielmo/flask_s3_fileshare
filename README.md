this is a repo for pulling and pushing to s3 from a flask web app


# Replace these with your actual details (default are below and set in code)
export S3_BUCKET_NAME="flask-upload-bucket"
export S3_REGION="us-east-1"

keys.json
<code>
{
    "keys": [
        "report_Q1.xlsx",
        "images/logo.png",
        "backup/old_file.txt"
    ]
}
</code>
<code>
# Assuming you saved the keys above to keys.json
curl -X POST \
  -H "Content-Type: application/json" \
  -d @keys.json \
  http://127.0.0.1:5000/zip_download \
  -o s3_archive.zip
</code>