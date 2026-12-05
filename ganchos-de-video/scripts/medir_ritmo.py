#!/usr/bin/env python3
"""Mede o ritmo de um roteiro falado: palavras por bloco, tempo estimado de fala e posição do gancho.

Uso:
    python3 medir_ritmo.py roteiro.md [--ppm 150] [--gancho-max 30]

Blocos são lidos por títulos Markdown (`##`) ou marcas `[BLOCO N — nome]`.
Rubricas `(tela: ...)`, `[b-roll ...]` e comentários HTML não contam como fala.
Sem blocos marcados, o texto inteiro vira um único bloco.
"""
import argparse
import re
import sys

MARCA_BLOCO = re.compile(r"^\s*(?:#{2,6}\s+(?P<t1>.+?)|\[BLOCO\s+[^\]]*?(?:[—-]\s*(?P<t2>[^\]]+))?\])\s*$", re.I)
RUBRICAS = [
    re.compile(r"\((?:tela|visual|corte|b-?roll)[^)]*\)", re.I),
    re.compile(r"\[(?:b-?roll|tela|visual|corte)[^\]]*\]", re.I),
    re.compile(r"<!--.*?-->", re.S),
]
PALAVRA = re.compile(r"[\wÀ-ÿ'’-]+", re.U)


def limpar(texto):
    for rx in RUBRICAS:
        texto = rx.sub(" ", texto)
    return texto


def contar_palavras(texto):
    return len(PALAVRA.findall(limpar(texto)))


def dividir_blocos(linhas):
    blocos, nome, buf = [], "texto inteiro", []
    achou = False
    for linha in linhas:
        m = MARCA_BLOCO.match(linha)
        if m:
            achou = True
            if buf and any(b.strip() for b in buf):
                blocos.append((nome, "\n".join(buf)))
            nome = (m.group("t1") or m.group("t2") or "bloco").strip()
            buf = []
        else:
            buf.append(linha)
    if buf and any(b.strip() for b in buf):
        blocos.append((nome, "\n".join(buf)))
    return blocos, achou


def mmss(seg):
    seg = int(round(seg))
    return f"{seg // 60}:{seg % 60:02d}"


def main():
    ap = argparse.ArgumentParser(description="Mede palavras, tempo de fala e posição do gancho de um roteiro.")
    ap.add_argument("arquivo", help="roteiro em texto ou Markdown")
    ap.add_argument("--ppm", type=float, default=150.0, help="palavras por minuto de fala (padrão 150)")
    ap.add_argument("--gancho-max", type=float, default=30.0, help="limite, em segundos, para o fim do gancho (padrão 30)")
    args = ap.parse_args()
    if args.ppm <= 0:
        sys.exit("--ppm precisa ser maior que zero")
    try:
        with open(args.arquivo, encoding="utf-8") as f:
            linhas = f.read().splitlines()
    except OSError as e:
        sys.exit(f"não consegui abrir {args.arquivo}: {e}")

    blocos, marcados = dividir_blocos(linhas)
    if not blocos:
        sys.exit("roteiro vazio")
    seg_por_palavra = 60.0 / args.ppm
    inicio = 0.0
    print(f"{'#':>2}  {'início':>6}  {'palavras':>8}  {'fala':>6}  bloco")
    for i, (nome, corpo) in enumerate(blocos, 1):
        n = contar_palavras(corpo)
        dur = n * seg_por_palavra
        print(f"{i:>2}  {mmss(inicio):>6}  {n:>8}  {mmss(dur):>6}  {nome[:60]}")
        inicio += dur
    total_p = sum(contar_palavras(c) for _, c in blocos)
    print(f"\ntotal: {total_p} palavras, ~{mmss(inicio)} de fala a {args.ppm:g} ppm")

    fim_gancho = contar_palavras(blocos[0][1]) * seg_por_palavra
    estado = "dentro do limite" if fim_gancho <= args.gancho_max else "acima do limite"
    print(f"gancho (primeiro bloco): termina em ~{mmss(fim_gancho)} ({estado} de {args.gancho_max:g} s)")
    if not marcados:
        print("aviso: nenhum bloco marcado; o gancho foi medido sobre o texto inteiro.", file=sys.stderr)


if __name__ == "__main__":
    main()
