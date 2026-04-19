# Monitor de Câmbio em Python

Uma API desenvolvida para monitorar taxas de câmbio (como USD-BRL, EUR-BRL e BTC-BRL) e enviar alertas baseados em um preço-alvo definido pelo usuário.

## 🚀 Tecnologias Utilizadas

- **FastAPI**: Framework web moderno e de alta performance para construção da API.
- **SQLAlchemy**: ORM (Object-Relational Mapping) poderoso para manipulação de banco de dados no Python.
- **SQLite**: Banco de dados SQL embutido e leve, ideal para o armazenamento dos alertas.
- **Pydantic**: Biblioteca para validação de dados e conversão de tipos de forma rigorosa utilizando *type hints*.
- **HTTPX**: Cliente HTTP completo para Python, utilizado para realizar requisições web.

## 🌟 Destaques Técnicos

- **Chamadas Assíncronas (Async/Await)**: O projeto busca os valores das moedas em tempo real de forma não-bloqueante na [AwesomeAPI](https://docs.awesomeapi.com.br/). A utilização de programação assíncrona permite que o servidor atenda outras requisições sem ficar travado aguardando respostas da API externa, oferecendo alta performance.
- **Persistência em SQL**: Ao invés de usar listas em memória que são perdidas quando o servidor desliga, a aplicação utiliza SQLAlchemy para modelar entidades e gravar os dados permanentemente de forma estruturada em um banco relacional SQLite (`alerts.db`).

## ⚙️ Como Rodar o Projeto

1. **Pré-requisito:**
   Certifique-se de ter o Python instalado na sua máquina.

2. **Instale as dependências necessárias:**
   Abra o seu terminal na pasta do projeto e execute o comando:
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic httpx
   ```

3. **Inicie o servidor de desenvolvimento:**
   Ainda no terminal, execute a aplicação utilizando o Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   *(A flag `--reload` faz com que o servidor reinicie automaticamente após qualquer mudança no código).*

4. **Acesse e teste a API:**
   O FastAPI gera automaticamente uma documentação interativa. Abra seu navegador e acesse:
   👉 http://127.0.0.1:8000/docs