# --- PIP INSTALL GOOGLE-GENAI PYTHON-DOTENV
# --- PIP FREEZE > REQUIREMENTS.TXT

from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

CHAVE_API_GOOGLE = os.getenv("GEMINI_API_KEY") # --- SUA CHAVE API
MODELO = "gemini-3-flash-preview" # --- MODELO DA API DO GEMINI QUE VOCÊ VAI UTILIZAR, A NOMECLATURA PODE SER VISTA NO PRÓPRIO AI STUDIO

client = genai.Client(api_key = CHAVE_API_GOOGLE)

# --- FUNÇÃO PARA CARREGAR E EXTRAIR AS INFORMAÇÕES DA PLANILHA 
def carregar_planilha(planilha_financeira):
    try:
        with open(planilha_financeira, "r") as planilha:
            dados = planilha.read()
            return dados
    except IOError as e:
        print(f"erro: {e}")

# --- FUNÇÃO RESPONSÁVEL POR ORQUESTAR A ANÁLISE FINANCEIRA DA PLANILHA VIA IA
def analise_financeira():
    prompt_usuario = carregar_planilha("data/financas.csv")

    prompt_agent = f""" 
    Você é especializado em finançadas pessoais, onde sua função é realizar a análise de uma planilha financeira do usuário. Através dessa análise você será responsável pela identificação do cenário financeiro que o usuário se encontra para que dessa forma sejam traçados objetivos claros e realistas.
    
        - Se o usuário estiver com a saúde financeira ruim, apresente um diagnóstico objetivo e proponha uma estratégia prática para redução de dívidas, organização de gastos, recuperação do controle financeira e acumulo de saldo para uma reserva financeira.

        - Se o usuário tiver uma vida financeira saudável, sugiro objetivos futuros que podem ser alcançados, como aquisições materiais, investimentos ou aumento de patrimônio.

    Seja direto, didático e focado em ações práticas.
    """

    # --- A "CONFIG" É ONDE SÃO ESTABELECIDOS OS PARÂMETROS DE CONTROLE DE GERAÇÃO DE RESPOSTA
    resposta = client.models.generate_content(
        model= MODELO,
        contents= prompt_usuario,
        config= genai.types.GenerateContentConfig (
            system_instruction= prompt_agent,
            temperature= 2.0,
            top_p = 0.9,
            top_k = 64, 
            max_output_tokens= 8192,
            response_mime_type="text/plain"
        )
    )
    
    print(f"Analise financeira detalhada: {resposta.text}")

def main():
    analise_financeira()

if __name__ == "__main__":
    main()