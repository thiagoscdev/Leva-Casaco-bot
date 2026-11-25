from requests import get
from requests.exceptions import RequestException


def receber_cep(msg, bot):
    #checar se é válido, se sim, faz a requisição na api e retorna o bairro, perguntando ao usuário se está correto
    global cep
    cep = msg.text.strip().replace('-', '').replace('.', '').replace(' ', '')

    if len(cep) != 8 and cep.isdigit() == False:
        bot.reply_to(msg, 'CEP inválido! informe 8 números')
        resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
        bot.register_next_step_handler(resposta, receber_cep)
        return

    try:
        requisicao = get(f'https://viacep.com.br/ws/{cep}/json/')
        requisicao.raise_for_status()
        dados = requisicao.json()

        #cep inexistente
        if dados.get('erro'):
            bot.reply_to(msg, 'CEP inexistente')
            resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
            bot.register_next_step_handler(resposta, receber_cep)
            return

        estado = dados['estado']
        bairro = dados['bairro']
        bot.reply_to(msg, f'CEP encontrado.\nBairro: {bairro}\nEstado: {estado}')

    except RequestException as erro:
        print(erro)
