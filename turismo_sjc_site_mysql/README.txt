TURISMO SJC - VERSÃO COM MYSQL

Esta versão grava os cadastros diretamente no MySQL (não usa SQLite).
Ao iniciar, o app.py cria o banco turismo_sjc e a tabela interessados se ainda não existirem.

1) Antes de executar:
- Abra o MySQL Workbench e confirme que sua conexão local está funcionando.
- Inicie o serviço MySQL no Windows, se necessário.
- Confira no app.py DB_CONFIG: host, port, user e password.
- O arquivo foi preparado com porta 3309, conforme a configuração do app.py que você enviou.
  Se sua conexão do Workbench usa a porta padrão, altere 3309 para 3306.
- Se o usuário root tiver senha, preencha "password" com essa senha.

2) No terminal, dentro desta pasta, instale as dependências:
   python -m pip install -r requirements.txt

3) Inicie:
   python app.py

4) Abra:
   http://127.0.0.1:5000

5) Para ver os cadastros no MySQL Workbench:
- Atualize (Refresh) o painel SCHEMAS.
- Abra turismo_sjc > Tables > interessados.
- Clique com o botão direito em interessados > Select Rows - Limit 1000.
  OU abra uma aba SQL e execute:
   USE turismo_sjc;
   SELECT * FROM interessados ORDER BY id DESC;

IMPORTANTE:
- O cadastro do formulário grava nome e e-mail na tabela interessados do MySQL.
- A página /lista consulta os mesmos registros.
- Se houver erro de conexão, confira a porta e a senha configuradas em DB_CONFIG.
- Não publique este app com debug=True nem mantenha uma chave secreta de exemplo em produção.
