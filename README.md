# ♞ Xadrez do Zodíaco

Jogo de xadrez com tema Cavaleiros do Zodíaco (Saint Seiya), feito em
Python com CustomTkinter e python-chess. Dourados contra Escuros, com
narração dinâmica de batalha e detecção automática de jogadas
especiais: garfo, cravada, xeque descoberto, sacrifício, invasão e
muito mais.

[Tela inicial](docs/imagens/tela_inicial.png)

## Modos de jogo

- **Vs Computer**: você comanda os Dourados, o Seguidor de Hades
  comanda os Escuros e responde após 1,3s
- **2 Players**: dois jogadores no mesmo PC
- **Série**: melhor de 3, 5 ou 7. Vitória vale 1 ponto, empate vale
  ½, e quem passa da metade vence a série na hora

[Partida em andamento](docs/imagens/tela_jogo.png)

## O que o jogo faz

- Todas as regras oficiais via python-chess: movimentos legais,
  xeque, xeque-mate, empate, roque, en passant e promoção
- Clique na peça mostra os destinos legais e as capturas possíveis
- **Narração de batalha** a cada lance, com frase pelo evento mais
  forte da jogada
- **Histórico de jogadas especiais**: 12 golpes detectados, entre
  eles garfo, cravada, xeque descoberto, en passant, sacrifício e
  invasão
- **Cartão do jogo**: nome, pontos, vez e desfazeres restantes numa
  olhada só
- **Desfazer limitado**: 3 por jogador, por partida
- **Desistir** com confirmação, ponto para o adversário
- **Rastro do lance**: origem e destino destacados por 3 segundos,
  com a casa da captura piscando
- Peças capturadas dos dois lados no painel

[Fim de partida empatada](docs/imagens/partida_finalizada.png)

## Como rodar

Requer Python 3. Na raiz do projeto:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

## Estrutura

```
Jogo-Python-Chess/
├── requirements.txt
├── DOCUMENTACAO-V1.7.md
├── docs/imagens/      # prints deste README
└── app/
    ├── main.py        # ponto de entrada
    ├── tema.py        # cores, medidas e símbolos
    ├── janela.py      # menu, clique, série e rastro
    ├── tabuleiro.py   # desenho do tabuleiro e das peças
    ├── painel.py      # cartão, narração, histórico e botões
    ├── jogo.py        # regras e leitura de batalha
    ├── mensagens.py   # frases de narração
    └── computador.py  # Seguidor de Hades
```

A documentação completa do projeto, com o prompt original, as regras
de detecção de cada golpe e as decisões de arquitetura, está em
[DOCUMENTACAO-V1.7.md](DOCUMENTACAO-V1.7.md).

## Roteiro da V2

- Exércitos temáticos: Atena, Poseidon, Apolo, Ártemis, Zeus e
  Hades, cada um com tabuleiro e peças próprias
- Peças deslizando no Canvas e som ambiente
- Quebra do `janela.py` em `menu.py` e `serie.py`

## Autor

Gustavo Lima — [LinkedIn](https://www.linkedin.com/in/gustavo-lima-1a0b63241/)

Projeto construído em blocos, um de cada vez, com o desenvolvedor
como arquiteto e a IA como builder: cada bloco testado e aprovado
antes do próximo.
