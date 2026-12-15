"""Testa as três chaves sem gastar créditos de geração."""
from apis import elevenlabs_music, gemini, whisper

for nome, mod in [("ElevenLabs", elevenlabs_music), ("OpenAI Whisper", whisper), ("Gemini", gemini)]:
    try:
        print(f"[ok]    {nome}: {mod.checar()}")
    except Exception as e:
        print(f"[falha] {nome}: {e}")
