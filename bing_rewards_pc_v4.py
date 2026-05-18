# PARA NAVEGADOR EDGE, TELA 1920 X 1080
# INICIE O SCRIPT E FAÇA ALT+TAB PARA A JANELA DO NAVEGADOR

import pyautogui
import time
import unicodedata
import random
import winsound

qtd = 30 # quantas buscas deve realizar

lista = [
    # Animais
    "gato", "cachorro", "elefante", "tigre", "leão", "panda", "coala", "cavalo", "girafa", "jacaré",
    "águia", "papagaio", "peixe-palhaço", "urso", "lobo", "raposa", "golfinho", "cervo", "zebra", "camaleão",
    "cobra", "coruja", "tatu", "tamanduá", "tubarão", "lagarto", "aranha", "pinguim", "gorila", "canguru",
    
    # Cantores
    "Michael Jackson", "Madonna", "Beyoncé", "Elvis Presley", "Freddie Mercury", "Shakira", "Justin Bieber", "Adele",
    "Ed Sheeran", "Rihanna", "Bruno Mars", "Lady Gaga", "Billie Eilish", "Mariah Carey", "Whitney Houston", "Celine Dion",
    "Frank Sinatra", "Taylor Swift", "Drake", "Katy Perry", "Selena Gomez", "Luis Fonsi", "Ozzy Osbourne", "Paul McCartney",
    "Elton John", "Bob Marley", "Jimi Hendrix", "Chester Bennington", "Chris Cornell", "Ariana Grande",

    # Roupas
    "camiseta", "calça jeans", "vestido", "tênis", "sapato", "jaqueta", "suéter", "cachecol", "chapéu", "óculos de sol",
    "saia", "blusa", "bermuda", "moletom", "meias", "luvas", "gravata", "colete", "biquíni", "terno",
    "pijama", "shorts", "regata", "cinto", "macacão", "casaco", "sandália", "uniforme", "boné", "traje de gala",

    # Objetos
    "copo", "caneta", "lápis", "celular", "relógio", "mochila", "chave", "livro", "computador", "televisão",
    "cadeira", "mesa", "sofá", "espelho", "controle remoto", "bola", "boneca", "brinquedo", "instrumento musical", "abajur",
    "travesseiro", "câmera", "fones de ouvido", "microfone", "prancha de surf", "bandeira", "carteira", "bateria", "cadeado", "escova de cabelo",

    # Atores
    "Tom Cruise", "Angelina Jolie", "Johnny Depp", "Leonardo DiCaprio", "Will Smith", "Robert Downey Jr.", "Brad Pitt",
    "Scarlett Johansson", "Morgan Freeman", "Natalie Portman", "Keanu Reeves", "Denzel Washington", "Emma Watson",
    "Meryl Streep", "Chris Hemsworth", "Tom Hanks", "Anne Hathaway", "Hugh Jackman", "Joaquin Phoenix", "Christian Bale",
    "Zendaya", "Ryan Reynolds", "Jennifer Aniston", "Nicole Kidman", "Jack Nicholson", "Halle Berry", "Benedict Cumberbatch", "Daniel Craig", "Margot Robbie", "Viola Davis",

    # Personagens de ficção
    "Harry Potter", "Homem-Aranha", "Batman", "Superman", "Mulher-Maravilha", "Thor", "Hulk", "Capitão América", "Darth Vader", "Yoda",
    "Goku", "Naruto", "Mickey Mouse", "Pikachu", "Sherlock Holmes", "Indiana Jones", "Wolverine", "James Bond", "Frodo", "Samwise",
    "Optimus Prime", "Godzilla", "King Kong", "Coringa", "Deadpool", "Sonic", "Kratos", "Lara Croft", "Mario", "Luigi",

    # Aparelhos eletrônicos
    "smartphone", "notebook", "tablet", "console de videogame", "smartwatch", "drone", "impressora", "roteador", "fone bluetooth", "microondas",
    "geladeira", "câmera digital", "mouse", "teclado", "HD externo", "monitor", "TV 4K", "ventilador", "caixa de som", "projetor",
    "rádio", "GPS", "scanner", "fogão elétrico", "luminária LED", "webcam", "controle de videogame", "speaker inteligente", "DVD player", "refrigerador portátil",

    # Esportes
    "futebol", "basquete", "vôlei", "tênis", "natação", "ginástica", "ciclismo", "boxe", "golfe", "corrida",
    "surfe", "esgrima", "judô", "karatê", "skate", "remo", "hipismo", "hóquei", "beisebol", "badminton",
    "handebol", "parkour", "patinação", "rugby", "polo aquático", "automobilismo", "escalada", "triatlo", "crossfit", "tiro esportivo",

    # Linguagens de programação
    "Python", "JavaScript", "C++", "C#", "Java", "Ruby", "Swift", "Go", "PHP", "HTML",
    "CSS", "TypeScript", "R", "MATLAB", "Kotlin", "SQL", "Perl", "Scala", "Rust", "Lua",

    # Comidas e frutas
    "pizza", "hambúrguer", "chocolate", "sushi", "lasanha", "pão de queijo", "feijoada", "churrasco", "bolo", "sopa",
    "banana", "maçã", "laranja", "uva", "morango", "manga", "pera", "kiwi", "melancia", "coco"
]


def remover_acentos(string):
    nfkd_string = unicodedata.normalize('NFKD', string)
    return "".join([c for c in nfkd_string if not unicodedata.combining(c)])

pyautogui.PAUSE = 1

lista_palavras = random.sample(lista, qtd) #sorteia 30 itens

palavras = [remover_acentos(palavra.lower()) for palavra in lista_palavras] #tudo minusculo

#palavras.sort() #ordem alfabética

print(palavras)

time.sleep(5)

for texto in palavras:
    #pyautogui.click(x=419, y=133) #firefox 768p (notebook)
    pyautogui.click(x=404, y=119) #edge 1080p (desktop)
    pyautogui.hotkey("ctrl","a")
    pyautogui.press("delete")
    pyautogui.write(texto + " " + str(palavras.index(texto)+1))
    pyautogui.press("enter")
    time.sleep(7)


for x in range (3): winsound.Beep(2500, 200)

#print(pyautogui.position()) #obter a posição atual do mouse
