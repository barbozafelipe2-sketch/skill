# Etapa 07/40 — validador do contrato v0.1

Valida manifestos com o **JSON Schema original da etapa 06** e políticas conservadoras adicionais. Não instala nem executa skills.

```bash
python -m pip install 'jsonschema>=4.18,<5'
python validate_manifest.py skill_contract_v01/manifest.example.json
python -m unittest discover -v -p 'test_validator.py'
```

Para conferir dependências, use `--registry-dir pasta_com_manifestos_json`. O registry deve ser confiável, pois é a fonte de dependências; o validador rejeita IDs ausentes e ciclos alcançáveis pelo manifesto de entrada.

Políticas extras: efeitos externos exigem aprovação, escopo não vazio, idempotência obrigatória e execução não-reasoning; conhecimento puro não pode executar efeitos; rejeita autodependência. **Limitações:** não valida permissões em runtime, compatibilidade semântica de versões, assinaturas de fornecedores, licenças, nem custos reais. O schema v0.1 aceita strings de dependências sem intervalos de versão; verificação de versões é trabalho posterior.
