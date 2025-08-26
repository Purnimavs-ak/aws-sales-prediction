AWS SageMaker Prediction API – Project Summary

1. Objective

   Deploy a Machine Learning model on AWS SageMaker and expose it through a REST API (API Gateway) that:

*  Accepts input from clients (e.g., Postman)

*  Invokes the SageMaker model for predictions

*  Sends success/failure notifications via Amazon SNS (email alerts)


2. Architecture Overview
Flow:

1. API Gateway → receives POST request at /predict.

2. Lambda Function → processes request, encodes inputs, calls SageMaker.

3. SageMaker Real-Time Endpoint → runs the ML model and returns predictions.

4. Lambda Function → sends result back to API Gateway and triggers SNS alert.

5. Amazon SNS → sends success or failure email.


3. AWS Components Used

   Service	             Purpose

   Amazon S3	             (Earlier step) Storage for training data/model artifacts.
   Amazon SageMaker	     Hosts deployed ML model as a real-time endpoint.
   AWS Lambda	             Middleware to process input, call SageMaker, send alerts.
   Amazon API Gateway	     Public API endpoint to receive requests.
   Amazon SNS	             Email notifications for predictions/errors.
   CloudWatch	             Logs for Lambda executions and errors.

4. Endpoint & Lambda Setup

   API URL:

   https://052la2kop0.execute-api.ap-south-1.amazonaws.com/prod/predict

   Lambda Function Name: invoke-sagemaker-model

   Environment Variables in Lambda:

   SAGEMAKER_ENDPOINT → Name of your SageMaker endpoint

   SNS_TOPIC_ARN → ARN of SNS topic for email alerts

5. Postman Request Example

   Method: POST

   URL:

   https://052la2kop0.execute-api.ap-south-1.amazonaws.com/prod/predict


Headers:

Content-Type: application/json
