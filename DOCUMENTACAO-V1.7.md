# Xadrez do Zodíaco — Documentação da V1.7

Jogo de xadrez com tema Cavaleiros do Zodíaco (Saint Seiya), narração
dinâmica de batalha e detecção automática de jogadas especiais.
Dois modos: **Vs Computer**, contra o Seguidor de Hades, e
**2 Players**, dois jogadores no mesmo PC. Partidas em série,
melhor de 3, 5 ou 7.

## 1. O prompt do projeto

Este foi o prompt que deu origem ao projeto, já atualizado com os ajustes
feitos durante o desenvolvimento (CustomTkinter no lugar do ttk, caixa de
mensagens no lugar do histórico e a caixa de jogada especial):

> Você é meu programador/builder e eu sou o arquiteto do projeto.
> Vamos construir um jogo de xadrez em Python, em blocos, um de cada vez.
> Não entregue o projeto inteiro de uma vez. Entregue só o bloco que eu
> pedir, espere eu testar e aprovar, e só então avance.
>
> PROJETO: Xadrez do Zodíaco - V1
>
> STACK
> - Python 3 no Linux (Zorin OS), rodando em venv pelo VS Code
> - Interface: CustomTkinter (janela, painel e botões) + Canvas do
>   tkinter (tabuleiro desenhado casa por casa)
> - Regras do xadrez: biblioteca python-chess (não reinventar regra
>   na mão)
> - Sem Pillow e sem imagens na V1. Peças são símbolos unicode.
>
> REFERÊNCIA VISUAL DA V1
> Uma janela de jogo de xadrez com tema Cavaleiros do Zodíaco
> simplificado:
> - Tabuleiro à esquerda, painel lateral escuro à direita
> - Casas em cor sólida: azul noite (#22345E) e creme (#E8DCC0),
>   sem textura
> - Moldura dourada simples ao redor do tabuleiro
> - No topo do tabuleiro, os 12 símbolos do zodíaco em dourado
> - Coordenadas a-h embaixo e 1-8 nas laterais
> - Peças em símbolo unicode: douradas (#C9A227) de um lado, azul
>   bem escuro (#10182E) do outro, fonte grande, com sombra
> - Peça selecionada: borda dourada grossa na casa
> - Movimentos possíveis: bolinhas no centro das casas vazias e anel
>   dourado ao redor da peça que pode ser capturada
> - Painel lateral: título "Xadrez do Zodíaco", turno atual, caixa de
>   mensagens com narração dinâmica da batalha, caixa de jogada
>   especial registrando o último golpe, peças capturadas dos dois
>   lados e botões "Novo Jogo" (dourado) e "Desfazer"
> - Rodapé: "Modo: 2 jogadores no mesmo PC | Python • CustomTkinter"
> - Janela em torno de 1100x800, tabuleiro com casas de 80px (640x640)
>
> FUNCIONAMENTO DA V1
> - 2 jogadores no mesmo PC, alternando o turno
> - Clicar numa peça do lado da vez seleciona e mostra os destinos
>   legais
> - Clicar num destino move. Clicar em outra peça própria troca a
>   seleção. Clicar fora ou na mesma peça cancela.
> - Captura, xeque, xeque-mate, empate e roque funcionando via
>   python-chess
> - Promoção do peão automática para dama na V1 (sem janela de escolha)
> - Caixa de mensagens: frase simples para lance simples, frase
>   impactante para lance forte, sorteada de uma lista de frases
> - Caixa de jogada especial: registra quem fez o último golpe especial
>   (ex: "Douradas fizeram um GARFO!")
> - Botão Novo Jogo reinicia, botão Desfazer volta um lance
> - Tabuleiro trava quando a partida acaba (mate ou empate)
>
> FORA DA V1 (não fazer agora, é V2)
> - Imagens PNG das armaduras, texturas, fundo estrelado
> - Animação de levitar/pulsar, movimento deslizando, sons
> - Jogar contra o computador, relógio, salvar partida
>
> ARQUITETURA
> - Separar lógica de interface: o estado do jogo fica no python-chess,
>   a tela só desenha o que o tabuleiro diz
> - Código modularizado na pasta app/, um arquivo por responsabilidade
> - Cores, medidas e símbolos num arquivo de tema, para trocar o tema
>   na V2 sem mexer no resto do código
>
> BLOCOS
> Bloco 1: Estrutura da pasta, venv, requirements.txt, janela com
> tabuleiro azul e creme, moldura, coordenadas e símbolos do zodíaco.
> Ainda sem peças. (modularizado em seguida)
> Bloco 2: Peças unicode na posição inicial, desenhadas a partir do
> estado do python-chess.
> Bloco 3: Clique para selecionar, destaque dourado, bolinhas nos
> destinos legais, anel de captura, clique para mover e capturar.
> Bloco 4: Painel lateral completo: turno, caixa de mensagens,
> capturadas, Novo Jogo e Desfazer.
> Bloco 5: Xeque, xeque-mate, empate, promoção automática e frases
> dinâmicas na caixa de mensagens.
> Bloco extra V1.1: Leitura de batalha (garfo, invasão, em perigo).
> Bloco extra V1.2: En passant, cravada, xeque descoberto e sacrifício.
> Bloco extra: Caixa de jogada especial abaixo da narração.
>
> REGRAS DE ENTREGA
> - Código em bloco copiável, com comentários de bloco para leitura no
>   VS Code, sem excesso de comentário em toda linha
> - Função nova que eu ainda não conheço: explicar linha por linha
>   depois do código
> - Comandos de terminal sempre de Linux
> - Ao final de cada bloco, dizer o que testar e o que eu devo ver na
>   tela se deu certo
> - Não avançar de bloco sem minha aprovação

Nota histórica: o prompt acima é o da V1. Itens que ele colocava fora da
V1, como jogar contra o computador, entraram depois, no pacote que
fechou a V1.7.

## 2. O jogo

Xadrez do Zodíaco é um jogo de xadrez completo, com visual inspirado em
Cavaleiros do Zodíaco. As peças douradas (brancas) jogam de baixo, as
escuras (pretas) de cima.

Todas as regras oficiais funcionam: movimentos legais, captura, xeque,
xeque-mate, empate (rei afogado, material insuficiente, repetição),
roque, en passant e promoção automática para dama. Não existe captura
obrigatória, diferente do jogo de damas: o jogador sempre escolhe o
lance que quiser entre os legais.

### Menu de abertura

O jogo abre num menu, não no tabuleiro:

- **Modo**: Vs Computer ou 2 Players
- **Série**: melhor de 3, 5 ou 7
- **Nomes**: pedidos a cada abertura. No Vs Computer só o Jogador 1
  digita, o adversário é o Seguidor de Hades. Nome vazio vira
  Jogador 1 / Jogador 2

### Série e placar

- Vitória vale 1 ponto, empate vale ½ para cada lado
- Quem passa da metade dos pontos vence a série na hora, sem jogar
  as partidas restantes
- Sem alternância de lados: os Dourados são sempre o Jogador 1
- Novo Jogo avança para a próxima partida da série; com a série
  encerrada, Novo Jogo começa uma série nova
- Botão Menu volta para a abertura a qualquer momento

### Painel lateral

Coluna otimizada no princípio "menos é mais": cada informação aparece
uma vez só.

- **Cartão do jogo**: nome, lado, pontos, ● marcando de quem é a vez
  e contador ↩ de desfazeres restantes, tudo numa olhada só, com a
  linha "Partida X de Y" embaixo
- **Narração**: frase dinâmica da batalha a cada lance
- **Jogadas especiais**: histórico com rolagem dos golpes da partida
- **Capturadas**: uma linha compacta por lado, some quando está vazia
- **Botões**: Novo Jogo em destaque, Desfazer e Menu lado a lado,
  Desistir com contorno vermelho e Sair vermelho fechando embaixo

### Regras da casa

- **Desistir**: pede confirmação mostrando o nome de quem desiste.
  Quem desiste é quem está na vez; o ponto vai para o adversário
- **Desfazer**: 3 por jogador, por partida. Contra o computer volta
  a rodada inteira e gasta 1 do jogador. No 2 Players, gasta de quem
  fez o último lance. Partida encerrada, o desfazer trava
- **Rastro do lance**: origem e destino do último lance ficam
  destacados por 3 segundos. Em captura, a casa do destino pisca
  antes de firmar. En passant não pisca, porque a casa de destino
  está vazia
- **Ritmo do computer**: o Seguidor de Hades responde após 1,3s.
  Voltar ao menu nessa espera cancela a jogada pendente

### Como rodar

O jogo sempre roda da raiz do projeto com `python -m app.main`, porque
os imports usam o pacote `app`.

```bash
cd Jogo-Python-Chess
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

## 3. Jogadas especiais detectadas

Depois de cada lance, o jogo faz uma leitura de batalha: analisa o que
aconteceu e escolhe a narração pela prioridade do evento mais forte.
São 12 jogadas especiais registradas na caixa de registro:

### Golpes táticos

| Golpe | O que é | Como o jogo detecta |
|---|---|---|
| Garfo | Uma peça ataca duas peças valiosas ao mesmo tempo | Conta quantas peças inimigas valiosas (dama, torre, rei) a peça movida ataca |
| Cravada | Peça inimiga presa, não pode sair da frente do rei | Compara as peças cravadas antes e depois do lance, usando `is_pinned` |
| Xeque descoberto | Move uma peça e destampa o xeque de outra que estava escondida | Deu xeque, mas a peça movida não está entre quem ataca o rei |
| Sacrifício | Entrega peça valiosa em perigo por um plano maior | Peça em perigo valendo mais do que capturou |
| Invasão | Peça penetra nas duas últimas fileiras inimigas | Fileira de destino 7/8 para as douradas, 2/1 para as escuras |

### Lances especiais da regra

| Lance | O que é | Como o jogo detecta |
|---|---|---|
| En passant | Captura de peão na passagem, a mais rara do xadrez | `is_en_passant` do python-chess |
| Roque | Rei se abriga atrás da torre | `is_castling` do python-chess |
| Promoção | Peão chega na última fileira e vira dama | Lance só é legal promovendo |

### Momentos decisivos

| Momento | Como o jogo detecta |
|---|---|
| Xeque | `is_check` |
| Xeque-mate | `is_checkmate` |
| Empate | Rei afogado, material insuficiente, 75 lances ou repetição quíntupla |
| Captura forte | Capturou torre ou dama |

Também são detectados, mas não entram no registro de jogada especial,
de propósito: lance simples, captura comum (peão, cavalo ou bispo) e
peça em perigo (é aviso, não golpe; só vira registro se for
sacrifício).

A prioridade da narração é: mate > empate > xeque descoberto > xeque >
en passant > garfo > cravada > sacrifício > em perigo > promoção >
invasão > roque > captura forte > captura > simples.

## 4. O que foi utilizado para fazer

### Stack

- **Python 3** no Linux (Zorin OS), ambiente virtual (venv) e VS Code
- **CustomTkinter**: janela, menu, painel lateral, caixas de texto e
  botões
- **tkinter (Canvas)**: desenho do tabuleiro casa por casa, peças,
  destaque, bolinhas, anéis e rastro do lance
- **python-chess**: todas as regras do xadrez, movimentos legais,
  xeque, mate, empate, roque, en passant, cravada e ataques. Nenhuma
  regra foi reinventada na mão
- **Símbolos unicode** para as peças e para os 12 signos do zodíaco,
  sem imagens na V1

### Estrutura do projeto

```
Jogo-Python-Chess/
├── requirements.txt
├── DOCUMENTACAO-V1.7.md
└── app/
    ├── __init__.py   # marca a pasta como pacote Python
    ├── main.py       # ponto de entrada, só liga o programa
    ├── tema.py       # cores, medidas, signos e símbolos das peças
    ├── janela.py     # janela principal, menu, clique, série e rastro
    ├── tabuleiro.py  # desenho do tabuleiro, peças, destaque e destinos
    ├── painel.py     # painel lateral: cartão, caixas, capturadas e botões
    ├── jogo.py       # estado e regras (python-chess) e leitura de batalha
    ├── mensagens.py  # frases de narração e registro de jogada especial
    └── computador.py # Seguidor de Hades, escolha do lance da máquina
```

### Decisões de arquitetura

- **Lógica separada da interface**: o estado do jogo vive no
  python-chess dentro de `jogo.py`; a tela só desenha o que ele diz
- **Redesenho completo**: a cada mudança, o Canvas é apagado e
  redesenhado na ordem casas → rastro → destaque → destinos → peças,
  então a tela nunca dessincroniza da regra
- **Relatório do lance**: `tentar_mover` devolve um dicionário `info`
  com tudo que aconteceu no lance (captura, garfo, xeque etc.), lido
  parte antes e parte depois do lance ser aplicado; é esse relatório
  que alimenta a narração e o registro
- **Tema isolado**: cores e medidas ficam em `tema.py`, para a V2
  trocar o visual sem mexer na lógica
- **Painel sem regra**: o painel recebe os dados prontos e só mostra;
  quem decide é a janela
- **Construção em blocos**: cada bloco foi testado e aprovado antes
  do próximo, com o desenvolvedor como arquiteto e a IA como builder

## 5. Resumo do que foi feito

- Bloco 1: janela, tabuleiro azul noite e creme, moldura dourada,
  coordenadas e 12 signos do zodíaco
- Modularização do projeto na pasta `app/`, um arquivo por
  responsabilidade
- Bloco 2: peças unicode douradas e escuras na posição inicial,
  vindas do python-chess
- Bloco 3: clique para selecionar, destaque dourado, bolinhas de
  destino, anel de captura, mover e capturar
- Bloco 4: painel lateral com turno, caixa de mensagens, peças
  capturadas e botões Novo Jogo e Desfazer
- Bloco 5: xeque, xeque-mate, empate, promoção automática para dama,
  tabuleiro travando no fim da partida e frases dinâmicas de narração
- V1.1: leitura de batalha com garfo, invasão e peça em perigo
- V1.2: en passant, cravada, xeque descoberto e sacrifício
- Caixa de jogada especial virando histórico com rolagem
- Menu de abertura com modo de jogo e nomes, botão Menu e botão
  Sair vermelho
- Vs Computer: Seguidor de Hades em `computador.py`

### Pacote pré-GitHub, fechando a V1.7

- Bloco 1: série melhor de 3/5/7 e placar, empate valendo ½,
  campeão ao passar da metade
- Bloco 1.1: otimização da coluna lateral, cartão do jogo juntando
  identificação, placar e turno; capturadas compactas
- Bloco 2: botão Desistir com confirmação e ponto para o adversário
- Bloco 3: desfazer limitado a 3 por jogador por partida, com
  contador no cartão e trava com a partida encerrada
- Bloco 4: rastro de origem e destino por 3s, captura piscando,
  ritmo de 1,3s do computer e cancelamento da jogada pendente ao
  voltar ao menu

Resultado: V1.7 jogável, completa e aprovada.

## 6. O que falta implementar

- **Espeto**: o único golpe tático da lista que ficou de fora. É o
  contrário da cravada: ataca uma peça valiosa, ela foge e atrás dela
  tinha outra peça. O python-chess não entrega pronto, precisa andar
  pela linha atrás da peça atacada
- **Escolha da peça na promoção**: hoje promove automático para dama;
  falta a janelinha para escolher torre, bispo ou cavalo

## 7. Observação para a V2

Primeiro passo da V2, antes de qualquer visual novo: quebrar o
`janela.py`, que acumulou menu e série. Menu vira `app/menu.py` e a
regra da série vira `app/serie.py`, com o jogo testado como rede de
segurança.

Escopo já levantado para a V2:

- **Exércitos temáticos**: Atena, Poseidon, Apolo, Ártemis, Zeus e
  Hades. O Jogador 1 escolhe o exército e levanta o tema e o
  tabuleiro dele; o computer sorteia um diferente; no 2 Players, os
  dois escolhem sem repetir
- Tabuleiros e peças próprios de cada exército, no lugar dos
  símbolos unicode
- Nome do computer acompanhando o exército, por exemplo Seguidor de
  Ártemis, com identificação e narração usando os nomes dos exércitos
- Coluna 1 em Canvas com peças deslizando e peça capturada caindo
- Som ambiente
- Texturas nas casas e fundo estrelado
- Relógio de partida
- Salvar e carregar partida
- Detectar o espeto e completar a coleção de golpes especiais

A decisão do escopo da V2 é do arquiteto do projeto.
