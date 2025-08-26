1. Sales Prediction using AWS

This project is an end-to-end Machine Learning pipeline that predicts sales using historical data. It demonstrates how to deploy a model on AWS SageMaker and integrate it with Lambda, API Gateway, and SNS for real-time predictions.

2. Project Overview

Built a regression model to predict product sales.

Trained & deployed using Amazon SageMaker.

Exposed the model through API Gateway + Lambda for real-time inference.

Added SNS alerts and stored logs in CloudWatch/S3.

🛠3. Tech Stack

Programming: Python (Pandas, NumPy, Scikit-learn, XGBoost)

Cloud: AWS SageMaker, Lambda, API Gateway, S3, SNS

Tools: Jupyter Notebook, GitHub

4. Project Structure
 
aws-sales-prediction/
│── data/                 # Dataset (if public) or sample file
│── notebooks/            # Jupyter Notebooks (EDA, training, evaluation)
│── lambda_function.py    # AWS Lambda function code
│── requirements.txt      # Dependencies
│── README.md             # Project documentation

5. Workflow

Data Preprocessing → Cleaned and transformed dataset using Pandas.

Model Training → Trained ML model with SageMaker (XGBoost).

Deployment → Deployed model endpoint on SageMaker.

API Integration → Connected SageMaker endpoint to API Gateway via Lambda.

Notifications → Triggered Amazon SNS alerts for predictions above threshold.

Monitoring → Stored logs in CloudWatch / S3 for auditing.

6. Results

Achieved XX% accuracy / R² score (update with your metric).

Model deployed and tested successfully with real-time inputs via API Gateway.

7. How to Run

Clone the repo:

git clone https://github.com/Purnimavs-ak/aws-sales-prediction.git


Open Jupyter Notebook → run EDA & training scripts.

Deploy model to AWS SageMaker.

Use Postman/API Gateway to send inputs → receive predictions.

8. Key Learnings

Hands-on with AWS ML deployment pipeline.

Experience with end-to-end production workflow.

Skills in cloud, ML, and automation.

9. Links
    
- [GitHub Repo: AWS Sales Prediction](https://github.com/Purnimavs-ak/aws-sales-prediction)  
- LinkedIn Post: To be updated

10. Example API Request (via Postman)
json
{
  "Region": "Asia",
  "UnitsSold": 500,
  "UnitPrice": 120.5
}

11. Example Respomse
    
 { "prediction": 456.78
}

