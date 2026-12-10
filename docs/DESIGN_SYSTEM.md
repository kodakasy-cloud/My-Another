# Design System Adaptive
Decisões 007, 023. Centralizar tokens semânticos (fundo/superfície/texto/destaque/foco/feedback), componentes, espaçamentos, tipografia e estados; não duplicar temas em telas ou usar cor como único sinal.
| Token candidato | Midnight | Daylight |
|---|---|---|
| Fundo | #10141C | #F8FAFC |
| Painel | #171D28 | #EEF1F5 |
| Superfície | #1D2635 | #FFFFFF |
| Destaque | #79A8ED | #475569 |
| Texto | #E2E8F0 | #1E293B |
Auto conforme Windows (padrão candidato), claro/escuro manual e cor de destaque configurável com validação de contraste; fonte do sistema, idioma pt-BR candidato, ícones/ativos locais licenciados. Adaptar DPI 100/125/150/200%, redimensionamento, alto contraste, teclado, foco visível, leitor Narrator/UIA e redução de movimento. Metas candidatas: contraste 4,5:1 texto normal, 3:1 componentes/foco; resposta visual p95 ≤ 100ms, sem prometer até aferição.
## Telas Foundation
Biblioteca sem dados privados por padrão; criar (preparo/cerimônia R/confirmação/commit); abrir; desbloquear; ambiente protegido/workspace; configs globais/protegidas; backup/histórico/verificação; restore em outro destino com credencial histórica; recuperar acesso; trocar senha/regenerar R; bloqueio/erro/resultado incerto. Sem botões produtivos simulando funções existentes. 
## Privacidade
Histórico global opt-in; aliases neutros escolhidos explicitamente, caminhos/datas públicos somente consentidos e necessários. Nome interno nunca aparece automaticamente fora da sessão; remover referência não exclui arquivos. Preferências globais tema/janela/idioma; configurações de cofre e backup protegidas. O OS pode expor metadados observáveis. Ao lock, retirar conteúdo imediatamente, invalidar respostas antigas, limpar segredo e indicar Locking sem falso Locked. 
03 deve entregar wireframes, estados, copy e critérios de aceite; avaliar segredos em Iced (Clone/Debug/IME/UIA, visibilidade e descarte), não alterar código.
