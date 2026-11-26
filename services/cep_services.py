from requests import get
from requests.exceptions import RequestException

def receber_cep(msg, bot):
    local = []
    #checar se é válido, se sim, faz a requisição na api e retorna o bairro, perguntando ao usuário se está correto
    cep = msg.text.strip().replace('-', '').replace('.', '').replace(' ', '')

    if len(cep) != 8 or cep.isdigit() == False:
        bot.reply_to(msg, 'CEP inválido! informe 8 números')
        resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
        bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot))
        return

    try:
        requisicao = get(f'https://viacep.com.br/ws/{cep}/json/')
        requisicao.raise_for_status()
        dados = requisicao.json()

        #cep inexistente
        if dados.get('erro'):
            bot.reply_to(msg, 'CEP inexistente')
            resposta = bot.send_message(msg.chat.id, 'Digite um CEP válido')
            bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot))
            return

        estado = dados['estado']
        bairro = dados['bairro']
        local.append(estado)
        local.append(bairro)
        local.append(cep)
        resposta = bot.send_message(msg.chat.id, f'CEP encontrado.\n'
                                     f'Bairro: {bairro}\n'
                                     f'Estado: {estado}\n' 
                                     f'Está correto? [s/n] ')
        bot.register_next_step_handler(resposta, lambda mensagem: confirmar_cep(mensagem, bot))

    except RequestException as erro:
        print(erro)

    else:
        return local

def confirmar_cep(msg, bot):

    if msg.text.strip().lower()[:1] == 's':
        bot.send_message(msg.chat.id, 'CEP confirmado')
        return 0
    
    elif msg.text.strip().lower()[:1] == 'n':
        resposta = bot.send_message(msg.chat.id, 'Informe seu CEP novamente: ')
        bot.register_next_step_handler(resposta, lambda mensagem: receber_cep(mensagem, bot))

    else:
        resposta = bot.send_message(msg.chat.id, 'Digite apenas sim ou não')
        bot.register_next_step_handler(resposta, lambda mensagem: confirmar_cep(mensagem, bot))

#testar validação de cep, digitar cep valido e invalido de inicio, confirmar, n confirmar, confirmar errado e refazer 
