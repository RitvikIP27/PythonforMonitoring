import boto3
from fastapi import FastAPI
app=FastAPI(title="DevOps Monitoring API", description="API for monitoring system information", version="1.0.0")

s3=boto3.resource('s3')
for i in s3.buckets.all():
    print(i.name)

FILE_NAME = r"C:\Users\Ritvik\Desktop\PythonForDevOps\PythonforMonitoring\firstscript.py"
BUCKET = "pythoncli-for-devops"
OBJECT_NAME = "API_FILE2"

@app.get("/upload")

def upload_file():

    # Upload the file
    s3_client = boto3.client('s3')

    response = s3_client.upload_file(FILE_NAME, BUCKET, OBJECT_NAME)
    return {
        "message": "File uploaded successfully",
        "file_name": FILE_NAME,
        "bucket": BUCKET,
        "object_name": OBJECT_NAME
    } # this one is static it is not fetched success from AWS as the function does not possess
# capability to return the success message from AWS S3. It is a static message that is returned after
#  the upload_file function is called, regardless of whether the upload was successful or not. To get
#  the actual success message from AWS S3, you would need to check the response from the upload_file method and return that instead.
 
