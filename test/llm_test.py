"""Run with: python -m test.llm_provider_test"""
from app.config import settings
from app.llm import answer, embed

s = settings()
print('Provider:', s.llm_provider)
vector = embed('Atlas provider smoke test: the sky is blue.')
print('Embedding dimensions:', len(vector))
response = answer(
    'What color is the sky?',
    '[1] Test document: The sky is blue.',
)
print('LLM response:', response)
