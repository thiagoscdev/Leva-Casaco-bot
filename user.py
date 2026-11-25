class User:
    def __init__(self, id, endereco=0):
        self.id = id
        self.endereco = endereco

    #getter e setter para endereco cep, endereco vai receber o bairro informado no cep via api
