import re

def clean_ai_text(text: str) -> str:
    text = re.sub(r'([!?]){2,}', r'\1', text)
    text = re.sub(r'[\u4e00-\u9fff]+', '', text)
    return text.strip()
