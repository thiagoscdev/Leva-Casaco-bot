from telebot import TeleBot, types
from config import tele_key

bot = TeleBot(tele_key) #criação do objeto bot usado, a variavel bot representa nosso bot

#o start vai disparar o sobre e um guia de uso
@bot.message_handler('start') #aqui é comandos, faça para iniciar, sobre, contato, etc.
def bem_vindo(msg):     #message  ´é a mensage do usuario
    bot.reply_to(msg, 'Bem vindo ao seu bot que diz se você leva ou não um casaco') #responda para (mensagem informada no decorador, mensagem a ser enviada)
    sobre(msg)
    guia(msg)

@bot.message_handler('sobre')
def sobre(msg):
    bot.reply_to(msg, 'Este é um bot de previsão climática que puxa 3 fontes de previsão e retorna o clima e recomendações de acordo com o tempo')

@bot.message_handler('guia')
def guia(msg):
    bot.reply_to(msg, 'Comece informando seu cep') #se o cpf não for informado antes, envie, se ele já foi, nao envie

bot.infinity_polling()

