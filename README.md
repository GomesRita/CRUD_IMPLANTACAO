# CRUD em Python com banco existente

Este projeto foi ajustado para acessar um banco MySQL já existente, sem criar tabela automaticamente.

## Ajuste inicial

Edite os valores no início de `crud.py`:

```python
DB_HOST = "localhost"
DB_USER = "seu_usuario"
DB_PASSWORD = "sua_senha"
DB_NAME = "seu_banco"
TABLE_NAME = "sua_tabela"
ID_COLUMN = "id"
SELECT_COLUMNS = "id, nome, preco"
```

Troque pelas informações reais do seu host, usuário, senha, banco e tabela.

## Como executar

```bash
pip install mysql-connector-python
python3 main.py
```

## Observação

O código assume que a tabela já existe e que ela contém colunas semelhantes a:

- `id`
- `nome`
- `preco`

Se a sua tabela tiver nomes diferentes, ajuste os campos em `crud.py`.
