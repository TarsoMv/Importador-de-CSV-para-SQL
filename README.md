# Importador de CSV para SQL
 
Software em Python para importar planilhas CSV para bancos de dados relacionais MySQL de forma simples e automatizada.
Software criado para estudar Python e Banco de dados Relacionais.
 
## Pré-requisitos
 
- Python 3.x
- MySQL instalado e em execução
- Biblioteca `mysql-connector-python`
 
## Instalação
 
1. Clone o repositório:
   ```bash
   git clone https://github.com/TarsoMv/Importador-de-CSV-para-SQL.git
   cd Importador-de-CSV-para-SQL
   ```
 
2. Instale a dependência necessária:
   ```bash
   pip install mysql-connector-python
   ```
 
##  Configuração do Banco de Dados
 
Execute o script SQL para criar a tabela antes de importar os dados:
 
```bash
mysql -u seu_usuario -p sua_base < scriptTable.sql
```
 
---
 
## Como usar
 
1. Coloque o arquivo CSV que deseja importar na pasta do projeto (ou use o `contatos.csv` de exemplo).
 
2. Edite as configurações de conexão no arquivo `importador.py`:
   ```python
   host     = "localhost"
   user     = "seu_usuario"
   password = "sua_senha"
   database = "sua_base"
   ```
 
3. Execute o importador:
   ```bash
   python importador.py
   ```
 
---
 
## Estrutura do projeto
 
```
Importador-de-CSV-para-SQL/
├── importador.py      # Script principal de importação
├── scriptTable.sql    # Script para criação da tabela no banco
└── contatos.csv       # Arquivo CSV de exemplo
```
 
---
 
## Tecnologias
 
- [Python 3](https://www.python.org/)
- [MySQL Connector/Python](https://dev.mysql.com/doc/connector-python/en/)
- MySQL / MariaDB

## Autor

Desenvolvido por Tarso Maia, para fins educacionais.
