from telebot import TeleBot, types
from services import cep_services
from config import tele_key
from user import Usuario

bot = TeleBot(tele_key) #criação do objeto bot usado, a variavel bot representa nosso bot
usuarios = {}

#o start vai disparar o sobre e um guia de uso
@bot.message_handler(commands=['start']) #aqui é comandos, faça para iniciar, sobre, contato, etc.
def bem_vindo(msg):     #message  ´é a mensage do usuario
    bot.reply_to(msg, 'Bem vindo ao seu bot que diz se você leva ou não um casaco') #responda para (mensagem informada no decorador, mensagem a ser enviada)
    sobre(msg)
    configurar(msg)
    #informar os comandos (fazer os botões de comandos)

@bot.message_handler(commands=['sobre'])
def sobre(msg):
    bot.reply_to(msg, 'Este é um bot de previsão climática que puxa 3 fontes de previsão e retorna o clima e recomendações de acordo com o tempo de sua localidade')

#aqui o usuario vai fornecer o cep e talvez suas preferencias, vai ser criado um objeto usuario com essas informações
@bot.message_handler(commands=['configurar'])
def configurar(msg):
    resposta = bot.send_message(msg.chat.id, 'Vamos fazer a configuração de usuário\nInforme seu cep (apenas números)') #recebe a mensagem do usuario
    bot.register_next_step_handler(resposta, lambda mensagem: cep_services.receber_cep(mensagem, bot, salvar_usuario)) #próximo passo
    #bot vai confirmar se o endereço é do usuario ai vai salvar na classe usser

@bot.message_handler(commands=['meu_endereço'])
def meu_endereco(msg):
    usuario = usuarios.get(msg.from_user.id)
    try:
        bot.send_message(msg.chat.id, f'Estado: {usuario.estado}/{usuario.uf}\n'
                        f'Cidade: {usuario.cidade}\n'
                        f'Bairro: {usuario.bairro}\n'
                        f'Cep: {usuario.cep}')
    except AttributeError as erro:
        bot.send_message(msg.chat.id, 'Nenhum endereço cadastrado, mande o comando /configurar para cadastrar um endereço')

def salvar_usuario(msg, local):
    estado, cidade, bairro, uf, cep = local
    usuario = Usuario(msg.chat.id, estado, cidade, bairro, uf,cep)
    usuarios[msg.from_user.id] = usuario #a chave vai ser o id, os dados vão ser os valores {id}: {cep, bairro, etc}

bot.infinity_polling()
