# ANTES DE INICIAR, DEIXAR O BING DO CELULAR JÁ NA TELA DE PESQUISA 
# COM ALGUMA COISA DIGITADA NA CAIXA DE TEXTO

def posicao_xy(letra):
    if   letra == 'q' : return [760, 773]
    elif letra == 'w' : return [807, 773]
    elif letra == 'e' : return [848, 773]
    elif letra == 'r' : return [891, 773]
    elif letra == 't' : return [938, 773]
    elif letra == 'y' : return [982, 773]
    elif letra == 'u' : return [1026, 773]
    elif letra == 'i' : return [1075, 773]
    elif letra == 'o' : return [1114, 773]
    elif letra == 'p' : return [1162, 773]

    elif letra == 'a' : return [782, 831]
    elif letra == 's' :	return [825, 831]
    elif letra == 'd' :	return [870, 831]
    elif letra == 'f' :	return [914, 831]
    elif letra == 'g' :	return [959, 831]
    elif letra == 'h' :	return [1002, 831]
    elif letra == 'j' :	return [1051, 831]
    elif letra == 'k' :	return [1093, 831]
    elif letra == 'l' :	return [1135, 831]

    elif letra == 'z' : return [828, 892]
    elif letra == 'x' : return [872, 892]
    elif letra == 'c' : return [914, 892]
    elif letra == 'v' : return [961, 892]
    elif letra == 'b' : return [1007, 892]
    elif letra == 'n' : return [1049, 892]
    elif letra == 'm' : return [1095, 892]

    else : return [977, 954] # espaço


import pyautogui
import time

pyautogui.PAUSE = 1

# 20 REPETIÇÕES PARA OBTER OS 60 PONTOS
alfabeto = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t']

print("Começou...")

time.sleep(5) # tempo para o usuário mudar para a janela do scrcpy

for letra in alfabeto:

    pyautogui.moveTo(x=963, y=100) # clica na caixa de pesquisa
    pyautogui.leftClick()

    pyautogui.moveTo(x=1135, y=100) # clica no botao excluir texto
    pyautogui.leftClick()

    # clica no teclado virtual para digitar uma letra
    pos = posicao_xy(letra)
    pyautogui.moveTo(x=pos[0], y=pos[1])
    pyautogui.leftClick()

    #clicar no combo com uma opcao de pesquisa fornecida pelo sistema
    pyautogui.moveTo(x=870, y=370)
    pyautogui.leftClick()

    time.sleep(4) # aguarda a pesquisa carregar antes de repetir com a próxima letra

# alerta sonoro indicando o fim da execução
import winsound
frequency = 2500
duration = 200
for x in range (5): winsound.Beep(frequency, duration)