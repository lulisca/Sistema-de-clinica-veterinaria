# Relatório de bancada cruzada — bugs do sistema da outra empresa

> **Este relatório trata dos bugs do sistema da outra empresa (Fila Virtual avaliado), e não do nosso.**
> **Entregue à segunda equipe na sexta-feira, 27/11/2026**, conforme o professor pediu que ficasse registrado. O registro no repositório é de 29/11/2026.

**Bateria de testes — Fila Virtual (27/11/2026)**

- **App:** fila-virtual-lemon.vercel.app
- **API:** fila-virtual-api-hfio.onrender.com
- **Navegador:** Chrome desktop
- **Abas testadas:** Fila (recepção), Veterinário, Cadastro (Tutor, Animal, Peso, Termo, Agenda), Histórico, Painel TV, tela do Tutor (link/QR) e Meu animal.
- **Dados de teste criados:** tutores "TESTE …", animal "TESTE Rex", agendamentos de teste e ingressos A006 e A007. Durante os testes também foram encerrados A005 e A003, chamados A001 e A004, e A006 foi marcado como emergência.

**Total: 41 bugs/problemas (9 altos, 21 médios, 11 baixos).**

## Severidade alta

- **B01 [Geral / Painel TV]** Tempo real não funciona: o `/fila/stream` (SSE) é bloqueado por CORS (falta o header `Access-Control-Allow-Origin`). O app cai no polling e tenta reabrir o stream a cada 5 s, gerando 2 chamadas de `/fila/estado` a cada 5 s e o aviso "Atualizando…" piscando sem parar.
- **B02 [API / Segurança]** A "autenticação" é só o header `x-perfil`. Qualquer pessoa que mande `x-perfil: recepcao` ou `veterinario` consegue listar tutores com telefone, cadastrar, chamar, encerrar e tirar animais da fila. `/historico` e `/fila/estado` não pedem nada.
- **B03 [Fila]** "Ingresso sem cadastro" aceita porte Grande: um cão Grande foi registrado e entrou na fila (A006). Isso contradiz a regra "Grandes só entram por check-in de agenda". O select não deveria oferecer Grande e a API deveria barrar.
- **B04 [Fila]** Botão "+" do Isolamento, modo "Sem cadastro": não tem campo de espécie e sempre registra como Cão (gerou A007 "Cão / Isolamento"). Um gato ou silvestre isolado entra na fila de cães.
- **B05 [Fila / Painel TV / Tutor]** Estimativa de espera errada: todos mostram "Entre 45 e 70 min", seja 1º, 2º ou 3º. Depois de encerrar um atendimento longo, passou a mostrar "Entre 4755 e 7131 min" (A006, 1º da fila e emergência), "Entre 1 e 2377 min" (A002) e "Entre 0 e 0 min" (A007). Valores fora da curva no histórico não são tratados.
- **B06 [Fila / Painel TV]** Animal de isolamento aparece duplicado: A004 (gato isolamento) aparece em Gatos e em Isolamento; A007 em Cães e em Isolamento. O contador da coluna conta duas vezes. Causa provável: filtro `startsWith('gato:')` também pega `gato:isolamento`.
- **B07 [Fila / Painel TV]** Posição repetida na mesma coluna: a coluna junta várias subfilas (comum, isolamento) e cada uma começa em 1. Ex.: Cães mostrou "1 A006, 2 A002, 1 A007" e Isolamento "1 A004, 1 A007". Não dá para saber quem é o próximo.
- **B08 [Veterinário]** "Encerrar" envia `horario_fim = agora + 1 minuto` (`Date.now() + 60000`). O fim fica no futuro e a duração fica maior: A003 foi encerrado na hora e o Histórico mostrou duração de 1 min.
- **B09 [Fila]** Emergência pelo diálogo "+" faz 2 chamadas (criar ingresso e depois marcar emergência). Se a 2ª falhar, o animal já entrou na fila, mas aparece "Falha ao colocar na fila". A recepção tenta de novo e duplica o animal.

## Severidade média

- **B10 [Veterinário / Fila]** Mensagens de erro mostram só "HTTP 409" (ex.: "Chamar cães" com a vaga cheia) e ignoram a mensagem da API ("nenhum caso elegivel"). No Veterinário o erro aparece com o estilo verde de sucesso.
- **B11 [Veterinário]** Os botões "Chamar próximo", "Chamar cães" e "Chamar outros" ficam habilitados mesmo com as vagas cheias (na aba Fila eles ficam desabilitados). Clicar só gera erro 409.
- **B12 [Fila]** Ajuste de vagas (engrenagem): cada tecla dispara um PATCH, sem debounce. Apagar o campo volta na hora para 1 e as respostas chegam fora de ordem: apagou, digitou 2 e ficou 1. Também não há limite máximo (a API aceitou 31 vagas).
- **B13 [Fila]** Erros de validação do diálogo "+" e do "Ingresso sem cadastro" não aparecem para o usuário: só o erro de porte é exibido, e apenas embaixo do formulário "Colocar animal na fila". Com o diálogo aberto (modal), a mensagem fica escondida atrás dele.
- **B14 [Fila]** A confirmação do ingresso aparece só no topo da página. Quem registra pelo formulário do rodapé não vê nada sem rolar a tela.
- **B15 [Cadastro]** Depois de cadastrar um tutor, o aviso do PIN fica fixo e esconde as mensagens de sucesso das outras abas (cadastrou um animal e "Animal cadastrado" não apareceu).
- **B16 [Cadastro / Animal]** A aba Animal seleciona o primeiro tutor da lista, não o tutor que acabou de ser cadastrado. Risco de ligar o animal ao tutor errado.
- **B17 [Cadastro / Termo]** "Animal (opcional)": escolher "—" volta sozinho para o primeiro animal, então é impossível registrar termo sem animal. A lista também não filtra pelos animais do tutor escolhido (o padrão veio tutor "TESTE Fone Letras" + animal da "TESTE Maria") e a API aceita esse termo cruzado.
- **B18 [Cadastro / Tutor]** Nome só com espaços mostra "Falha ao cadastrar tutor (telefone obrigatório)". A mensagem está errada: o problema é o nome.
- **B19 [Cadastro / Tutor]** Telefone aceita letras ("abcdefgh"), aceita o mesmo telefone em dois tutores e não tem limite de tamanho. Um nome com 5000 caracteres quebrou o layout (rolagem horizontal na página).
- **B20 [Meu animal]** O login só funciona com o telefone igual ao cadastrado: "(11) 98765-4321" falha e "11987654321" funciona. Falta normalizar o telefone.
- **B21 [Cadastro / Peso]** Peso só aceita número inteiro (o campo usa `step=1` e a API exige int). Não dá para registrar 4,5 kg nem filhotes com menos de 1 kg. Sem limite máximo (a API aceitou 99999 kg).
- **B22 [Cadastro / Animal]** Aceita data de nascimento no futuro (2030). "Sexo" é texto livre (aceitou "xyz") e não é limpo depois de salvar.
- **B23 [Cadastro / Agenda]** Aceita agendamento no passado (2020), duração de 100000 min e dois agendamentos no mesmo horário para o mesmo animal. O agendamento de 2020 continua aparecendo em "Check-in de agenda".
- **B24 [Tutor]** Se o tutor clica em "Recusar" localização, o app nunca pede permissão de notificação, mas a tela continua dizendo "Você será avisado com 20 minutos de antecedência". Também não há como mudar de ideia depois.
- **B25 [Tutor]** A notificação "Hora de voltar à clínica" é disparada de novo a cada atualização (15 s) enquanto o tutor não confirma. Resultado: notificações repetidas.
- **B26 [Tutor]** Erros em "Permitir localização", "Recusar" e "Estou a caminho" não são tratados: o tutor não recebe nenhuma mensagem se falhar.
- **B27 [Rotas]** A URL `#/tutor/` (sem token) mostra uma página totalmente em branco.
- **B28 [Histórico]** O dia padrão usa `toISOString` (UTC): depois das 21h (horário de Brasília) o filtro abre no dia seguinte. A API aceita dia inválido (2026-13-45) com status 200, e dia vazio retorna tudo.
- **B29 [Fila / Painel TV]** "Entrou 23:13" e "começou 23:13" mostram só a hora, sem a data. O A005 estava em atendimento havia uns 40 h (desde 25/11) e parecia ser de hoje.
- **B30 [Fila / Painel TV]** O card "Em atendimento" mostra estimativa de espera ("Entre 45 e 70 min") para um animal que já está sendo atendido.

## Severidade baixa / visual / privacidade

- **B31 [Painel TV]** Quando não há ninguém em atendimento, "Nenhum atendimento em curso" aparece com fonte gigante, maior que o próprio código do animal.
- **B32 [Painel TV]** O conteúdo fica maior que a tela e aparece barra de rolagem. Numa TV sem ninguém mexendo, o final da fila fica escondido. Falta ajustar à tela ou rolar sozinho.
- **B33 [Painel TV / Privacidade]** O painel da sala de espera mostra "animal · tutor" (nome do tutor) em público. Vale avaliar pela LGPD.
- **B34 [Fila / Privacidade]** O QR code é gerado por api.qrserver.com: o link do tutor, com o token, é enviado para um serviço externo.
- **B35 [Meu animal / Segurança]** `/tutor/acesso` não limita tentativas (15 PINs errados seguidos, todos 401, sem bloqueio). O campo PIN é `type=text` (aparece na tela).
- **B36 [Fila / Veterinário]** "Tirar da fila" e "Encerrar" não pedem confirmação. Também não existe opção para remover a emergência depois de marcada.
- **B37 [Fila]** O aviso "Atualizando…" aparece e some no cabeçalho, empurrando o layout.
- **B38 [Tutor]** O título "Sua vez na fila" aparece mesmo quando o animal é o 3º. Deveria ser algo como "Sua posição na fila".
- **B39 [Veterinário]** Tempo de atendimento inconsistente: mostra "· 0 min" para quem foi chamado nessa aba e "desde 14:51" depois de recarregar a página.
- **B40 [Fila]** Nos diálogos de Gatos e Silvestres, "Colocar na fila" fica desabilitado sem explicação quando não há animal cadastrado daquela espécie.
- **B41 [Histórico]** Valores grandes sem formatação (ex.: "1188.5 min", com ponto e sem converter para horas).
