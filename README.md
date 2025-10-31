# AUTOMAÇÃO BÁSICA DE POSTAGENS PARA INSTAGRAM: 

Este projeto nada mais é do que um código em Python que automatiza o processo de login e o upload de uma imagem, com legenda, para o feed do Instagram. 
Este projeto foi desenvolvido como um estudo prático de automação utilizando Python.

# TECNOLOGIAS UTILIZADAS:

  Python
    instagrapi: Biblioteca principal para a comunicação com a API interna do Instagram.
    python-dotenv: Biblioteca utilizada para carregar credenciais - isto é, usuário e senha - de forma segura ao código a partir de um arquivo ".env".

# CONFIGURAÇÃO E EXECUÇÃO DO PROJETO: 
Para executar este código em sua máquina, siga os seguintes passos:
1.  Baixe este clone("cópia do código") via terminal:
      ```
        COPIE E COLE NO TERMINAL:  git clone https://github.com/samuelfonsecas/python-automacao.git
        COPIE E COLE NO TERMINAL:  cd python-automacao
      ```

2.  Crie e ative um ambiente virtual:
      ```
        Criando Ambiente Virtual no Windows:
          COPIE E COLE NO TERMINAL:  python -m venv .venv
    
        Ativando Ambiente Virtual no Windows:
          COPIE E COLE NO TERMINAL:  .\.venv\Scripts\activate
      ```

3.  Instale os requisitos necessários:
      ```
          COPIE E COLE NO TERMINAL:  pip install -r requirements.txt
      ```

4.  Crie um arquivo `.env` para armazenar seu login e senha:
          Crie um arquivo chamado `.env` na raiz do projeto, isto é, na mesma pasta do arquivo `main.py`.
          Dentro dele, adicione seu login e senha do Instagram de modo fidedigno.
    
      Exemplo:
      ```
        instaUser = SEU_LOGIN_DO_INSTAGRAM
        instaPassword = SUA_SENHA_DO_INSTAGRAM
      ```

5.    Prepare uma imagem:
         No projeto existe uma pasta chamada `.jpg` com uma imagem de exemplo (`Câmeras.jpg`).
         Caso queira usar outra imagem, coloque-a na pasta `.jpg` e ajuste o nome do arquivo na linha 48 do `main.py`.

6.    Execute a automação:
      ```
        COPIE E COLE NO TERMINAL:  python main.py
      ```

# ATENÇÃO! ⚠️
  -  O uso de códigos de automação pode(!) violar os Termos de Serviço do Instagram. 
  -  Esta biblioteca simula o aplicativo móvel para reduzir as chances de violação, mas o uso é por sua conta e risco. 
  -  Este projeto foi criado apenas para fins educacionais.



# AUTOR:
Desenvolvido por **Samuel Fonseca**. 
Entre em contato para networking, dúvidas ou sugestões:

LinkedIn: www.linkedin.com/in/semuel
Instagram: @samuelfonseco | @tecnogo.br


