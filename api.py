
from fastapi import FastAPI
from firstscript import get_system_info
app=FastAPI(title="DevOps Monitoring API", description="API for monitoring system information", version="1.0.0")

@app.get("/get_system_info")
def get_system_info_endpoint():
    return get_system_info()
def hello():# @ is a decoratro callign the fuction this api is calling get http method on the fuction
    return {"message": "Hello, World!"}

