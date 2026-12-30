# Processamento digital de sinais: vibração e voz

Dois trabalhos em Python com sinais reais: a vibração de uma máquina industrial e uma gravação de voz com uma ventoinha a trabalhar ao fundo.

## 1. O que diz a vibração de uma máquina

Foram analisados 23,68 segundos de vibração, medidos 100 000 vezes por segundo (2,37 milhões de amostras). No tempo parece ruído. Na frequência, aparece uma ordem:

![Espectro da vibração entre 10 e 1000 Hz](imagens/espectro-vibracao.png)

Os picos mais fortes estão em múltiplos de **112,92 Hz**:

| Frequência (Hz) | Amplitude (m/s²) | Múltiplo de 112,92 Hz |
|---:|---:|---:|
| 112,92 | 0,271 | 1 |
| 452,79 | 0,199 | 4 |
| 565,75 | 0,209 | 5 |
| 678,67 | 0,185 | 6 |
| 791,64 | 0,117 | 7 |
| 905,53 | 0,272 | 8 |

Este padrão aponta para algo que se repete na máquina, como uma peça em rotação. Só com estes dados não se pode dizer que há uma avaria: faltam o tipo de máquina, a velocidade e a carga.

## 2. Tirar ruído de uma gravação de voz

A energia da voz concentra-se abaixo de 3400 Hz. Três filtros passa-baixo de 5.ª ordem cortam o que está acima: Butterworth, Chebyshev e elíptico.

![Resposta em frequência dos três filtros](imagens/comparacao-filtros.png)

**Antes:**

![Espectrograma da gravação original](imagens/voz-original.png)

**Depois do filtro elíptico:**

![Espectrograma depois do filtro elíptico](imagens/voz-filtrada.png)

O elíptico corta mais depressa, à custa de alguma ondulação. O Butterworth é o mais suave e o que menos altera o timbre.

Nenhum filtro melhorou a relação sinal-ruído calculada: passou de 11,0 dB para cerca de 10 dB. O ruído da ventoinha está sobretudo nas frequências baixas, que os filtros deixam passar.

## Os programas

| Ficheiro | O que faz |
|---|---|
| [`1-vibracao/analise_vibracao.py`](1-vibracao/analise_vibracao.py) | Estatísticas, espectro, espectrograma e deteção de picos |
| [`2-filtros-de-audio/1_gravar.py`](2-filtros-de-audio/1_gravar.py) | Grava 8 segundos de voz |
| [`2-filtros-de-audio/2_analisar.py`](2-filtros-de-audio/2_analisar.py) | Mostra a gravação no tempo e na frequência |
| [`2-filtros-de-audio/3_filtrar.py`](2-filtros-de-audio/3_filtrar.py) | Desenha e aplica os três filtros |
| [`2-filtros-de-audio/4_espectrogramas.py`](2-filtros-de-audio/4_espectrogramas.py) | Compara os sons antes e depois |
| [`2-filtros-de-audio/5_snr.py`](2-filtros-de-audio/5_snr.py) | Estima a relação sinal-ruído |

**Dados que não estão aqui:** o ficheiro de vibração, por ter 257 MB, e as gravações de voz, por privacidade. Para experimentar os filtros, grave a sua própria voz com o primeiro programa. O `3_filtrar.py` mostra os sinais filtrados, mas não os grava em `.wav`, e os programas 4 e 5 precisam desses ficheiros.

## Relatórios e enunciados

- Vibração: [relatório](relatorios/relatorio-1-vibracao.pdf) e [enunciado](docs/enunciado-TP1.pdf)
- Filtros de áudio: [relatório](relatorios/relatorio-2-filtros-de-audio.pdf) e [enunciado](docs/enunciado-TP2.pdf)

## Contexto

Trabalhos 1 e 2 de Processamento Digital de Sinais, da Licenciatura em Engenharia Eletrotécnica e das Telecomunicações da Escola Superior de Tecnologia de Castelo Branco, 2025/2026. Os enunciados são dos docentes Pedro Torres e Geoffrey Spencer (TP1) e Pedro Torres (TP2), e estão aqui com a sua autorização.

Autores: Daizi Edwinka Asse e Echarme Kaya.
