# Skills Market — laboratório técnico (PRE-40)

Este diretório contém **código-fonte de referência**, não uma skill instalável. Ele foi recuperado do pacote local `SKILLS_MARKET_PRE40_BASE_REAL_HARDENED_V3.zip` e filtrado para preservar apenas arquivos de texto, módulos, testes e documentação relevantes. O pacote original do estágio 33 está arquivado no Google Drive, não duplicado aqui como binário.

## Estado

- Base original da etapa 33: recuperada, usada na regressão de referência; 91 arquivos originais preservados conforme relatório prévio.
- Etapas 34–39: implementações integradas e testes locais descritos nos relatórios fornecidos, **sem homologação em produção**.
- Etapa 40/40: **não iniciada**.
- Anotações de testes locais: 271/271 no pacote integrado, 213/213 nas referências 34–39. Os resultados são histórico de execução local, não um novo CI deste repositório.
- Os scripts nesta árvore **NÃO** são instalados pela ferramenta `olyskill` e **NÃO** devem ser executados por padrão.

## Pendências para aplicação operacional

Autenticação e isolamento reais, receptor HTTPS externo, backend compartilhado multihost, CI do host real, backup e rollback em staging, auditoria independente e autorização antes de ativar.

## Proveniência

Pacote de trabalho original: `SKILLS_MARKET_PRE40_BASE_REAL_HARDENED_V3.zip`, SHA-256 `556d04687198f5a32a6d8c2fb6610a4819714e917d4e612d24c465c7f6f8b023` (valor registrado no trabalho anterior). Documentação e código podem conter trechos específicos da arquitetura privada, por isso o repositório deve permanecer privado.
