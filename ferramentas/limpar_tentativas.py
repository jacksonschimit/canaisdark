#!/usr/bin/env python3
"""Acha as frases que o dono repetiu na gravação e fica com a última tentativa de cada uma.

O dono grava assim: errou, repete a frase e segue, sem parar a gravação. Este programa
compara a transcrição com o roteiro, frase por frase, e devolve os trechos a remover
(as tentativas anteriores). Os trechos vão para o aplicar_cortes.py.

Uso:
  python3 ferramentas/limpar_tentativas.py palavras.json roteiro.md
  python3 ferramentas/limpar_tentativas.py palavras.json roteiro.md --aplicar audio.wav saida.wav saida.json

O roteiro pode ser o .md do vídeo: só o texto entre a 1ª e a 2ª linha "---" conta (se houver),
e linhas [VISUAL: ...], títulos (#), listas e marcas [F1] são ignorados.
Sem --aplicar, só mostra o que seria cortado, para conferir.
"""
import argparse
import json
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

LIMIAR = 0.55  # semelhança mínima para considerar que a frase foi dita (0 a 1)


NUMEROS = {"um": "1", "uma": "1", "dois": "2", "duas": "2", "tres": "3", "quatro": "4", "cinco": "5",
           "seis": "6", "sete": "7", "oito": "8", "nove": "9", "dez": "10"}


def normaliza(texto: str) -> list[str]:
    sem_acento = unicodedata.normalize("NFD", texto.lower())
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return [NUMEROS.get(w, w) for w in re.findall(r"[a-z0-9]+", sem_acento)]


def frases_do_roteiro(caminho: str) -> list[list[str]]:
    bruto = Path(caminho).read_text(encoding="utf-8")
    partes = re.split(r"^---\s*$", bruto, flags=re.M)
    if len(partes) >= 3:  # roteiro do canal: o texto narrado fica entre a 1ª e a 2ª linha "---"
        bruto = partes[1]
    linhas = []
    for linha in bruto.splitlines():
        linha = linha.strip()
        if not linha or linha.startswith(("#", "[VISUAL", "---", "-", "|", ">", "*")):
            continue
        linhas.append(re.sub(r"\[[^\]]*\]", " ", linha))  # tira [F1], [C2] etc.
    texto = " ".join(linhas)
    frases = [normaliza(f) for f in re.split(r"(?<=[.!?])\s+", texto)]
    return [f for f in frases if f]


def parecida(a: str, b: str) -> bool:
    return a == b or SequenceMatcher(None, a, b).ratio() >= 0.75


def tentativas(palavras: list[str], frase: list[str], desde: int) -> list[tuple[int, int]]:
    """Tentativas da frase a partir de `desde`, como (início, fim) em índices de palavra.

    Uma tentativa começa onde a gravação diz a primeira palavra da frase e só conta se
    o trecho seguinte for parecido o bastante com a frase inteira.
    """
    n = len(frase)
    achadas = []
    for j in range(desde, len(palavras)):
        if not parecida(palavras[j], frase[0]):
            continue
        janela = palavras[j : j + n + 3]
        comparacao = SequenceMatcher(None, janela[:n], frase, autojunk=False)
        if comparacao.ratio() < LIMIAR:
            continue
        blocos = [b for b in SequenceMatcher(None, janela, frase, autojunk=False).get_matching_blocks() if b.size]
        fim = j + max(b.a + b.size for b in blocos)
        achadas.append((j, fim))
    return achadas


def calcula_cortes(itens: list[dict], frases: list[list[str]]) -> tuple[list[tuple[float, float]], list[str]]:
    palavras = [" ".join(normaliza(p["texto"])) for p in itens]
    cortes, avisos = [], []
    cursor = 0
    for i, frase in enumerate(frases):
        achadas = tentativas(palavras, frase, cursor)
        if not achadas:
            avisos.append(f"Frase {i + 1} não encontrada; conferir à mão: \"{' '.join(frase[:8])}...\"")
            continue
        # a tentativa que fica é a última antes de a gravação começar a frase seguinte
        seguinte = tentativas(palavras, frases[i + 1], cursor) if i + 1 < len(frases) else []
        limite = next((ini for ini, _ in seguinte if ini > achadas[0][0]), len(palavras))
        validas = [a for a in achadas if a[0] < limite] or achadas[:1]
        inicio, fim = validas[-1]
        if inicio > cursor:
            de = max(0.0, itens[cursor]["inicio"] - 0.05)
            ate = itens[inicio]["inicio"] - 0.12
            if ate > de:
                cortes.append((round(de, 3), round(ate, 3)))
                descartado = " ".join(p["texto"] for p in itens[cursor:inicio])
                avisos.append(f"Corte {de:.2f}s a {ate:.2f}s: \"{descartado}\"")
        cursor = fim
    return cortes, avisos


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("palavras")
    ap.add_argument("roteiro")
    ap.add_argument("--aplicar", nargs=3, metavar=("AUDIO", "SAIDA_AUDIO", "SAIDA_JSON"))
    args = ap.parse_args()

    itens = json.loads(Path(args.palavras).read_text(encoding="utf-8"))
    cortes, avisos = calcula_cortes(itens, frases_do_roteiro(args.roteiro))
    for a in avisos:
        print(a)
    if not cortes:
        print("Nenhuma tentativa repetida encontrada.")
        return
    faixas = [f"{de}-{ate}" for de, ate in cortes]
    print("Trechos a remover:", " ".join(faixas))
    if args.aplicar:
        audio, saida_audio, saida_json = args.aplicar
        aplicar = Path(__file__).with_name("aplicar_cortes.py")
        subprocess.run(
            [sys.executable, str(aplicar), audio, args.palavras, saida_audio, saida_json, *faixas], check=True
        )


if __name__ == "__main__":
    main()
