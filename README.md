# 📊 Análise de Vendas com Apache Spark (Olist)

Projeto de análise de dados utilizando Apache Spark e Python com dados reais do e-commerce brasileiro (Olist).

---

## 🚀 Objetivo

Processar e analisar dados de pedidos para identificar as categorias de produtos com maior volume de vendas.

---

## 🛠️ Tecnologias

- Python
- Apache Spark (PySpark)
- Pandas

---

## 📂 Dataset

Dataset público da Olist (e-commerce brasileiro), contendo informações de pedidos, produtos e pagamentos.

---

## 🔄 Pipeline

1. Leitura dos dados CSV
2. Junção de tabelas (orders + order_items + products)
3. Agregação de vendas por categoria
4. Ordenação das categorias com maior faturamento
5. Exportação do resultado para CSV

---

## 📊 Resultado

Top categorias com maior volume de vendas:

- beleza_saude
- relogios_presentes
- cama_mesa_banho
- esporte_lazer

Arquivo gerado:

```
output/resultado.csv
```

---

## ▶️ Como executar

```bash
pip install -r requirements.txt
python src/pipeline.py
```

---

## 💡 Insights

- Categorias de saúde e bem-estar lideram em faturamento
- Produtos de presente e decoração também possuem alta demanda

---

## 📌 Autor

Luan Ortega
