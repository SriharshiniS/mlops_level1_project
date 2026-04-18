🚀 MLOps Level 1 – ML Model Deployment with Flask & Docker
📌 Project Overview

This project demonstrates the end-to-end workflow of deploying a Machine Learning model using basic MLOps principles. It covers model training, API development using Flask, and containerization using Docker.

The goal is to build a simple yet production-oriented pipeline where a trained model is exposed via an API and can be accessed for real-time predictions.

🎯 Objectives
Build and train a machine learning model
Save and load the trained model
Develop a REST API using Flask
Accept input data in JSON format
Return predictions as JSON output
Containerize the application using Docker
🛠️ Tech Stack
Language: Python
ML Library: Scikit-learn
API Framework: Flask
Data Handling: Pandas
Model Serialization: Joblib
API Testing: Postman
Containerization: Docker
📂 Project Structure

mlops-level1-project/
│
├── app.py
├── model/
│ ├── train_model.py
│ ├── model.joblib
│
├── data/
│ ├── sample_data.csv
│
├── requirements.txt
├── Dockerfile
└── README.md

⚙️ Setup Instructions
1️⃣ Clone Repository

git clone <your-repo-link>
cd mlops-level1-project

2️⃣ Create Virtual Environment

python -m venv .venv

Activate environment:
.venv\Scripts\activate

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Train Model

cd model
python train_model.py

5️⃣ Run Flask API

python app.py

Open in browser:
http://127.0.0.1:5000/

🔗 API Usage
Endpoint

POST /predict

Sample Input (JSON)

{"age": 30, "income": 50000, "experience": 5}

Sample Output (JSON)

{"prediction": 1}

🧪 Testing the API
Use Postman or any API testing tool
Send POST request to:
http://127.0.0.1:5000/predict
🐳 Docker Setup
Build Image

docker build -t mlops-app .

Run Container

docker run -p 5000:5000 mlops-app

Access API at:
http://localhost:5000/

📊 Key Features
End-to-end ML pipeline (train → deploy → predict)
REST API integration
JSON input/output handling
Error handling in API
Docker-based deployment
📈 Future Enhancements
Migrate from Flask to FastAPI
Deploy to AWS / Azure
Add logging and monitoring
Implement authentication (JWT/API keys)
CI/CD pipeline integration
📌 Learning Outcomes
Understanding of MLOps fundamentals
Hands-on API development
Model deployment workflow
Containerization concepts

⭐ Acknowledgement

This project was developed as part of learning MLOps fundamentals and building practical deployment skills.

📄 License

This project is open-source and available for learning purposes.
