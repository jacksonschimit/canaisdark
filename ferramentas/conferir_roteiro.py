#!/usr/bin/env python3
"""Confere um roteiro do canal antes de entregar ao dono.

Uso: python3 ferramentas/conferir_roteiro.py roteiros/NNN-tema/roteiro.md

Checa: palavras narradas (1.500 a 1.800), onde começa cada seção, se a virada fica
entre 55% e 65%, e lista frases com número sem marca de fonte ([P1], [F2]...).
Conta só o texto entre a 1ª e a 2ª linha "---", sem linhas [VISUAL] e sem títulos.
"""
import re
import sys
from pathlib import Path

MIN_PALAVRAS, MAX_PALAVRAS = 1500, 1800
VIRADA = (55, 65)

texto = Path(sys.argv[1]).read_text(encoding="utf-8")
partes = re.split(r"^---\s*$", texto, flags=re.M)
if len(partes) < 3:
    sys.exit("O roteiro precisa ter o texto narrado entre duas linhas ---")

total, secoes, sem_fonte = 0, [], []
for linha in partes[1].splitlines():
    linha = linha.strip()
    if linha.startswith("## "):
        secoes.append((linha[3:], total))
        continue
    if not linha or linha.startswith("[VISUAL"):
        continue
    if re.search(r"\d|milh|bilh|euros|reais", linha) and not re.search(r"\[(P|F)\d", linha):
        sem_fonte.append(linha[:100])
    total += len(re.findall(r"\w+", re.sub(r"\[[^\]]*\]", "", linha)))

problemas = 0
print(f"Palavras narradas: {total} (cerca de {total / 150:.1f} min a 150 palavras/min)")
if not MIN_PALAVRAS <= total <= MAX_PALAVRAS:
    print(f"  ✗ fora da faixa {MIN_PALAVRAS}–{MAX_PALAVRAS}")
    problemas += 1
print("Seções:")
for nome, inicio in secoes:
    print(f"  {100 * inicio / max(total, 1):4.0f}%  {nome}")
virada = [inicio for nome, inicio in secoes if "virada" in nome.lower()]
if not virada:
    print("  ✗ nenhuma seção com 'virada' no título")
    problemas += 1
else:
    pos = 100 * virada[0] / total
    if not VIRADA[0] <= pos <= VIRADA[1]:
        print(f"  ✗ a virada começa em {pos:.0f}%, fora da faixa {VIRADA[0]}–{VIRADA[1]}%")
        problemas += 1
if sem_fonte:
    print("Frases com número e sem marca de fonte (conferir; conta feita a partir de números citados pode ficar):")
    for f in sem_fonte:
        print("  -", f)
print("OK" if not problemas else f"{problemas} problema(s) para corrigir")
sys.exit(1 if problemas else 0)
