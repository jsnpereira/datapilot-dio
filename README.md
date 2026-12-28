# datapilot-dio

**Português** | [English](README.en.md)

O DataPilot mostra relatórios de vendas em um site e tem um chat que responde perguntas sobre os dados.

Este repositório é o desafio final da última aula do curso "Santander - Dados com Python e IA". O professor Guilherme Carvalho apresentou o projeto que eu desenvolvi.

# Observação sobre os dados

Não encontrei o arquivo sales.csv que o professor mencionou no vídeo. Por isso, gerei um arquivo com dados aleatórios usando o Claude e acrescentei muitas linhas para ter um resultado melhor.

# Como instalar as dependências

O projeto precisa do Python 3.11 ou mais novo.

Execute este comando para instalar as dependências:

```bash
pip install -e ".[dev]"
```

As dependências e as versões estão configuradas no arquivo `pyproject.toml`. As principais são:
 - pandas: lê e trata os dados de vendas;
 - streamlit: cria o site e as páginas;
 - plotly: cria os gráficos;
 - python-dotenv: lê a chave de API do arquivo `.env`;
 - openrouter: conecta o chat com o modelo de IA;
 - requests: faz requisições na internet.

# Como configurar o chat

O chat usa o OpenRouter e precisa de uma chave de API. Crie um arquivo chamado `.env` na pasta principal do projeto e coloque a sua chave:

```
OPENROUTER_API_KEY=sua_chave_aqui
```

Também é possível escolher o modelo com a variável `OPENROUTER_MODEL`, mas ela é opcional. Sem ela, o projeto usa o `openrouter/free`.

Sem a chave, os painéis funcionam, mas o chat dá erro. Não coloque o arquivo `.env` no GitHub, porque a chave é pessoal.

# Tratamento de dados

Faça esta etapa antes de abrir o site, porque ele usa o arquivo que é criado aqui.

O arquivo sales.csv está armazenado no Google Drive. Execute este comando:

```bash
python src/preprocess.py
```

Esse script baixa o arquivo, trata os dados e salva o resultado em um novo arquivo, chamado `sales_processed.csv`, na pasta `data/processed`.

No tratamento, o script:
 - converte a coluna de data;
 - cria as colunas mês, ano e receita (quantidade x preço unitário);
 - padroniza o texto do status;
 - remove as linhas duplicadas.

# Como abrir o site

Para abrir o site, execute este comando:

```bash
streamlit run main.py
```

Ele abre automaticamente no navegador.

O menu de navegação tem três páginas:
 - Painel de relatórios: nessa página você vê a receita total, a quantidade de pedidos, o ticket médio, a receita por mês, os 5 produtos mais vendidos, as 5 cidades que mais compraram e os pedidos por canal. Também pode filtrar por categoria para recalcular os resultados.
 - Painel de relatórios mensal: nessa página você vê a receita total, a quantidade de pedidos, o ticket médio, os 5 produtos mais vendidos, as 5 cidades que mais compraram e os pedidos por canal. Também pode selecionar o ano e o mês para ver os gráficos.
 - Conversa com robô: nessa página você conversa com o chat, e ele explica os relatórios. Na pergunta, você pode dizer de quais categorias quer as informações.

Os resultados dos painéis consideram só os pedidos concluídos.

## Painel de relatórios

Esse painel mostra os produtos mais vendidos, a receita, os canais que mais venderam e as cidades que mais compraram.

![Painel com as métricas e a receita por mês](img/report_painel/painel1.png)

Essa parte mostra a receita, a quantidade de pedidos e o valor médio de cada pedido. O gráfico mostra a receita por mês.

![Painel de gráficos](img/report_painel/painel2.png)

Essa parte fica abaixo da anterior e mostra os 5 produtos mais vendidos, as 5 cidades que mais compraram e os pedidos por canal.

![Filtro por categoria](img/report_painel/filtro-categoria.png)

Nesse dropdown você seleciona uma ou mais categorias que quer investigar, e o relatório mostra só as informações delas. Sem nenhuma categoria selecionada, o relatório mostra todas.

### Vídeo: usando o filtro de categoria

Este vídeo mostra como funciona a página do painel e como usar o filtro de categoria.

![Vídeo do painel](img/report_painel/painel-graficos.gif)

## Painel de relatórios mensal

Esse painel mostra o relatório do período que o usuário selecionar.

![Painel de gráficos e métricas](img/report_painel_monthly/grafico_mensal.png)

Aqui aparecem os dados do período selecionado.

![Filtro de ano e mês](img/report_painel_monthly/data_filtro.png)

Selecione o ano e o mês nos dois campos dropdown para gerar o relatório. O ano é obrigatório e o mês é opcional. Sem o mês, o painel mostra o ano inteiro.

### Vídeo: usando o filtro de ano e mês

Este vídeo mostra como gerar o relatório usando o filtro de ano e mês.

![Vídeo do painel mensal](img/report_painel_monthly/painel-grafico-mensal.gif)

## Conversa com robô

Esta seção tem vídeos em que faço várias perguntas ao chat.

### Relatório geral

Neste vídeo, pedi o relatório geral, e o chat retornou os dados.

![Relatório geral](img/chat_painel/chat-relatorio-geral.gif)

### Relatório da categoria Casa inteligente

Neste vídeo, pedi o relatório da categoria Casa inteligente, e o chat retornou os dados.

![Categoria Casa inteligente](img/chat_painel/chat-relatorio-casa-inteligente.gif)

### Pergunta sobre uma categoria que não existe (automotivo)

Neste vídeo, pedi o relatório da categoria automotivo, que não existe nos dados. O chat avisa que não encontrou a categoria e mostra o relatório geral.

![Categoria automotivo](img/chat_painel/chat-relatorio-categoria-automotivo.gif)

### Produtos mais vendidos da categoria Eletrodomésticos

Neste vídeo, perguntei quais são os produtos mais vendidos da categoria Eletrodomésticos, e o chat retornou a lista.

![Produtos mais vendidos da categoria Eletrodomésticos](img/chat_painel/chat-produtos-vendidos-eletrodomesticos.gif)
