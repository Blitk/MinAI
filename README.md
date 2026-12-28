# MiniAI — Resumidor de Textos com Inteligência Artificial

Aplicação web minimalista que utiliza a API do Google Gemini para transformar textos em resumos claros e objetivos de até cinco linhas.

## Tecnologias

- Python 3.12+
- FastAPI
- Google Gemini (`google-genai`)
- Pydantic
- HTML, CSS e JavaScript puro

## Requisitos

- Python 3.12 ou superior
- Uma chave de API do Google Gemini: https://aistudio.google.com/app/apikey

## Instalação

1. Clone o repositório e entre na pasta do projeto:

   ```bash
   git clone <https://github.com/blitk/MinAi>
   cd MiniAI
   ```

2. Crie e ative um ambiente virtual:

   **Windows (PowerShell):**
   ```powershell
   py -3.12 -m venv .venv
   .venv\\Scripts\\Activate.ps1
   ```

   **Linux/macOS:**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Crie o arquivo `.env` a partir do exemplo:

   **Windows (PowerShell):**
   ```powershell
   Copy-Item .env.example .env
   ```

   **Linux/macOS:**
   ```bash
   cp .env.example .env
   ```

5. Abra o `.env` e substitua `sua_chave_aqui` pela sua chave Gemini.

## Executar

Na raiz do projeto, com o ambiente virtual ativado:

```bash
uvicorn main:app --reload
```

Acesse http://127.0.0.1:8000 no navegador.

A documentação interativa da API fica disponível em http://127.0.0.1:8000/docs.

## Endpoint

### `POST /summarize`

Corpo da requisição:

```json
{
  "text": "Conteúdo que será resumido."
}
```

Resposta:

```json
{
  "summary": "Resumo claro e objetivo do conteúdo."
}
```

O campo `text` é obrigatório, não pode conter apenas espaços e aceita até 20.000 caracteres. A chave Gemini é lida exclusivamente pelo backend a partir da variável de ambiente `GEMINI_API_KEY`.

## Estrutura

```text
MiniAI/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── static/
    ├── index.html
    ├── style.css
    └── script.js
```

## Segurança e observações

- Nunca coloque a chave Gemini no HTML ou JavaScript.
- Não versione o arquivo `.env`; ele já está listado no `.gitignore`.
- Não envie dados pessoais ou confidenciais para a API.
- O uso da API Gemini pode estar sujeito a limites, disponibilidade e cobrança conforme as condições da sua conta Google.
