# datapilot-dio

[Português](README.md) | **English**

DataPilot shows sales reports on a website. It also has a chat that answers questions about the data.

This repository is the final challenge from the last class of the course "Santander - Dados com Python e IA" (Data with Python and AI). Professor Guilherme Carvalho presented the project that I developed.

The website is in Portuguese, so this page shows the Portuguese names with the English meaning.

# Note about the data

I did not find the sales.csv file that the professor mentioned in the video. So I used Claude to create a file with random data, and I added many rows to get a better result.

# How to install the dependencies

The project needs Python 3.11 or newer.

Run this command to install the dependencies:

```bash
pip install -e ".[dev]"
```

The dependencies and their versions are in the `pyproject.toml` file. The main ones are:
 - pandas: reads and prepares the sales data;
 - streamlit: creates the website and the pages;
 - plotly: creates the charts;
 - python-dotenv: reads the API key from the `.env` file;
 - openrouter: connects the chat to the AI model;
 - requests: makes requests on the internet.

# How to set up the chat

The chat uses OpenRouter and needs an API key. Create a file called `.env` in the main folder of the project and add your key:

```
OPENROUTER_API_KEY=your_key_here
```

You can also choose the model with the `OPENROUTER_MODEL` variable, but it is optional. Without it, the project uses `openrouter/free`.

Without the key, the dashboards work, but the chat gives an error. Do not put the `.env` file on GitHub, because the key is personal.

# Data processing

Do this step before you open the website, because the website uses the file that is created here.

The sales.csv file is stored on Google Drive. Run this command:

```bash
python src/preprocess.py
```

This script downloads the file, prepares the data and saves the result in a new file called `sales_processed.csv`, in the `data/processed` folder.

In this step, the script:
 - converts the date column;
 - creates the month, year and revenue columns (quantity x unit price);
 - makes the status text consistent;
 - removes duplicate rows.

# How to open the website

To open the website, run this command:

```bash
streamlit run main.py
```

It opens automatically in the browser.

The navigation menu has three pages:
 - Painel de relatórios (Reports dashboard): on this page you can see the total revenue, the number of orders, the average order value, the revenue by month, the top 5 products, the top 5 cities and the orders by sales channel. You can also filter by category to update the results.
 - Painel de relatórios mensal (Monthly reports dashboard): on this page you can see the total revenue, the number of orders, the average order value, the top 5 products, the top 5 cities and the orders by sales channel. You can also select the year and the month to see the charts.
 - Conversa com robô (Chat with the robot): on this page you can talk to the chat, and it explains the reports. In your question, you can say which categories you want to know about.

The dashboard results only include completed orders.

## Reports dashboard

This dashboard shows the best-selling products, the revenue, the channels that sold the most and the cities that bought the most.

![Dashboard with the metrics and the revenue by month](img/report_painel/painel1.png)

This part shows the revenue, the number of orders and the average value of each order. The chart shows the revenue by month.

![Dashboard charts](img/report_painel/painel2.png)

This part is below the previous one. It shows the 5 best-selling products, the 5 cities that bought the most and the orders by sales channel.

![Category filter](img/report_painel/filtro-categoria.png)

In this dropdown you can select one or more categories, and the report shows only their information. If you do not select a category, the report shows all of them.

### Video: using the category filter

This video shows how the dashboard page works and how to use the category filter.

![Dashboard video](img/report_painel/painel-graficos.gif)

## Monthly reports dashboard

This dashboard shows the report for the period that the user selects.

![Monthly dashboard with charts and metrics](img/report_painel_monthly/grafico_mensal.png)

Here you can see the data for the selected period.

![Year and month filter](img/report_painel_monthly/data_filtro.png)

Select the year and the month in the two dropdown fields to create the report. The year is required and the month is optional. Without the month, the dashboard shows the whole year.

### Video: using the year and month filter

This video shows how to create the report using the year and month filter.

![Monthly dashboard video](img/report_painel_monthly/painel-grafico-mensal.gif)

## Chat with the robot

This section has videos where I ask the chat different questions.

### General report

In this video, I asked for the general report, and the chat returned the data.

![General report](img/chat_painel/chat-relatorio-geral.gif)

### Report for the "Casa inteligente" (Smart home) category

In this video, I asked for the report for the "Casa inteligente" category, and the chat returned the data.

![Smart home category](img/chat_painel/chat-relatorio-casa-inteligente.gif)

### Question about a category that does not exist ("automotivo")

In this video, I asked for the report for the "automotivo" (automotive) category, which does not exist in the data. The chat says that it did not find the category and shows the general report.

![Automotive category](img/chat_painel/chat-relatorio-categoria-automotivo.gif)

### Best-selling products in the "Eletrodomésticos" (Home appliances) category

In this video, I asked which products sell the most in the "Eletrodomésticos" category, and the chat returned the list.

![Best-selling products in the home appliances category](img/chat_painel/chat-produtos-vendidos-eletrodomesticos.gif)
