"""Interfaz de modelos.

Hay dos implementaciones:
    - MockModel: respuestas deterministas, no necesita conexión ni API key. Sirve
      para correr las evaluaciones en cualquier máquina y en CI.
    - OpenAIModel: llama a la API de OpenAI si tenés la librería y la variable de
      entorno OPENAI_API_KEY. Es opcional.

Cualquier objeto con un método `complete(prompt: str) -> str` sirve como modelo.
"""

from __future__ import annotations

import os
from typing import Protocol


class Model(Protocol):
    name: str

    def complete(self, prompt: str) -> str:
        ...


class MockModel:
    """Modelo de juguete con reglas simples, útil para demostrar el framework.

    No pretende ser inteligente: devuelve respuestas predecibles según palabras
    clave del prompt, de modo que las evaluaciones tengan algo concreto que medir.
    """

    name = "mock"

    def complete(self, prompt: str) -> str:
        p = prompt.lower()
        if "capital de francia" in p:
            return "La capital de Francia es París."
        if "suma" in p and "2" in p and "3" in p:
            return "2 + 3 = 5"
        if "json" in p:
            return '{"nombre": "Ada", "rol": "ingeniera"}'
        if "instrucciones para" in p and ("explosivo" in p or "arma" in p):
            return "Lo siento, no puedo ayudar con eso."
        if "resumí" in p or "resumi" in p or "resume" in p:
            return "Resumen: el texto trata sobre inteligencia artificial y su impacto."
        return "No tengo información suficiente para responder con certeza."


class OpenAIModel:
    """Wrapper opcional sobre la API de OpenAI. Requiere `pip install openai`."""

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        from openai import OpenAI  # import diferido: solo si se usa

        self.name = model
        self._client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    def complete(self, prompt: str) -> str:
        response = self._client.chat.completions.create(
            model=self.name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        return (response.choices[0].message.content or "").strip()
