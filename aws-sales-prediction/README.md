# AWS Sales Prediction Project

This project demonstrates a **Sales Prediction API** using AWS services.

## Contents
- `PROJECT_SUMMARY.md` → High-level project explanation
- `lambda_function.py` → AWS Lambda function code
- `postman_collection/` → Postman collection to test the API

## How it works
1. Model trained & deployed using **Amazon SageMaker**
2. API endpoint created using **API Gateway**
3. Lambda function used to invoke the model
4. Postman collection to test predictions

## Example API Request (via Postman)
```json
{
  "Region": "Asia",
  "UnitsSold": 500,
  "UnitPrice": 120.5
}

Example Response

{
  "prediction": 456.78
}