import openai
from langchain_community.chat_models import ChatOpenAI

from src.config import OPENROUTER_API_KEY, OPENAI_API_BASE, MODEL_NAME

# Configurar cliente OpenRouter (API compatible OpenAI)
openai.api_key = OPENROUTER_API_KEY
openai.api_base = OPENAI_API_BASE

# Instancia única de LLM como en el original
_llm_model = ChatOpenAI(
    model_name=MODEL_NAME,
    temperature=0.5,
    max_tokens=156,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base=OPENAI_API_BASE,
)

def get_llm() -> ChatOpenAI:
    return _llm_model
