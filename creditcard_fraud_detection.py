import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix

# Carregar dataset
url = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
df = pd.read_csv(url)

# Normalizar valores das transações
df['Amount'] = StandardScaler().fit_transform(df[['Amount']])

# Separar atributos e classe
X = df.drop('Class', axis=1)
y = df['Class']

# Modelo de detecção de anomalias
modelo = IsolationForest(
    n_estimators=100,
    contamination=0.00172,
    random_state=42
)

# Treinamento
modelo.fit(X)

# Previsões
predicoes = modelo.predict(X)

# Converter para formato da coluna Class
predicoes = [1 if x == -1 else 0 for x in predicoes]

# Avaliação
print("Matriz de Confusão:")
print(confusion_matrix(y, predicoes))

print("\nRelatório de Classificação:")
print(classification_report(y, predicoes))
