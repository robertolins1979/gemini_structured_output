# Gemini Structured Output

> Script Python didático demonstrando como obter respostas estritamente estruturadas (JSON) do Gemini utilizando validação Pydantic.

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.13-blue.svg) ![UV](https://img.shields.io/badge/Package_Manager-UV-7a2eec.svg) ![Gemini API](https://img.shields.io/badge/Gemini_API-2.5_Flash-orange.svg) ![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📋 Sobre o Projeto

Este projeto demonstra como forçar o Gemini a responder de acordo com uma estrutura de dados definida no código usando classes `Pydantic`. O script solicita uma receita e retorna uma estrutura JSON precisa que contém ingredientes com quantidades e passos sequenciais estruturados.

### 🗂️ Estrutura de Pastas e Arquivos

* **`main.py`**: Script contendo os modelos `Pydantic` de validação, envio da chamada estruturada para a API e exibição do JSON retornado.
* **`.env`**: Arquivo com chaves e variáveis sensíveis (excluído do controle de versão).
* **`.gitignore`**: Ignora arquivos temporários e virtuais.
* **`pyproject.toml` & `uv.lock`**: Gerenciados pelo **UV** com suporte ao `pydantic`.

---

## 🚀 Instalação e Execução

### Pré-requisitos
* Ter o gerenciador de pacotes [UV](https://github.com/astral-sh/uv) instalado no sistema.

### Passo 1: Configurar Variáveis de Ambiente
Certifique-se de ter o arquivo `.env` configurado:
```env
GEMINI_API_KEY=sua_chave_de_api_aqui
```

### Passo 2: Executar o Projeto
Execute o script passando o nome de uma receita ou prato:

#### 1. Modo Interativo
```bash
uv run python main.py
```

#### 2. Passando Argumentos
```bash
uv run python main.py "Lasanha Bolonhesa tradicional"
```

---

## 👤 Desenvolvedor

* **Nome:** Roberto Lins
* **E-mail:** [robertolins1979@gmail.com](mailto:robertolins1979@gmail.com)

---

## ⚖️ Licença

Este projeto é de código aberto e está licenciado sob os termos da licença MIT.
