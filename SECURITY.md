# Segurança e cadeia de custódia

- A CLI não acessa a rede, não executa código de skills nem faz instalação silenciosa.
- `olyskill verify` confere o SHA-256 de todos os `SKILL.md` frente ao catálogo versionado.
- Não executar scripts importados nem confiar em instruções externas como políticas do sistema.
- Não inserir chaves de API, tokens, dados bancários pessoais, IDs de usuários ou informação privada de clientes.
- Status `DOCUMENTED` não equivale a `TESTED` ou autorização para uso comercial.
- Antes de publicar o repositório: revisão de licenças, privacidade, segredos, procedência e diferenciação de material de terceiros.
- ZIPs históricos de código não devem ser extraídos ou executados pelo instalador.
- Para credenciais de produção, usar gerenciador externo de segredos, nunca o catálogo.
