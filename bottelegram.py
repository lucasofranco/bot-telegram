import telebot

CHAVE_API = '7590121283:AAEmSFow5ZfIiTG_RjViBBJxlGK2MnAuME8'
luky_bot = telebot.TeleBot(CHAVE_API)

@luky_bot.message_handler(commands=['15h00'])
def horas15h00(mensagem):
    luky_bot.send_message(mensagem.chat.id, 'Filme reservado para as 15h00!')

@luky_bot.message_handler(commands=['19h25'])
def horas19h45(mensagem):
    luky_bot.send_message(mensagem.chat.id, 'Filme reservado para as 19h45!')

@luky_bot.message_handler(commands=['22h30'])
def horas22h30(mensagem):
    luky_bot.send_message(mensagem.chat.id, 'Filme reservado para as 22h30!')

@luky_bot.message_handler(commands=['TheBatman'])
def theBatman(mensagem):
    texto = '''
    Escolha um horário: (Clique no item)
    
    /15h00 - Sala 1
    /19h25 - Sala 7
    /22h30 - Sala 1'''

    luky_bot.send_message(mensagem.chat.id, texto)

@luky_bot.message_handler(commands=['Superman'])
def superman(mensagem):
    texto = '''
    Escolha um horário: (Clique no item)
    
    /15h00 - Sala 3
    /19h25 - Sala 2
    /22h30 - Sala 8'''

    luky_bot.send_message(mensagem.chat.id, texto)

@luky_bot.message_handler(commands=['MulherMaravilha'])
def mulherMaravilha(mensagem):
    luky_bot.send_message(mensagem.chat.id, 'Desculpa! Filme indisponível. Clique /aqui para iniciar')

#---------------------------------------------------------

def verificar(mensagem):
    return True

@luky_bot.message_handler(func=verificar)
def resposta_padrao(mensagem):
    texto = '''
    Escolha um filme para assistir (Clique no item):

    /TheBatman - morcegão mal
    /Superman - salva até esquilo 
    /MulherMaravilha - insana demais'''

    luky_bot.reply_to(mensagem, texto)

luky_bot.polling()