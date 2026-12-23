# ============================================================
# MENSAGENS DO JOGO
# Frase simples pra lance simples, frase impactante pra
# lance forte. Pra adicionar frase nova, é só pôr na lista.
# ============================================================

import random

NOMES = {
    "P": "peão", "N": "cavalo", "B": "bispo",
    "R": "torre", "Q": "dama", "K": "rei",
}

FRASES = {
    "simples": [
        "Um passo de cada vez rumo ao Santuário.",
        "O cosmo se move em silêncio...",
        "{peca} avança. A batalha continua.",
        "Estratégia também é uma forma de cosmo.",
    ],
    "captura": [
        "Golpe certeiro! O {capturada} inimigo caiu.",
        "O cosmo explodiu: {capturada} capturado!",
        "{peca} derruba o {capturada}. Que força!",
    ],
    "captura_forte": [
        "IMPACTO TOTAL! O {capturada} foi destruído!",
        "Que cosmo avassalador! Caiu o {capturada}!",
        "A casa do zodíaco tremeu com essa captura!",
    ],
    "xeque": [
        "XEQUE! O rei inimigo está encurralado!",
        "O cosmo pressiona o rei... é xeque!",
        "Perigo! O rei precisa escapar agora!",
    ],
    "roque": [
        "O rei se abriga atrás de sua armadura. Roque!",
        "Defesa reforçada: roque realizado.",
    ],
    "promocao": [
        "O peão despertou seu verdadeiro cosmo e virou DAMA!",
        "Ascensão! Um novo poder nasce no tabuleiro!",
    ],
    "mate": [
        "XEQUE-MATE! O Santuário tem um vencedor!",
        "O cosmo final decidiu a batalha. XEQUE-MATE!",
    ],
    "empate": [
        "Os cosmos se equilibraram. Empate.",
        "Nenhum dos lados cedeu. Batalha empatada.",
    ],
        "garfo": [
        "GARFO! O {peca} ameaça duas peças ao mesmo tempo!",
        "Ataque duplo! O inimigo não consegue salvar tudo!",
        "O {peca} invadiu e espalhou o caos nas fileiras inimigas!",
    ],
    "invasao": [
        "INVASÃO! O {peca} penetrou o território inimigo!",
        "O {peca} cruzou as linhas inimigas. Que coragem!",
        "Zona de perigo: o {peca} está fundo no campo adversário!",
    ],
    "em_perigo": [
        "CUIDADO! O {peca} ficou exposto ao contra-ataque!",
        "O {peca} avançou demais... está em perigo!",
        "Cosmo em risco: o {peca} pode cair no próximo lance!",
    ],
        "en_passant": [
        "EN PASSANT! O peão capturou na passagem, que golpe raro!",
        "Captura fantasma! Isso é en passant!",
    ],
    "cravada": [
        "CRAVADA! A peça inimiga não pode se mover!",
        "Preso pelo olhar do cosmo: cravada perfeita!",
    ],
    "xeque_descoberto": [
        "XEQUE DESCOBERTO! O cosmo oculto se revelou!",
        "Era uma armadilha! O xeque veio de quem estava escondido!",
    ],
    "sacrificio": [
        "SACRIFÍCIO! Entregou a peça por um plano maior!",
        "Que coragem: o {peca} se oferece em sacrifício!",
    ],
}

def gerar_mensagem(info):
    if info["mate"]:
        tipo = "mate"
    elif info["empate"]:
        tipo = "empate"
    elif info["xeque_descoberto"]:
        tipo = "xeque_descoberto"
    elif info["xeque"]:
        tipo = "xeque"
    elif info["en_passant"]:
        tipo = "en_passant"
    elif info["garfo"]:
        tipo = "garfo"
    elif info["cravada"]:
        tipo = "cravada"
    elif info["sacrificio"]:
        tipo = "sacrificio"
    elif info["em_perigo"]:
        tipo = "em_perigo"
    elif info["promocao"]:
        tipo = "promocao"
    elif info["invasao"]:
        tipo = "invasao"
    elif info["roque"]:
        tipo = "roque"
    elif info["capturada"] in ("Q", "R"):
        tipo = "captura_forte"
    elif info["capturada"]:
        tipo = "captura"
    else:
        tipo = "simples"

    frase = random.choice(FRASES[tipo])
    texto = frase.format(
        peca=NOMES[info["peca"]].capitalize(),
        capturada=NOMES[info["capturada"]] if info["capturada"] else "",
    )
    return tipo, texto


# ------------------------------------------------------------
# REGISTRO DE JOGADA ESPECIAL
# Narração é emoção, isso aqui é fato: quem fez o quê
# ------------------------------------------------------------
NOMES_ESPECIAIS = {
    "garfo": "um GARFO",
    "cravada": "uma CRAVADA",
    "xeque_descoberto": "um XEQUE DESCOBERTO",
    "en_passant": "um EN PASSANT",
    "sacrificio": "um SACRIFÍCIO",
    "invasao": "uma INVASÃO",
    "roque": "um ROQUE",
    "promocao": "uma PROMOÇÃO",
    "xeque": "um XEQUE",
    "mate": "XEQUE-MATE",
    "empate": "EMPATE",
    "captura_forte": "uma CAPTURA FORTE",
}

def texto_especial(tipo, douradas):
    # Lance comum não é especial: devolve None e a caixa não muda
    if tipo not in NOMES_ESPECIAIS:
        return None

    quem = "Douradas fizeram" if douradas else "Escuras fizeram"
    return f"⚡ {quem} {NOMES_ESPECIAIS[tipo]}!"