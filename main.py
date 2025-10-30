# Projeto de Automação de Postagens no Instagram

'''
Observações importantes:
    1.  Primeiro, precisei preparar o ambiente virtual para o programa não fazer alterações
        em outros arquivos. 
            a) Criei e abri a pasta "Automação TecnoGO".
            b) Abri o terminal e digitei o comando para criar o ambiente: python -m venv .venv
            c) Ativei o ambiente criado: .\.venv\Scripts\activate
            d) Queria a versão exata do Python, então, digitei na lupa: > Python: Select Interpreter
            e) Selecionei o Python com ambiente virtual instalado, isolado dos outros arquivos do PC.
    
    2.  Instalei as bibliotecas necessárias para o código funcionar via terminal Prompt Comando:
            a) pip install instagrapi (Biblioteca que "conversa" com o instagram e automatiza)
            b) pip install python-dotenv (Biblioteca para carregar arquivos .env fora do código)
                Obs.: Criei um arquivo .env nesta mesma pasta para nele armazenar login e senha.
                Obs.: Criei um arquivo .gitignore nesta pasta para quer o Git ignore o arquivo .env.
                Obs.: Criei um arquivo .requirementes.txt nesta mesma pasta para ter uma mapa de instalações.
'''

import os # O "os" faz com que o código interaja com Sistema Operacional.

from dotenv import load_dotenv # O "dotenv" carrega os dados do arquivo .env e o "os.environ" os lê.
from instagrapi import Client # O "Client" é a classe da biblioteca que permite logar e postar.

print("Início da automação!") # Prints para registrar a etapa em que o programa está pelo terminal.

print("Primeira etapa: Carregando login e senha do Instagram...") # Lembre-se, puxa do .env!
load_dotenv() # O "load_dotenv" carrega os dados do arquivo .env para o código.

user = os.environ.get("instaUser") # A variável user vai receber o login contido no arquivo .env
password = os.environ.get("instaPassword") # A variável password receberá a senha contida no .env.

# Estrutura de condição para avisar se login e senha estão disponíveis no .env para serem importados ao código.
if not user or not password: 
    print("Login e senha não encontrados!")
    print("A automação falhou.")
else:
    print("Segunda etapa: Login e senha do instagram importados para o código!") # Significa que puxou do .env!

    try: # Executa tudo que está abaixo. Se der erro, pula para o final(except) e não trava o código.
        cl = Client() # Cria um objeto pertencente à classe Client que comunicará com o Instagram.
        print("Terceira etapa: Objeto/Robô criado com sucesso!")

        cl.login(user, password) # O "cl.login" envia usuário ao Instagram.
        print(f"Quarta etapa: Login de '{user}' realizado com sucesso!")

        post = ".jpg/Câmeras.jpg" # Caminho da imagem JPG - precisa ser JPG.
        text = "🔐 Sua segurança não pode esperar! #CâmerasDeSegurança #RedeWiFi #SãoPaulo" # Legenda do post.

        media = cl.photo_upload(post, text) # Postando JPG e legenda no Instagram, isto é, fazendo upload.
        print("Quinta etapa: Imagem postada com sucesso!")
    
    except Exception as e:
        print(f"Erro durante o processo de automação: {e}")

print("Automação concluída!")