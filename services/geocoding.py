#do cep_services, pegar a lista chamada lista e jogar nessa api abaixo,
#testar verificações para cidades com nomes parecidos
#ibge-geodata para fazer a confirmação do endereço, ele recebe as coordenadas, compara com os dados do cep_servies, se estiver certo procede, senão ele dá um false e escolhe outro endereço
#usar geocodebr e verificar com ibge-geodata (exige diversos testes)

from geocodebr import geocode, definir_campos
import polars as pl
#importar a função para cep_services e testar com ceps diferentes, incluindo da sua avó rosa, tratar campos vazios

#criar funcção que recebe lista como parametro
def codificacao(lista):
    #lista é os dados de endereço
    lista = pl.DataFrame({
        "estado": lista["uf"],
        "municipio": lista["municipio"],
        "localidade": lista["bairro"],  #nome do bairro
        "logradouro": lista["logradouro"],  #nome da rua
        "cep": lista["cep"]
    })

    #aqui são os nomes pro geocodebr

    campos = definir_campos(
    estado="estado",
    municipio="municipio",
    localidade="localidade",
    logradouro="logradouro",
    cep="cep"
)
    
    
    resultado = geocode(
        enderecos=lista,
        campos_endereco=campos,
        resultado_completo=True,
        resolver_empates=False,
    )

    latitude = resultado['lat'][0]
    longitude = resultado['lon'][0]

    return latitude, longitude
    #limitações: em cidades com menos de 50 mil pessoas, as ruas n tem cep proprio, isso gera imprecisão em consultas de cidades pequenas, sendo necessário o usuario informar nome da rua e municipio, pode ser deixado para um atualização
    #proxima etapa: continuar testes e verificar precisão, endereços duplicados
