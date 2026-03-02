# LAB02 - HSV

Laboratório 02 — **Conversão e Análise no Espaço de Cores HSV** usando **Python + OpenCV (cv2)**.

> **Objetivo:** aplicar a conversão para o espaço HSV e visualizar seus componentes (**H**, **S**, **V**).

## O que este projeto faz (requisitos do enunciado)

1. Lê uma imagem (OpenCV lê em **BGR** por padrão).
2. Converte de **BGR → HSV**.
3. Separa os canais **H (Hue/Tonalidade)**, **S (Saturação)** e **V (Valor/Brilho)**.
4. Exibe cada canal separadamente como **imagem em escala de cinza**.
5. Contém comentários no código explicando o que cada canal representa visualmente.

## Estrutura de pastas

```
LAB02-HSV/
├─ assets/                 # imagens usadas no laboratório
│  ├─ fruta06.jpg
│  ├─ fruta12.jpg
│  └─ maca-vermelha.jpeg
├─ src/
│  └─ main.py              # script principal
├─ requirements.txt
└─ .gitignore
```

## Como rodar

### Windows (PowerShell)

```bash
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py src\main.py
```

Para testar outra imagem:

```bash
py src\main.py --image assets\fruta12.jpg
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## Observações úteis

- No OpenCV, **H** fica no intervalo **0..179** (não 0..360).
- **S** e **V** ficam em **0..255**.
- O canal **V** costuma se parecer bastante com “brilho” da imagem original.
- O canal **S** evidencia bem regiões com cores vivas versus desbotadas.


---

### Autor
Igor Ferreira
