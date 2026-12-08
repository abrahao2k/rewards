# Faça login no bing.com e execute uma busca para
# que a tela fique no ponto correto de rodar a automação

def executar():
    
    import pyautogui   # automação
    import pyperclip   # para colar palavras ao invés de digitar (acentos aparecem sem problemas)
    import random      # sorteios
    import winsound    # bipes

    qtd = 17           # quantidade de repetições

    pyautogui.FAILSAFE = True  # Segurança: mover o mouse para o canto superior esquerdo interrompe o script.
    
    pyautogui.PAUSE = 1        # aguarda 1 segundo entre cada comando

    palavras = random.sample(lista, qtd) # sorteia os itens da lista

    print(palavras)  # mostra o que será usado

    print("\n Dê ALT + TAB para o navegador. A automação inicia em 5 segundos...")
    
    pyautogui.sleep(5)

    try:

        for num, texto in enumerate(palavras, start=1): # captura o número da repetição e o texto atual
            
            #pyautogui.click(x=419, y=133) # firefox 768p (notebook)
            pyautogui.click(x=404, y=119)  # edge 1080p (desktop)
            
            pyautogui.hotkey("ctrl","a")   # marca a pesquisa anterior
            pyautogui.press("delete")      # apaga a pesquisa anterior
            
            pyperclip.copy(texto + " " + str(num) )  # copia o texto atual e o número da repetição
            pyautogui.hotkey("ctrl","v")        # cola o texto atual
            pyautogui.press("enter")            # dispara a pesquisa
            
            pyautogui.sleep(random.randint(0,9)+7)  # aguarda antes

        for x in range (3): winsound.Beep(2500, 200)

        pyautogui.alert("Automação concluída!")

    except pyautogui.FailSafeException:
        pyautogui.alert("Automação interrompida!")

## DADOS #############################################################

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

### INICIAR EXECUÇÃO ######################################################################

executar()
