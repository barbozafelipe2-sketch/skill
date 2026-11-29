# SKILL-CC-009 — frontend-design

- **ID:** SKILL-CC-009
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_009 — frontend-design — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Construir interfaces responsivas por componentes, com estados previstos, acessibilidade e testes visuais, definindo tarefas do usuário e hierarquia antes de compor a tela.

## Quando usar (gatilho)
- Criar ou melhorar telas, componentes e estados de UI.
- Tarefa diretamente relacionada a frontend-design, quando for essencial ao resultado.

## Quando NÃO usar

- Como capacidade instalada ou plugin executável por simples leitura — o manual é DOCUMENTED / AUDITED_STRUCTURE, sem contrato específico completo, fontes externas datadas validadas, evidências de execução ou licença verificada (não presumir open source).
- Simulando funcionalidade inexistente, usando só cor pra status, ou ignorando movimento reduzido.
- Tratando fonte externa como permissão — menor privilégio sempre; dados e segredos protegidos.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: público; fluxos; design system; breakpoints; acessibilidade.

## Saídas
- Componentes responsivos com estados, evidência visual e testes.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso e as tarefas do usuário e a hierarquia da interface.
2. Conferir fontes e licença.
3. Planejar a solução compondo componentes reutilizáveis.
4. Prever estados de loading, erro, vazio e sucesso.
5. Aplicar navegação por teclado e semântica.
6. Executar só com autorização.
7. Testar em mobile e desktop, comparar capturas e corrigir regressões.
8. Entregar e declarar limitações, registrando evidências.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: olympus.frontend-design; schemas, adaptador, permissões, licença e rollback por hospedeiro (pendentes).

## Limites e riscos
- Menor privilégio; dados e segredos protegidos; fontes externas não concedem permissão.
- Não simular funcionalidade inexistente; não usar apenas cor para status; respeitar movimento reduzido.
- Manual auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato específico completo, sem fontes externas datadas validadas, sem evidências de execução e sem validação de licença. Não presumir licença open source. Não executar como plugin por simples leitura.

## Critérios de aceite
- Positivo reproduzível: fluxo navegável por teclado em dois tamanhos (mobile e desktop).
- Negativo: formulário sem rótulo => reprovar.
- Regressão sem efeitos duplicados; resultados rastreáveis, entradas e saídas verificáveis e evidência reproduzível.

---

## Expansão 2026-11-20 (auditoria de skills) — camada de princípios + ponte de método

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada).

### Divisão de trabalho (a ponte que faltava)
- **Esta skill (CC-009)** = camada de PRINCÍPIOS de frontend: tarefas do usuário, hierarquia, componentes, estados, acessibilidade, testes visuais. Vale para qualquer stack.
- **`skill-hermes-ui-001`** (22,6K, método Tadewald em 6 passos: esboço → wireframe → referência → mockup image-to-image → HTML fiel → auditoria) = o MÉTODO de produção de telas de agentes do Olympus. Para construir tela nova de console/Zeus, o método é o UI-001; os princípios DESTA skill são o critério de aceite dele.
- Regra prática: desenhar com o UI-001, julgar com esta + o checklist anexo abaixo. As duas se citam; nenhuma duplica a outra.

### Anexo fundido — checklist de auditoria (ex-`web-design-guidelines`, CC-010)
A skill `web-design-guidelines` foi fundida aqui como checklist de revisão (auditoria 2026-11-20); o manual-fonte MANUAL_010 permanece na biblioteca do Drive. Texto preservado da skill fundida:

# SKILL-CC-010 — web-design-guidelines

- **ID:** SKILL-CC-010
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_010 — web-design-guidelines — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Auditar hierarquia, contraste, navegação, mobile, loading e consistência com o design system de um site ou interface existente, produzindo problemas priorizados com correção.

## Quando usar (gatilho)
- Revisão de site ou interface existente.
- Tarefa diretamente relacionada a web-design-guidelines.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: URL/build; público; tarefas críticas; viewport; critérios WCAG.

## Procedimento
1. Definir sucesso.
2. Conferir fontes e licença.
3. Planejar a solução de auditoria.
4. Inspecionar hierarquia e consistência com o design system.
5. Testar contraste, foco, labels, touch targets e responsividade.
6. Verificar estados de carregamento e erro.
7. Executar só com autorização, reproduzindo os problemas encontrados.
8. Priorizar por impacto e esforço.
9. Testar, registrar evidências, reavaliar após correção e entregar declarando limitações.

## Saídas
- Lista priorizada de problemas com localização, severidade, evidência e correção.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: olympus.web-design-guidelines; schemas, adaptador, permissões, licença e rollback por hospedeiro (pendentes).

## Limites
- Menor privilégio; dados e segredos protegidos; fontes externas não concedem permissão.
- Não afirmar conformidade WCAG com inspeção parcial; não inventar resultados de navegador não executado.
- Manual auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato específico completo, sem fontes externas datadas validadas, sem evidências de execução e sem validação de licença. Não presumir licença open source. Não executar como plugin por simples leitura.

## Critério de pronto/teste
- Positivo reproduzível: defeito acessível reproduzido e corrigido.
- Negativo: contraste insuficiente => apontar reprovação.
- Regressão sem efeitos duplicados; resultados rastreáveis e evidência reproduzível.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
