# Registro e respostas aos defeitos

> **Estado em 2026-11-16:** ativo para testes automatizados, bancada `MOCKED`, CT19 e CT20. O cenario ficticio pode revelar defeitos tecnicos reais, que devem ser corrigidos e retestados normalmente.

## Situacao atual

A execucao automatizada mais recente terminou com **55 testes aprovados**. A jornada local CT19 foi aprovada com ressalvas e abriu tres defeitos de produto: um medio e dois baixos. O smoke CT20 foi aprovado sem novo defeito de publicacao.

## Registro

| ID | Origem/caso | Versao | Defeito observado | Severidade | Decisao | Correcao/commit | Reteste |
|---|---|---|---|---|---|---|---|
| AUTO-01 | Suite automatizada - 55 testes | `0fd8c67` | Nenhuma divergencia automatizada observada | - | Aprovado | Nao aplicavel | `55 passed in 54.50s` |
| CT20-01 | CT20 externo | `0fd8c67` | Nenhum defeito no smoke nao destrutivo de frontend, SPA, API, health, CORS, login e leitura da fila | - | Aprovado | Nao aplicavel | Oito verificacoes externas aprovadas |
| E2E-01 | CT19 | `3e2e853` | Duracao `SYSTEM` de 0,1 minuto entra na base e pode contaminar a estimativa F1 | Media | Acatado para triagem do backend | Corrigido: `finish_service` (`backend/app/api/router.py`) so grava amostra `SYSTEM` quando a duracao real atinge `MIN_PLAUSIBLE_SERVICE_MINUTES` (padrao 1 min); PR #24, mergeado na `main` | Regressao automatizada adicionada (`test_f1_finish_with_implausible_duration_does_not_add_sample`, 56 testes aprovados); reteste manual do CT19 ainda pendente |
| E2E-02 | CT19 | `3e2e853` | Caso concluido apresenta mensagem incorreta e mantem acoes de aviso | Baixa | Acatado para triagem do frontend | Corrigido na raiz (backend): `_calculate_return_decision` colapsava "nao esta mais aguardando" (`not_waiting`) em `mode=NO_ESTIMATE`; agora usa `mode=NOT_WAITING`. Frontend (`Detalhe.tsx`) mostra mensagem de caso encerrado e esconde "Avaliar e avisar"/"Registrar deslocamento" para esse modo; PR #25, mergeado na `main` | Regressao automatizada adicionada (`test_completed_entry_has_no_return_decision_or_notice_actions`, 57 testes aprovados); `npm run build`/`npm run lint` sem erro; reteste manual do CT19 ainda pendente |
| E2E-03 | CT19 | `3e2e853` | Proximo paciente recebe faixa de estimativa 0-0, prejudicando o indicador `inside_range` | Baixa | Acatado, resolvido por regra declarada (nao por correcao de codigo) | Sem mudanca de calculo: criar um piso artificial sem dado real sobre o intervalo de chamada repetiria o problema do C1 (estimativa nao calibrada). Limitacao documentada em `backend/docs/F1_IMPLEMENTACAO.md`, secao "Limitacao conhecida: faixa 0-0 com fila vazia (E2E-03)" | Nao aplicavel (nenhum comportamento mudou); calibracao real desse intervalo fica como trabalho futuro condicionado a dado de campo |

Quando um defeito for encontrado, acrescentar uma nova linha com ID sequencial, sem apagar o historico das execucoes aprovadas.

## Evidencia obrigatoria

Cada defeito deve registrar:

- origem: teste automatizado, BCxx, CT19 ou CT20;
- branch, commit, ambiente e perfil utilizado;
- pre-condicao e dados `MOCKED` usados;
- passos para reproduzir;
- resultado esperado e resultado obtido;
- captura ou log sem senha, JWT ou token completo;
- severidade e responsavel pela decisao;
- commit da correcao e resultado do reteste.

## Decisoes de triagem

- **Acatado:** comportamento viola requisito ou contrato; corrigir e executar regressao.
- **Contestado:** comportamento esta correto; citar requisito, ADR, teste ou evidencia tecnica.
- **Fora do escopo:** citar a declaracao de escopo sem esconder falha de feature obrigatoria.
- **Incidente de ambiente:** falha de dependencia, permissao ou infraestrutura que nao reproduz defeito do produto; registrar separadamente no resultado da execucao.

Defeito critico bloqueia liberacao. Defeito alto bloqueia a feature. Defeito medio exige correcao ou contorno aprovado. Defeito baixo pode seguir com justificativa e rastreabilidade.

## Fluxo

1. executar o caso;
2. registrar evidencia;
3. classificar e decidir;
4. corrigir em branch propria quando acatado;
5. reexecutar o caso e a regressao afetada;
6. atualizar esta tabela com commit e resultado.

O uso de Empresa 02 `MOCKED` deve permanecer explicito na origem. Um eventual teste externo futuro recebe nova identificacao, data e participantes reais.
