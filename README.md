prova 2 dev web

1 os validadores funcionam em nivel de aplicacao, sem alterar as colunas no banco, e funcionam no admin porque la se usa o model como referencia

2 o csrf_token evita formularios forjados, sem ele nao ha protecao

3 ProjetoDeleteView so exclui com post no form de confirmacao pra evitar exclusoes nao intencionais, apenas com o usuario acessando pk/excluir (get), exclusoes acidentais seriam muito comuns e, alem disso, POST conta com protecoes extras como csrf_token

4 o frontend pode ser burlado, entao é melhor usar regras no back
