from requests import get
from requests.exceptions import RequestException
from . import geocoding


def receber_cep(msg, bot, salvar_usuario):
    #checar se é válido, se sim, faz a requisição na api e retorna o bairro, perguntando ao usuário se está correto
    cep = msg.text.strip().replace('-', '').replace('.', '').replace(' ', '')

    if len(cep) != 8 or cep.isdigit() == False:
        bot.reply_to(msg, 'CEP inválido! informe 8 números')
        resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
        bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot, salvar_usuario))
        return

    try:
        requisicao = get(f'https://viacep.com.br/ws/{cep}/json/')
        requisicao.raise_for_status()
        dados = requisicao.json()

        #cep inexistente
        if dados.get('erro'):
            bot.reply_to(msg, 'CEP inexistente')
            resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
            bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot, salvar_usuario))
            return

        estado = dados['estado'] #passar
        logradouro = dados['logradouro'] #passar
        bairro = dados['bairro'] #passar
        municipio = dados['localidade'] #passar
        uf = dados['uf'] #passar 

        local = {'estado': estado, 'uf': uf, 'municipio': municipio, 'bairro': bairro, 'logradouro': logradouro, 'cep': cep}
        resposta = bot.send_message(msg.chat.id, f'CEP encontrado.\n'
                                     f'Bairro: {bairro}\n'
                                     f'Estado: {estado}\n' 
                                     f'Está correto? [s/n] ')
        bot.register_next_step_handler(resposta, lambda mensagem: confirmar_cep(mensagem, bot, local, salvar_usuario))

    except RequestException as erro:
        print(erro)
        bot.send_message(msg.chat.id, 'Erro ao consultar CEP')

def confirmar_cep(msg, bot, local, salvar_usuario):
    if msg.text.strip().lower()[:1] == 's':
        bot.send_message(msg.chat.id, 'CEP confirmado')
        latitude, longitude = geocoding.codificacao(local)
        
        local['latitude'], local['longitude'] = latitude, longitude

        salvar_usuario(msg, local)
        return 
    
    elif msg.text.strip().lower()[:1] == 'n':
        resposta = bot.send_message(msg.chat.id, 'Informe seu CEP novamente: ')
        bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot, salvar_usuario))

    else:
        resposta = bot.send_message(msg.chat.id, 'Digite apenas sim ou não')
        bot.register_next_step_handler(resposta, lambda mensagem: confirmar_cep(mensagem, bot, local, salvar_usuario))


#chamar comando do geocoding passando a lista como parametro
#testar validação de cep, digitar cep valido e invalido de inicio, confirmar, n confirmar, confirmar errado e refazer 
