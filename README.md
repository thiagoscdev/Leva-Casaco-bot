# Leva Casaco 🌦️

Chatbot meteorológico para Telegram que consulta diferentes fontes de previsão do tempo, compara os dados disponíveis e apresenta ao usuário uma interpretação das condições climáticas.

O objetivo do projeto é reduzir a dependência de uma única fonte meteorológica, facilitar a compreensão da previsão para a localidade consultada e gerar recomendações de acordo com o tempo daquele dia.

> **Status:** em desenvolvimento. Este README descreve a arquitetura planejada e distingue as funcionalidades da primeira versão das evoluções previstas. Os nomes e assinaturas das funções são propostas iniciais e podem ser ajustados durante a implementação.

## 1. Objetivo e funcionamento

O usuário informa um CEP para identificar bairro, cidade e estado. Essa localidade será definida como sua localização padrão, permitindo consultas rápidas na região. Também será possível pesquisar a previsão para outros locais sem substituir necessariamente a localização padrão.

Na primeira versão, o chatbot apresentará uma previsão meteorológica geral para o dia da consulta. A recomendação de atividades faz parte do escopo do projeto, mas será desenvolvida em uma etapa posterior.

### Fluxo principal

1. O usuário inicia a conversa pelo Telegram.
2. Informa seu CEP ou escolhe pesquisar outra localidade.
3. O sistema consulta o serviço ViaCEP para obter os dados do endereço.
4. O sistema obtém as coordenadas geográficas da localidade por meio de um serviço de geocodificação.
5. As três APIs meteorológicas são consultadas.
6. Os retornos são tratados, validados e normalizados para permitir a comparação.
7. O sistema consolida os dados disponíveis.
8. O Gemini interpreta os dados consolidados e prepara a resposta.
9. O Telegram envia a previsão ao usuário.

## 2. Funcionalidades

### Primeira versão

- [ ] Iniciar interação pelo Telegram.
- [ ] Consultar CEP e identificar bairro, cidade e estado.
- [ ] Definir uma localização padrão para o usuário.
- [ ] Permitir consulta para outra localidade.
- [ ] Obter coordenadas geográficas da localidade.
- [ ] Consultar três fontes meteorológicas.
- [ ] Validar e padronizar os dados recebidos.
- [ ] Comparar e consolidar as previsões disponíveis.
- [ ] Apresentar uma previsão meteorológica geral para o dia da consulta.
- [ ] Tratar erros de conexão, respostas inválidas e indisponibilidade das APIs.

### Evoluções previstas

- [ ] Solicitar uma atividade desejada pelo usuário.
- [ ] Avaliar as condições meteorológicas em relação à atividade informada.
- [ ] Gerar recomendações contextualizadas sobre a realização da atividade.
- [ ] Aprimorar a apresentação e o detalhamento das respostas.

### Fora do escopo da primeira versão

- Seleção de datas futuras ou passadas pelo usuário.
- Seleção de horários específicos.
- Banco de dados para persistência das preferências.

## 3. Tecnologias, bibliotecas e serviços

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do projeto. |
| pyTelegramBotAPI (`TeleBot`) | Receber mensagens e enviar respostas pelo Telegram. |
| Requests | Realizar requisições HTTP às APIs externas. |
| Pydantic | Validar e estruturar os dados meteorológicos. |
| python-dotenv | Carregar configurações e chaves do arquivo `.env`. |
| google-genai | Integrar o sistema ao modelo Gemini. |
| polars | Transformação de dados dict() para CSV usado no geocodebr
| geocodebr | serviço de geocodificação brasileiro |
| Open-Meteo | Fonte de dados meteorológicos. |
| OpenWeather | Fonte de dados meteorológicos. |
| WeatherAPI | Fonte de dados meteorológicos. |
| ViaCEP | Serviço consultado via `requests` para obter dados do CEP. |
| Git e GitHub | Versionamento e hospedagem do código. |

**Observação sobre localização:** o ViaCEP retorna informações do endereço, como bairro, localidade e UF, mas não latitude e longitude. Por isso, o sistema também precisará de uma etapa de geocodificação. A proposta inicial é utilizar a API de Geocoding do Open-Meteo, que recebe o nome da localidade e retorna coordenadas. A consulta meteorológica do Open-Meteo também exige latitude e longitude.

Documentação: [ViaCEP](https://viacep.com.br/), [Open-Meteo Geocoding](https://open-meteo.com/en/docs/geocoding-api) e [Open-Meteo Forecast](https://open-meteo.com/en/docs).

## 4. Estrutura de diretórios

```text
projeto_bot/
│
├── main.py
├── config.py
├── bot_handlers.py
│
├── providers/
│   ├── __init__.py
│   ├── open_meteo.py
│   ├── openweather.py
│   └── weatherapi.py
│
├── services/
│   ├── __init__.py
│   ├── cep_service.py
│   ├── geocoding_service.py
│   ├── weather_service.py
│   └── gemini_service.py
│
├── schemas/
│   ├── __init__.py
│   └── weather_schema.py
│
├── utils/
│   ├── __init__.py
│   └── weather_utils.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Responsabilidade dos módulos

| Arquivo/módulo | Responsabilidade |
|---|---|
| `main.py` | Criar/configurar o bot e iniciar o polling. Deve concentrar o ponto de entrada da aplicação. |
| `config.py` | Carregar variáveis de ambiente e verificar se as configurações obrigatórias estão presentes. |
| `bot_handlers.py` | Registrar comandos e mensagens, conduzir o fluxo da conversa e chamar os serviços necessários. Não deve concentrar a lógica de consumo e tratamento das APIs meteorológicas. |
| `providers/open_meteo.py` | Consultar a API meteorológica Open-Meteo e converter seu retorno para o formato interno definido pelo projeto. |
| `providers/openweather.py` | Consultar a API OpenWeather e normalizar seu retorno. |
| `providers/weatherapi.py` | Consultar a WeatherAPI e normalizar seu retorno. |
| `services/cep_service.py` | Validar o formato do CEP, consultar o ViaCEP e devolver os dados de endereço necessários. |
| `services/geocoding_service.py` | Converter a localidade identificada em coordenadas geográficas. |
| `services/weather_service.py` | Coordenar as consultas meteorológicas, validar disponibilidade das fontes e consolidar os dados comparáveis. |
| `services/gemini_service.py` | Enviar ao Gemini os dados já consolidados e obter uma interpretação em linguagem natural. |
| `schemas/weather_schema.py` | Definir modelos Pydantic para os dados de localização e previsão meteorológica. |
| `utils/weather_utils.py` | Reunir funções auxiliares reutilizáveis, como conversões de unidades e tratamento de valores. |

A separação entre `providers/` e `services/` é intencional: os *providers* conhecem os detalhes específicos de cada API; os *services* coordenam as etapas e aplicam as regras do sistema.

## 5. Funções previstas por módulo

As assinaturas abaixo são referências para orientar a implementação. Não indicam que as funções já estejam programadas.

### `services/cep_service.py`

```python
def consultar_cep(cep: str) -> dict | None:
    """Consulta o CEP e retorna os dados do endereço, se encontrados."""
```

Responsabilidades: validar se o CEP possui oito dígitos, realizar a requisição ao ViaCEP, tratar CEP inexistente e falhas HTTP e devolver apenas os campos necessários, como `bairro`, `localidade` e `uf`.

### `services/geocoding_service.py`

```python
def obter_coordenadas(cidade: str, estado: str) -> dict | None:
    """Localiza a cidade e retorna latitude e longitude."""
```

Responsabilidades: consultar o serviço de geocodificação, restringir a busca ao país/estado quando possível e tratar resultados vazios ou ambíguos.

### `providers/`

Cada provedor deverá expor uma função com comportamento equivalente, mesmo que os parâmetros e respostas originais das APIs sejam diferentes:

```python
def obter_previsao(latitude: float, longitude: float) -> dict | None:
    """Consulta a previsão na API correspondente e normaliza o retorno."""
```

### `services/weather_service.py`

```python
def obter_previsoes(latitude: float, longitude: float) -> list:
    """Consulta os provedores meteorológicos disponíveis."""


def consolidar_previsoes(previsoes: list) -> dict | None:
    """Valida, compara e consolida previsões compatíveis."""
```

A consolidação deverá comparar períodos e variáveis equivalentes. Unidades diferentes precisam ser convertidas antes da comparação. Dados ausentes devem permanecer identificados como ausentes, e não ser tratados como zero. Se uma fonte falhar, o sistema deverá informar ou considerar essa limitação. Como regra inicial, recomenda-se exigir pelo menos duas fontes válidas para produzir uma análise consolidada.

### `services/gemini_service.py`

```python
def gerar_analise(previsao_consolidada: dict) -> str:
    """Envia os dados consolidados ao Gemini e retorna a interpretação."""
```

O Gemini será responsável por interpretar e explicar os dados recebidos, não por calcular médias ou preencher informações ausentes. A consolidação numérica deve ocorrer antes, no `weather_service.py`.

Em uma etapa futura, a função poderá receber também a atividade informada pelo usuário para gerar uma recomendação contextualizada.

### `bot_handlers.py`

Responsabilidades previstas:

- Registrar `/start` e `/help`.
- Receber e validar o CEP informado.
- Permitir que o usuário escolha a localização padrão ou pesquise outro local.
- Chamar os serviços de localização e previsão.
- Enviar a resposta final pelo Telegram.
- Apresentar mensagens compreensíveis quando ocorrerem erros.

## 6. Fluxo de dados entre os módulos

```mermaid
flowchart TD
    A[Usuário no Telegram] --> B[bot_handlers.py]
    B --> C[cep_service.py]
    C --> D[ViaCEP]
    C --> E[geocoding_service.py]
    E --> F[Open-Meteo Geocoding]
    F --> G[Latitude e longitude]
    G --> H[weather_service.py]
    H --> I[Open-Meteo]
    H --> J[OpenWeather]
    H --> K[WeatherAPI]
    I --> L[Validação e normalização]
    J --> L
    K --> L
    L --> M[Pydantic / consolidação]
    M --> N[gemini_service.py]
    N --> O[Resposta interpretada]
    O --> B
    B --> P[Usuário no Telegram]
```

## 7. Configuração do ambiente

### Pré-requisitos

- Python 3 instalado.
- Conta e bot criado no Telegram, com token obtido pelo BotFather.
- Chaves de acesso do Gemini, OpenWeather e WeatherAPI.
- Git instalado.

### Criar e ativar o ambiente virtual

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Instalar dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Configurar variáveis de ambiente

Copie `.env.example` para `.env` e preencha as chaves:

```env
TELEGRAM_BOT_TOKEN=
GEMINI_API_KEY=
OPENWEATHER_API_KEY=
WEATHERAPI_API_KEY=
```

O Open-Meteo não exige chave para o uso público não comercial coberto pelo serviço. Verifique as condições e limites aplicáveis ao uso pretendido.


## 8. Execução

Com o ambiente virtual ativado e o `.env` configurado:

```bash
python main.py
```

A primeira versão utilizará *polling* com `TeleBot`. Portanto, o processo Python precisa permanecer em execução para que o bot receba atualizações.

## 9. Estado e localização padrão

O projeto não utilizará banco de dados nesta primeira versão. A localização padrão poderá ser mantida em memória durante a execução do bot, associada ao identificador do chat/usuário.

Isso significa que a localização poderá ser perdida quando o processo for encerrado ou reiniciado. Persistir essa preferência entre reinicializações exigiria adicionar algum mecanismo de armazenamento, o que fica fora do escopo atual.

## 10. Cuidados na consolidação meteorológica

- Comparar previsões referentes ao mesmo dia e período.
- Padronizar unidades antes de comparar os valores.
- Não converter dados ausentes em zero.
- Tratar separadamente falhas HTTP, limites de requisição e respostas inválidas.
- Registrar quais fontes contribuíram para a previsão consolidada.
- Não apresentar uma conclusão como se as três fontes tivessem respondido quando alguma estiver indisponível.
- Manter os cálculos e a consolidação no código Python; utilizar o Gemini para interpretação textual.

## 11. Versionamento

O projeto utiliza Git e GitHub. A branch `main` deve representar a versão estável. Para desenvolver funcionalidades isoladas, podem ser criadas branches de trabalho, por exemplo:

```bash
git switch -c feature/cep-service
```

Após implementar e testar:

```bash
git add .
git commit -m "feat: adiciona serviço de consulta de CEP"
git switch main
git merge feature/cep-service
git push origin main
```

## 12. Etapas

1. Organizar a estrutura de diretórios e mover a consulta de CEP para `services/cep_service.py`. //
2. Configurar e validar o carregamento das variáveis de ambiente. //
3. Implementar a identificação da localidade e a obtenção das coordenadas.  /
4. Implementar e testar individualmente cada provedor meteorológico.  /
5. Criar os modelos Pydantic e a consolidação das previsões.
6. Integrar o Gemini para interpretar a previsão consolidada.
7. Integrar o fluxo completo ao Telegram.
8. Desenvolver a recomendação de atividades como evolução do projeto.
