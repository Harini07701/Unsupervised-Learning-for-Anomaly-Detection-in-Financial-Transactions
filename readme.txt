conda create -n anomoly_env python=3.9 -y

conda activate anomoly_env

python --version

python -m pip install --upgrade pip setuptools wheel

pip install -r requirements.txt

python model_training.py

python database.py

python app.py


python


>>> import sqlite3
>>> conn = sqlite3.connect("transactions.db")
>>> cursor = conn.cursor()
>>> cursor.execute("SELECT * FROM transactions")
<sqlite3.Cursor object at 0x000002765D9347A0>
>>> rows = cursor.fetchall()
>>> for row in rows:
...  print(row)
...
(1, 50000.0, 5000.0, 5000.0, 5000.0, 5000.0, 'Anomaly')
>>> conn.close()


python app.py


_________________________________






from dataset v1,v2,v3,v4 represents sensitive information regarding transaction 


we have considered the columns as Location, MerchantType, Amount, Time, Frequency



“V1 to V4 are anonymized PCA-based features derived from original transaction attributes to preserve confidentiality while retaining essential patterns for anomaly detection.”









