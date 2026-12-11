#!/usr/bin/python3

import random
import turtle

# ============================
# CONFIGURAÇÕES
# ============================
LARGURA = 900
ALTURA = 550
janela = turtle.Screen()
janela.title("PING PONG")
janela.bgcolor("black")
janela.setup(LARGURA, ALTURA)
janela.tracer(0)

# ============================
# PLACAR
# ============================
pontos_jogador = 0
pontos_ia = 0
placar = turtle.Turtle()
placar.hideturtle()
placar.color("white")
placar.penup()


def atualizar_placar():
    placar.clear()
    # Pontos do jogador (esquerda)
    placar.goto(-80, 185)
    placar.write(
        f"{pontos_jogador}", align="center", font=("Roboto Mono", 54, "bold")
    )
    # Pontos da IA (direita)
    placar.goto(80, 185)
    placar.write(
        f"{pontos_ia}", align="center", font=("Roboto Mono", 54, "bold")
    )


# ============================
# BORDAS HORIZONTAIS
# ============================
bordas = turtle.Turtle()
bordas.hideturtle()
bordas.color("white")
bordas.pensize(5)
bordas.penup()
bordas.goto(-450, 265)
bordas.pendown()
bordas.goto(450, 265)
bordas.penup()
bordas.goto(-450, -265)
bordas.pendown()
bordas.goto(450, -265)

# ============================
# LINHA CENTRAL TRACEJADA
# ============================
linha = turtle.Turtle()
linha.hideturtle()
linha.shape("square")
linha.color("white")
linha.shapesize(stretch_wid=0.9, stretch_len=0.35, outline=0)
linha.penup()

for y in range(-252, 260, 28):
    linha.goto(0, y)
    linha.stamp()

# ============================
# RAQUETE DO JOGADOR
# ============================
jogador = turtle.Turtle()
jogador.shape("square")
jogador.color("white")
jogador.shapesize(stretch_wid=4, stretch_len=0.8, outline=0)
jogador.penup()
jogador.goto(-420, 0)

# ============================
# RAQUETE DA IA
# ============================
ia = turtle.Turtle()
ia.shape("square")
ia.color("white")
ia.shapesize(stretch_wid=4, stretch_len=0.8, outline=0)
ia.penup()
ia.goto(420, 0)

# ============================
# BOLA PIXELADA
# ============================
bola = turtle.Turtle()
bola.shape("square")
bola.color("white")
bola.shapesize(stretch_wid=0.8, stretch_len=0.8, outline=0)
bola.penup()
bola.goto(0, 0)

# ============================
# VELOCIDADES
# ============================
vel_x = 8 * random.choice([-1, 1])
vel_y = 6 * random.choice([-1, 1])
VELOCIDADE_JOGADOR = 40
VELOCIDADE_IA = 12


# ============================
# CONTROLES
# ============================
def subir():
    jogador.sety(min(210, jogador.ycor() + VELOCIDADE_JOGADOR))


def descer():
    jogador.sety(max(-210, jogador.ycor() - VELOCIDADE_JOGADOR))


janela.listen()
janela.onkeypress(subir, "Up")
janela.onkeypress(descer, "Down")


# ============================
# MOVIMENTAÇÃO E COLISÕES
# ============================
def reiniciar_bola(direcao):
    global vel_x, vel_y
    bola.goto(0, 0)
    vel_x = 8 * direcao
    vel_y = 6 * random.choice([-1, 1])


def jogo():
    global pontos_jogador, pontos_ia
    global vel_x, vel_y

    # Movimento da bola
    bola.setx(bola.xcor() + vel_x)
    bola.sety(bola.ycor() + vel_y)

    # Paredes superior e inferior
    if bola.ycor() >= 255:
        bola.sety(255)
        vel_y *= -1
    if bola.ycor() <= -255:
        bola.sety(-255)
        vel_y *= -1

    # Colisão com jogador
    if (
        vel_x < 0
        and bola.xcor() <= -400
        and abs(bola.ycor() - jogador.ycor()) < 48
    ):
        bola.setx(-400)
        vel_x = abs(vel_x) * 1.04

    # Colisão com IA
    if (
        vel_x > 0
        and bola.xcor() >= 400
        and abs(bola.ycor() - ia.ycor()) < 48
    ):
        bola.setx(400)
        vel_x = -abs(vel_x) * 1.04

    # IA acompanha a bola
    if ia.ycor() < bola.ycor() - 8:
        ia.sety(min(215, ia.ycor() + VELOCIDADE_IA))
    elif ia.ycor() > bola.ycor() + 8:
        ia.sety(max(-215, ia.ycor() - VELOCIDADE_IA))

    # Ponto da IA
    if bola.xcor() < -445:
        pontos_ia += 1
        atualizar_placar()
        reiniciar_bola(1)

    # Ponto do jogador
    if bola.xcor() > 445:
        pontos_jogador += 1
        atualizar_placar()
        reiniciar_bola(-1)

    janela.update()
    # Atualização contínua
    janela.ontimer(jogo, 16)


# ============================
# INICIAR
# ============================
atualizar_placar()
jogo()
janela.mainloop()
