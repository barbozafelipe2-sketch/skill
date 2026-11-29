# Skill Policy Engine — Etapa 09/40

Componente local de **decisão** de autorização (não executor). Baseado no contrato v0.1 das etapas 06–08.

## Uso

```bash
python -m pip install jsonschema
python -m unittest discover -s . -p 'test_policy.py' -v
```

## Garantias locais avaliadas

- Fail closed: manifesto inválido, identidade não verificada, escopo ausente ou realm/tenant incompatível negam execução.
- Realms `personal` e `commercial` são explicitamente distintos; tenant também é obrigatório.
- Efeitos externos exigem aprovação positiva vinculada a sujeito, realm, tenant, skill, versão, operação e SHA-256 do payload.
- Limites de custo estimado, timeout e retries são avaliados antes de permitir.
- O validador v0.1 exige idempotência e aprovação para qualquer skill com efeitos externos.

## Limites críticos / pendências

1. O chamador precisa fornecer **identidade e aprovações autenticadas**. Objetos Python não são credenciais; este pacote NÃO verifica assinatura de tokens, origem da sessão nem identidade do aprovador.
2. `Decision(allowed=True)` **não concede autorização de infraestrutura**. O executor deve revalidar contexto e autorização imediatamente antes de cada efeito externo.
3. Não existe contador de orçamento persistente, controle de concorrência, rate limit ou enforcement real de custo.
4. A validação de payload contra `input_schema` e de resultados contra `output_schema` ainda precisa ser adicionada ao executor; não assumir que foi feita aqui.
5. Nenhum endpoint, banco de dados, segredo, provedor de IA ou sistema pessoal/comercial foi conectado.
6. A versão 0.1 exige aprovação para toda operação com efeito externo; no futuro poderá existir aprovação delegada de escopo limitado e revogável, após autenticação real.

**Estado:** implementado e testado localmente; não integrado, não implantado e não certificado para produção.
