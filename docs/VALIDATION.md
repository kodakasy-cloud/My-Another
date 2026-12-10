# Gates de validação — nenhum teste funcional autorizado
| Gate futuro | Evidência que será exigida | Dono |
|---|---|---|
| Contratos | matriz comandos/estados/cancelamento/epoch/IDs/erros/resultado incerto | 01 + 02 + 03 |
| Cripto | vetores conhecidos, P/R inválidos, adulteração, KDF limites, zeroização e codec release | 02 |
| Disco | crash em cada fronteira, flush/lease/alias/reparse, corrupção, sem arquivos sensíveis em claro | 02 + 01 |
| Recuperação | backup verificado, retenção/energia/mídia, restore histórico em destino novo, preservação bytes origem | 02 |
| GUI | R e senha sem cópia evitável, stale response, lock Windows/suspensão, DPI, teclado/UIA/Narrator, contraste | 03 + 01/02 |
| Plataforma | conta padrão Windows 11 x64 MSVC, ZIP limpo sem Rust/Cargo/rede, dependências e licenças | todos |
| Integração | fmt/check/clippy/test/build release locked/offline, hashes, logs sanitizados e fixture sintética | 01 |
Comandos futuros e evidência de ambiente deverão constar em relatório específico. Nenhum cargo check/test/build nesta consolidação; nenhum teste de segurança, GUI ou Windows. Verificação atual exclusivamente documental e de igualdade dos arquivos do esqueleto. Aprovação de Koda é necessária antes de avanço para tarefas de implementação. 
