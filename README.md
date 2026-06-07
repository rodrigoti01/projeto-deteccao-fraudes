# Detecção de Anomalias em Transações de Cartão de Crédito

## Descrição

Este projeto utiliza técnicas de Machine Learning para detectar possíveis fraudes em transações de cartão de crédito.

Foi utilizado o dataset público disponibilizado pelo TensorFlow, contendo mais de 280 mil transações financeiras, com uma pequena porcentagem de transações fraudulentas.

## Objetivo

Identificar transações anômalas que possam indicar fraudes utilizando algoritmos de detecção de anomalias.

## Tecnologias Utilizadas

* Python
* Pandas
* Scikit-Learn
* Isolation Forest

## Dataset

Fonte dos dados:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

## Metodologia

1. Carregamento dos dados.
2. Normalização dos valores das transações.
3. Separação entre variáveis independentes e variável alvo.
4. Treinamento do modelo Isolation Forest.
5. Identificação de anomalias.
6. Avaliação por meio de matriz de confusão e relatório de classificação.

## Estrutura do Projeto

* README.md
* creditcard_fraud_detection.py

## Autor

Rodrigo Pinheiro
