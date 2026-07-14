import os
import sys
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

# Define a estrutura de dados desejada usando Pydantic
class Ingrediente(BaseModel):
    nome: str = Field(description="Nome do ingrediente")
    quantidade: str = Field(description="Quantidade necessária com a unidade (ex: 2 xícaras, 500g)")

class EtapaPreparo(BaseModel):
    passo: int = Field(description="Número sequencial do passo")
    descricao: str = Field(description="Instruções detalhadas do que fazer neste passo")

class Receita(BaseModel):
    titulo: str = Field(description="Nome da receita")
    tempo_preparo_minutos: int = Field(description="Tempo estimado de preparo em minutos")
    porcoes: int = Field(description="Quantidade de porções servidas")
    dificuldade: str = Field(description="Nível de dificuldade: Fácil, Médio ou Difícil")
    ingredientes: list[Ingrediente] = Field(description="Lista de ingredientes necessários")
    modo_preparo: list[EtapaPreparo] = Field(description="Passo a passo sequencial da receita")

def main():
    # Garante suporte a UTF-8 no terminal Windows para acentuações corretas
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")

    load_dotenv()
    
    if not os.environ.get("GEMINI_API_KEY"):
        print("Erro: A variável GEMINI_API_KEY não foi encontrada no arquivo .env.")
        sys.exit(1)

    client = genai.Client()

    if len(sys.argv) > 1:
        prato = " ".join(sys.argv[1:])
    else:
        try:
            prato = input("Digite o nome de um prato/receita para estruturar: ")
        except (KeyboardInterrupt, EOFError):
            print("\nExecução cancelada.")
            sys.exit(0)

    if not prato.strip():
        prato = "Brigadeiro de colher Gourmet"
        print(f"Nenhum prato digitado. Usando padrão: '{prato}'\n")

    print(f"Solicitando receita estruturada de '{prato}' ao Gemini...")

    try:
        start_time = time.time()
        # Faz a chamada forçando a saída a respeitar o schema Pydantic
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Me passe a receita de {prato}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Receita,
                temperature=0.2, # Baixa temperatura ajuda na fidelidade estrutural
            ),
        )
        duration = time.time() - start_time
        print(f"-> Receita estruturada gerada em {duration:.2f} segundos.\n")
        
        # Exibe o JSON cru gerado pelo Gemini
        print("=== JSON Retornado pela API ===")
        print(response.text)
        print("==============================\n")
        
    except Exception as e:
        print(f"Erro ao gerar receita: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
