import sqlite3
from typing import List, Dict
from pathlib import Path

DB_PATH = Path("app/data.db")


def _get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Cria tabela e dados iniciais se não existirem."""
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        """
		CREATE TABLE IF NOT EXISTS produtos (
			id INTEGER PRIMARY KEY,
			nome TEXT NOT NULL,
			preco REAL NOT NULL,
			descricao TEXT
		)
		"""
    )
    conn.commit()

    # Seed inicial se tabela vazia
    cur.execute("SELECT COUNT(1) as cnt FROM produtos")
    row = cur.fetchone()
    if row and row[0] == 0:
        produtos_iniciais = [
            (1, "Camiseta", 59.90, "Algodão premium"),
            (2, "Calça Jeans", 199.90, "Slim fit"),
            (3, "Jaqueta", 349.90, "Couro sintético"),
        ]
        cur.executemany(
            "INSERT INTO produtos (id, nome, preco, descricao) VALUES (?, ?, ?, ?)",
            produtos_iniciais,
        )
        conn.commit()

    conn.close()


def list_produtos() -> List[Dict]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, preco, descricao FROM produtos ORDER BY id")
    rows = cur.fetchall()
    produtos = [
        {
            "id": r["id"],
            "nome": r["nome"],
            "preco": r["preco"],
            "descricao": r["descricao"],
        }
        for r in rows
    ]
    conn.close()
    return produtos

def get_produto_by_id(produto_id: int) -> Dict:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, preco, descricao FROM produtos WHERE id = ?", (produto_id,))
    row = cur.fetchone()
    produto = {
        "id": row["id"],
        "nome": row["nome"],
        "preco": row["preco"],
        "descricao": row["descricao"],
    } if row else None
    conn.close()
    return produto

def create_produto(nome: str, preco: float, descricao: str) -> int:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO produtos (nome, preco, descricao) VALUES (?, ?, ?)",
        (nome, preco, descricao),
    )
    conn.commit()
    produto_id = cur.lastrowid
    conn.close()
    return produto_id


def delete_produto(produto_id: int) -> None:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM produtos WHERE id = ?", (produto_id,))
    conn.commit()
    conn.close()


def update_produto(produto_id: int, nome: str, preco: float, descricao: str) -> None:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        "UPDATE produtos SET nome = ?, preco = ?, descricao = ? WHERE id = ?",
        (nome, preco, descricao, produto_id),
    )
    conn.commit()
    conn.close()
