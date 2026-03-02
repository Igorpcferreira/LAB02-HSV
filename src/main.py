"""
LAB02 - HSV
Conversão e análise no espaço de cores HSV com OpenCV (cv2).

Requisitos (enunciado):
1) Partindo de uma imagem (lida como BGR no OpenCV), converter para HSV.
2) Separar a imagem HSV nos três canais: H, S e V.
3) Exibir os três canais separadamente como imagens em escala de cinza.
4) Descrever no código (comentários) o que cada canal representa visualmente.

Notas importantes:
- No OpenCV, a imagem é lida em BGR.
- No OpenCV, o canal H (Hue/Tonalidade) é representado em [0..179] (não 0..360),
  por uma questão de armazenamento em 8 bits.
- S e V ficam em [0..255].
"""

from __future__ import annotations

import argparse
import os
import sys

import cv2


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="LAB02 - HSV: converte imagem BGR para HSV e exibe canais H, S e V em escala de cinza."
    )
    parser.add_argument(
        "--image",
        "-i",
        default=os.path.join("assets", "maca-vermelha.jpeg"),
        help="Caminho para a imagem (default: assets/maca-vermelha.jpeg)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    img_bgr = cv2.imread(args.image, cv2.IMREAD_COLOR)
    if img_bgr is None:
        print(f"[ERRO] Não foi possível ler a imagem: {args.image}", file=sys.stderr)
        return 1

    # Exibir imagem original
    cv2.imshow("Imagem Original (BGR - OpenCV)", img_bgr)

    # 1) Converter BGR -> HSV
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    cv2.imshow("Imagem em HSV (visualizacao direta)", img_hsv)  # apenas para curiosidade (nao e intuitiva)

    # 2) Separar canais HSV
    h_channel, s_channel, v_channel = cv2.split(img_hsv)

    # 3) Exibir canais como escala de cinza (intensidade)
    cv2.imshow("Canal H (Hue/Tonalidade) - Escala de Cinza", h_channel)
    cv2.imshow("Canal S (Saturacao) - Escala de Cinza", s_channel)
    cv2.imshow("Canal V (Valor/Brilho) - Escala de Cinza", v_channel)

    # 4) Análise (comentários)
    #
    # O que as áreas claras no canal H indicam?
    # - O canal H representa a "tonalidade" (o tipo de cor: vermelho, verde, azul...).
    # - Como é um ângulo (no OpenCV, 0..179), valores maiores aparecem mais claros na escala de cinza.
    # - IMPORTANTÍSSIMO: isso NÃO significa "mais vermelho" ou "mais verde".
    #   Significa apenas que a tonalidade naquele ponto está mais próxima de um valor de H alto.
    #   Ex.: tons próximos do vermelho ficam perto do H=0 (escuro), enquanto outras tonalidades
    #   (amarelos, verdes etc.) caem em outras faixas e podem ficar mais claras.
    #
    # O que as áreas claras no canal S indicam?
    # - Saturação é o "quão pura/viva" é a cor.
    # - Áreas claras no S => cores fortes/vivas (pouco acinzentadas).
    # - Áreas escuras no S => cores pouco saturadas (mais próximas de cinza/branco/preto).
    #
    # O que o canal V representa em relação à imagem original?
    # - V é o Valor/Brilho (luminância aproximada no HSV).
    # - Ele se comporta parecido com uma versão de "luminosidade": regiões claras na imagem original
    #   tendem a ficar claras no V; sombras/regiões escuras ficam escuras no V.
    #
    # Dica: use uma imagem com cores bem vivas (ex.: frutas/vermelhos fortes) para perceber bem
    # o canal S e comparar o V com o brilho real da foto.

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
