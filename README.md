# 🧩 FastAPI + Jinja SSR Example

Projeto exemplo demonstrando:

- FastAPI como backend
- Jinja2 para Server-Side Rendering (SSR)
- Componentização com `include` e `macros`
- Estrutura modular com `routers` e `services`
- Organização escalável para sistemas internos

---

# 📌 Stack Utilizada

- Python 3.10+
- FastAPI
- Jinja2
- Uvicorn
- HTML + CSS
- (Opcional) SQLAlchemy

---

# 📁 Estrutura do Projeto

```
app/
├── main.py
├── routers/
│   └── produtos.py
├── services/
│   └── produto_service.py
├── templates/
│   ├── base.html
│   ├── produtos/
│   │   └── lista.html
│   └── components/
│       ├── _product_card.html
│       └── product_macros.html
└── static/
    └── css/
        └── style.css
```

### Responsabilidades

- **main.py** → Inicialização da aplicação
- **routers/** → Camada HTTP (Controllers)
- **services/** → Regra de negócio / acesso a dados
- **templates/** → Views SSR
- **components/** → Partials e macros reutilizáveis
- **static/** → Arquivos estáticos

---

# 🚀 Como Executar

## 1️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

## 2️⃣ Ativar ambiente

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## 3️⃣ Instalar dependências

```bash
pip install fastapi uvicorn jinja2
```

## 4️⃣ Rodar servidor

```bash
uvicorn app.main:app --reload
```

Acesse no navegador:

```
http://127.0.0.1:8000/produtos
```

---

# 🧠 Arquitetura

Este projeto segue o modelo **SSR (Server-Side Rendering)**:

1. Cliente faz requisição HTTP
2. FastAPI processa a requisição
3. Service consulta os dados
4. Jinja renderiza o template
5. HTML pronto é retornado ao navegador

Não há SPA nem JavaScript obrigatório.

---

# 🧩 Componentização

O projeto demonstra duas formas de reutilização de UI:

## 🔹 1. Include (Partial)

Arquivo:

```
templates/components/_product_card.html
```

Uso:

```jinja
{% include "components/_product_card.html" %}
```

Vantagens:

- Simples
- Usa o contexto atual automaticamente

---

## 🔹 2. Macro (Recomendado)

Arquivo:

```
templates/components/product_macros.html
```

Definição:

```jinja
{% macro product_card(produto) %}
<div class="card">
    <h3>{{ produto.nome }}</h3>
    <p>{{ produto.descricao }}</p>
    <span>R$ {{ produto.preco }}</span>
</div>
{% endmacro %}
```

Uso:

```jinja
{% from "components/product_macros.html" import product_card %}

{{ product_card(produto) }}
```

Vantagens:

- Funciona como função
- Recebe parâmetros explícitos
- Melhor organização
- Escala melhor

---

# 🎨 Layout

A listagem utiliza CSS Grid:

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}
```

Cada produto é renderizado como um card reutilizável.

---

# 📦 Fluxo da Rota

Exemplo:

```python
@router.get("/produtos", response_class=HTMLResponse)
async def listar_produtos(request: Request):
    produtos = produto_service.listar()
    return templates.TemplateResponse(
        "produtos/lista.html",
        {
            "request": request,
            "produtos": produtos
        }
    )
```

---

# 🏗 Padrão Arquitetural

O projeto segue um padrão semelhante ao MVC:

- **Model** → Service / ORM
- **Controller** → Router
- **View** → Jinja Templates

O backend atua como renderizador da interface.

---

# 🔐 Possíveis Extensões

Este projeto pode evoluir para:

- CRUD completo
- Paginação server-side
- Filtros
- Autenticação
- Proteção CSRF
- Integração com SQLAlchemy
- HTMX para atualização parcial
- Dockerização

---

# 🎯 Quando Usar Essa Arquitetura

Recomendado para:

- Sistemas internos
- ERPs
- Portais administrativos
- Ferramentas corporativas
- Dashboards SSR

Menos indicado para:

- Aplicações altamente interativas
- SPA complexas
- Frontend totalmente desacoplado

---

# 📚 Conceito Central

O backend é responsável por:

- Regra de negócio
- Acesso a dados
- Montagem da interface

Templates Jinja funcionam como um sistema de componentes server-side.
