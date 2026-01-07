# Unsupervised Financial Transaction Anomaly Detection

## Project Overview
This project focuses on detecting anomalous or suspicious financial transactions using unsupervised machine learning techniques. Since most real-world financial datasets are unlabeled, the system identifies unusual patterns without prior fraud labels. The objective is to enhance early fraud detection and minimize financial risks.

## Objectives
- Automatically detect abnormal financial transactions  
- Work effectively with unlabeled datasets  
- Reduce false positives using anomaly scoring  
- Provide a scalable and efficient detection system  

## Methodology
1. Data collection and preprocessing  
2. Feature scaling using StandardScaler  
3. Training unsupervised learning models  
4. Generating anomaly scores  
5. Classifying transactions as normal or anomalous  
6. Visualizing and analyzing results  

## Algorithms Used
- Isolation Forest  
  Isolates anomalies using random partitioning and performs efficiently on large datasets  

- Local Outlier Factor (LOF)  
  Identifies anomalies based on local density deviations  

- One-Class SVM (optional)  
  Learns a decision boundary around normal data points  

## Dataset
- Financial transaction dataset (synthetic or real-world inspired)  
- Key features include:
  - Transaction amount  
  - Transaction frequency  
  - Time-based attributes  
  - Account-related details  

Note: The dataset does not contain labeled fraud information.

## Technologies Used
- Python  
- Flask  
- Scikit-learn  
- Pandas and NumPy  
- Matplotlib  
- HTML and CSS  

## Output
- Detection of anomalous transactions  
- Anomaly score analysis  
- Graphical visualization of results  
- Web-based dashboard for transaction monitoring  

## How to Run the Project
1. Clone the repository  
   ```bash
   https://github.com/Harini07701/Unsupervised-Learning-for-Anomaly-Detection-in-Financial-Transactions
