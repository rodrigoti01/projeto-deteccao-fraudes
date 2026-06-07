# Detecção de Anomalias em Transações de Cartão de Crédito

## Descrição

Este projeto utiliza técnicas de Machine Learning para detectar possíveis fraudes em transações de cartão de crédito.

Foi utilizado o conhecido dataset de detecção de fraudes em cartões de crédito, contendo mais de 284 mil transações financeiras realizadas por portadores de cartões europeus. O conjunto de dados é amplamente utilizado em estudos de Machine Learning e está hospedado pelo TensorFlow para fins educacionais e de pesquisa.

## Objetivo

Identificar transações anômalas que possam indicar fraudes utilizando algoritmos de detecção de anomalias.

## Tecnologias Utilizadas

* Python
* Pandas
* NumPY
* Scikit-learn
* Matplotlib


## Dataset

O projeto utiliza o dataset público de detecção de fraudes em cartões de crédito, amplamente utilizado na comunidade de Ciência de Dados e Machine Learning.

Fonte dos dados:

https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv

Características:
- Mais de 284 mil transações.
- Classes desbalanceadas.
- Transações normais e fraudulentas.
- Dados preparados para aplicações de Machine Learning.


## Metodologia

1. Carregamento dos dados.
2. Normalização dos valores das transações.
3. Separação entre variáveis independentes e variável alvo.
4. Treinamento do modelo Isolation Forest.
5. Identificação de anomalias.
6. Avaliação por meio de matriz de confusão e relatório de classificação.

## Estrutura do Projeto

- README.md: documentação do projeto.
- creditcard_fraud_detection.py: implementação da detecção de anomalias utilizando Isolation Forest.

## Autor

Rodrigo Pinheiro
