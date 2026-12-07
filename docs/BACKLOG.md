# Backlog do Pede Pizza (antigo Pizzalia; atualizado em 02/12/2026)

Sistema publicado: https://pizzalia.lovable.app (pacote `index-DsyCNTrG`, main `6439085` do `vagnermartins2026/pizzalia`, publicado pelo dono no Lovable em 06/12).
Retomada da próxima sessão: `docs/PASSAGEM_DE_SESSAO.md`.
Site de vendas (prévia): https://pizzalia.pages.dev (já com o nome Pede Pizza; código no ramo `claude/sweet-faraday-9fvbeh`, pasta `site/`). Banco: Supabase `tsidqofldtkkgexbmtor` (grátis).

## ✅ Feito e verificado
| # | Entrega | Prova |
|---|---|---|
| 1 | PRD, plano de negócio, preços e nome Pizzalia | docs/PRD.md, docs/PLANO-DE-NEGOCIO.md |
| 2 | Pizzaria fictícia Forno da Vila (geradores com gabarito) | demo/ (gabaritos conferidos) |
| 3 | Remix da MayFlower + migração TanStack adaptada | PR #1 (3.101 testes de tela, 963 de banco) |
| 4 | Banco novo: 187 migrations aplicadas e anotadas | ensaio desfeito + aplicação; 85 tabelas com RLS |
| 5 | 18 funções do servidor publicadas e testadas | chamadas sem login: recusam corretamente |
| 6 | Correção: a tela travava depois do login (ponte TanStack) | PR #2; teste 30 → 1 navegação; conferido no ar |
| 7 | Marca Pizzalia: nome, logo da fatia, cor vermelha, tela de entrar | PR #3 e #6 |
| 8 | Correção: cópia semanal do backup por e-mail nunca saía | PR #4; também era erro na MayFlower (confirmado lá) |
| 9 | Cardápio de pizza (M02): banco, tela, testes | PR #5; 15 sabotagens no banco e 4 na tela pegas |
| 10 | Loja demo completa: vendas, clientes, estoque, caixa, financeiro, compras, clube, metas, cupons, despesas fixas, cardápio | prova local + login real em cada tela |
| 11 | Planos Essencial/Profissional/Premium (desligados até o lançamento) | banco |
| 12 | Login de teste (Dono) e login do dono (administrador da demo) | login conferido |
| 13 | Backup diário funcionando (cópia no Supabase) | backup disparado: sucesso |
| 14 | Sistema publicado e conferido no ar | login + 7 telas sem erro |
| 15 | Regra de ouro: 7 avisos à MayFlower (2 erros reais confirmados e corrigidos lá: backup por e-mail e página pública travada) | mensagens às sessões |
| 16 | M03 · Pedido pelo link publicado (/pedir/forno-da-vila-demo): preço recalculado no servidor, sem duplicar | PR #7; pedido de teste R$ 75,90 |
| 17 | Correção: página pública travava em "Carregando" (1ª resposta do login limpava o cache) | PR #8; conferido no ar |
| 20 | M04 · Fila de pedidos no ar: tempo real, balcão/telefone, comanda, pedido → venda (pedido nº 2 virou a venda 6143, R$ 79,90, no caixa aberto) | PR #12; rush 30/30 |
| 21 | Pedido completo pela tela do link no celular (R$ 79,90) e planos do fiscal corrigidos | PR #11 |
| 19 | M12 · Nota fiscal NFC-e no ar e desligada (sem a chave do emissor responde "emissor não configurado"); tela Notas fiscais e aba Fiscal | PR #10; 1.032 testes de banco |
| 22 | H · Pix online no link no ar e desligado: sem as chaves do Mercado Pago da loja, o "Pix agora" não aparece e o pedido com Pix é recusado com aviso claro; pedido de teste nº 3 (R$ 67,90) criado, clique duplo sem duplicar, página do pedido no celular sem erro, depois cancelado | PR #13; banco 1060/1060, tela 3247/3247, 30/30 sabotagens; migration 192 aplicada; funções pedido-link (v4) e pedido-link-aviso (v1) |
| 23 | I · Cardápio, pedidos, fila, CRM, fiscal e cobranças do Pix dentro do backup da loja (3.14.0). Corrigido: pizzaria com 1 pedido concluído não conseguia restaurar nenhum backup; evitado: pedido pago por Pix derrubaria a restauração | PR #14; banco 1068/1068, tela 3247/3247, 11/11 sabotagens; migration 193 aplicada; daily-backup v12; backup real da demo com sucesso (20 sabores, 3 pedidos, 522 autorizações) |
| 24 | E · Barra do celular com Início, Pedidos e Cardápio (Vendas e Estoque de reserva) e busca rápida (Ctrl+K) que acha sabores e itens e oferece "Novo pedido (balcão ou telefone)" | PR #15; tela 3254/3254; 7 testes falham no antigo; conferido no código publicado (o login de teste no ar foi barrado pelo controle de permissões da sessão) |
| 25 | J (1ª parte) · Link de pedidos pede o cardápio no primeiro instante: no 4G lento o pedido do cardápio saía aos 5,8 s e agora sai em 1,2–1,5 s; cardápio na tela em 5,0–5,7 s (antes 6,3–7,0 s no mesmo teste) | PR #16; tela 3260/3260; medido no ar, sem erro na página |
| 26 | J2 · Link de pedidos baixa só o que usa: no build, de 61 arquivos/895 kB para 42/481 kB; no ar, 4G lento: cardápio na tela em 3,3–3,9 s (eram 6,3–7,0 s antes do J). Corrigido na conferência cega: navegar do sistema para /pedir sem recarregar derrubaria a tela | PR #17; tela 3268/3268; pedido nº 4 feito pela tela do celular no ar (depois cancelado); tela de entrar sem erro |
| 28 | Nome novo: **Pede Pizza**, slogan "Pediu, pagou, tá no forno" (dono, 01/12/2026), na tela de entrar, título da aba, ícone do celular, página sem conexão e nos textos das funções do servidor (17 republicadas) | PR #19; tela 3262/3262; teste novo falha no antigo (4/4) e passa no novo; no ar: título "Pede Pizza — Gestão para pizzarias" e slogan no pacote |
| 29 | Site de vendas com o nome Pede Pizza, slogan no rodapé, imagem de prévia nova e endereços pedepizzaapp.com.br (site na raiz, sistema em app.); documentos do projeto renomeados | commit `0295673` no ramo do site; teste falha no antigo (4/4) e passa no novo; build 25/25; no ar conferido |
| 30 | Ficha do cliente: "O que sabemos sobre este cliente" (RF-52) e importar clientes por planilha CSV com prévia e relatório (RF-55, até 2.000 linhas) | PR #20; conferência cega Opus sem P0/P1 (P2/P3 corrigidos); motor do CRM com resultado idêntico no banco real (790 clientes, mesma assinatura antes/depois); no ar conferido |
| 31 | M08 · Resumo de hoje no topo do Início: pedidos de hoje (com os do forno) vs. semana passada até a mesma hora, vendas, valor médio, mensagens 7 dias; "O que merece atenção" (VIP sumindo, para chamar, caixas de ontem só para a gestão) | PR #21; conferência cega Opus: 2 P1 e 2 P2 corrigidos com testes; SQL 1077/1077, telas 3289/3289; ensaio no banco real (46 VIP sumindo, 412 para chamar); CRM idêntico; no ar conferido |
| 27 | Regra de ouro ao contrário (achado da MayFlower): registro na Saúde e tratador de falhas já na partida, fora do link de pedidos (numa aba antiga depois de publicar, o registro se perdia) | PR #18; tela 3268/3268; teste falha sem a correção; no ar `mwm8pm9r` (/pedir sem a Saúde, /login com ela, sem erros) |
| 18 | M07 · CRM publicado: 254 clientes para chamar hoje, link de pedidos nas mensagens, 492 autorizações | PR #9; gabarito 466/218 idêntico |
| 32 | M09 · Tela de cozinha (/cozinha): praças Montagem, Forno e Bebidas e outros; etapa e hora de cada passo por item; alerta de atraso (5/12/3 min e o tempo prometido); último item pronto → pedido "Pronto"; módulo 'cozinha' no Profissional e Premium (loja demo ligada); backup 3.15.0 | PR #25 (`6439085`); telas 3318, banco 1103; 22 sabotagens pegas; conferência cega Opus sem P0/P1/P2; migração 20261207010000 aplicada; edges daily-backup v13 e manage-users v15; site no ar conferido |
| 33 | M10 · Entregas e entregadores (/entregas): cadastro de entregadores sem login; despacho dos pedidos prontos agrupados por bairro (com o módulo ativo, a fila só manda para a rua pelo despacho); link público do entregador /entrega/<código> com endereço, valor, pagamento e troco (vence 24 h após a saída; limite só para código inválido + teto por código); "saiu para entrega com <primeiro nome>" no acompanhamento; acerto por entregador e período sem acerto duplo; módulo 'entregas' no Profissional e Premium; backup 3.16.0 sem o código do link | PR #26 (`e577d60`); telas 3337, banco 1119; conferência cega Opus 0 P1, 2 P2 + 7 P3 corrigidos com 16 sabotagens pegas; migração 20261208010000 aplicada (202/202); edges entrega-link v1 e daily-backup v14; planos rodados (4 planos, loja demo); site no ar conferido |
| 34 | M15 · Estoque de insumos, ficha técnica e CMV (/insumos): insumos com mínimo e custo médio ponderado; livro do estoque imutável; ficha técnica (base por tamanho, sabor × tamanho, item, adicional) com custo e margem por sabor; baixa automática na conclusão (meio a meio exato; nunca impede concluir; falha registrada para refazer); perdas, inventário, alerta de mínimo; relatório de CMV (geral e só dos pedidos com baixa); módulo 'insumos' só no Premium; backup 3.17.0 | PR #27 (`f402c81`); telas 3351, banco 1135; conferência cega Opus 1 P1 + 1 P2 + P3 corrigidos com sabotagens pegas; migração 20261209010000 aplicada (203/203); edges daily-backup v15 e manage-users v16; planos rodados (2 planos Premium, loja demo); site no ar conferido |

## 🔧 Falta e eu faço sozinho (ordem recomendada)
| # | Item | Onde | Esforço |
|---|---|---|---|
| A | ✅ feito (item 16) · M03 · Pedido pelo link | sistema | — |
| B | ✅ feito (item 20) · M04 · Fila de pedidos | sistema | — |
| G | ✅ feito (itens 19 e 21) · M12 · NFC-e | sistema | — |
| H | ✅ feito (item 22) · Pix online no link | sistema | — |
| I | ✅ feito (item 23) · Módulos novos dentro do backup | servidor | — |
| J2 | ✅ feito (item 26) · Página pública mais leve | tela | — |
| C | ✅ feito (item 18) · M07 · CRM | sistema | — |
| E | ✅ feito (item 24) · Cardápio e fila nos atalhos | tela | — |
| F | Ligar o domínio ao site e ao sistema (depois do D1) | Cloudflare/Lovable | pequeno |

| L | ✅ NO AR (PR #24, 06/12) (03/12) · migração 20261203020000: a ficha explica o segmento com os parâmetros do CRM da loja; nome da planilha com quebra de linha vira espaço (numeração = a do Excel). Ensaio na produção ok. **Decisão do dono pendente:** nome curto da planilha substitui o nome completo (hoje) ou só preenche cadastro vazio (recomendado) | tela/banco | publicar; decidir o nome |
| M | ✅ feito (item 31) · Resumo de hoje | sistema | — |
| M2 | Resumo de hoje (P2, sem pressa): o cálculo roda o motor inteiro do CRM (936 ms numa base de 60 mil vendas); se crescer, versão enxuta só com VIP e elegíveis | banco | pequeno |
| N | ✅ F10 ensaio e carga (PR #22, relatório `docs/qa/F10_BACKUP_E_CARGA.md`): restauração volta certa (68 tabelas, mesmas somas); carga 10× com p95 ≤ 78 ms e 0 erro; F10-R03 (1ª restauração em projeto novo: 405–549 s → 17,8 s) aplicado no banco em 02/12 | servidor | — |
| N1 | ✅ NO AR (PR #24, 06/12; tela, função e banco conferidos) · FALTA o ensaio real: restaurar o backup da loja demo pela tela e anotar o tempo (03/12) · F10-R01: edge `restaurar-backup` (mesma rotina e travas, limite 140 s, arquivo até 60 MB ≈ 15 mil vendas; a tela usa a chamada direta só se a edge não existir). Banco, isolamento A×B, sabotagens, ensaio na produção e conferência cega Opus ok. F10-R04 (`updated_at`) também pronto (06/12, migração 20261206010000). **Falta: F10-R02** (ver N5) | funções/banco | publicar; R02 depois |
| N5 | F10-R02 (loja > 60 MB ≈ 15 mil vendas; hoje a maior tem 18 MB): restaurar em partes. Desenho recomendado: a edge grava o arquivo em uma tabela de passagem por tabela/lote (`backup_restauracao_partes`, uma transação por lote, sem jsonb único de 256 MB) e a rotina de restauração lê dali tabela a tabela numa transação só (com o limite da edge ou via fila `jobs-worker` para lojas enormes). Exige reescrever `restore_backup_atomic` (56 KB) para ler por tabela — fazer com o ensaio de carga F10 (scripts/f10) e conferência cega, antes de alguma loja chegar a ~10 mil vendas | funções/banco | grande; sem pressa |
| M09b | Tela de cozinha (P3 da conferência): cada toque grava uma linha na trilha de auditoria (o pedido inteiro, antes/depois) — enxugar se pesar; teste de concorrência com 2 conexões; `aria-controls` nas abas do celular. **Decisão do dono:** tempos-alvo 5/12/3 min fixos no código (recomendado: manter; configuração por loja só se pedirem) | banco/tela | pequeno |
| M10b | Entregas (pendências): lançar o acerto como saída de caixa/financeiro (recomendado: próximo lote, com caixa aberto); não há como desfazer uma saída feita por engano. **Decisões do dono:** pedido cancelado na rua fica fora do acerto, sem taxa (recomendado: manter); atendente vê saídas e código do link por 24 h (recomendado: manter); repasse = taxa de entrega cobrada ou o fixo do entregador (recomendado: manter) | banco/tela | médio |
| M15b | Insumos (pendências): aviso de estoque mínimo no Resumo do dia; nome de quem lançou no histórico de movimentos; M16 Compras usa `insumo_entrada`. **Decisões do dono (recomendado: manter):** baixa na conclusão; estoque pode ficar negativo; equipe registra perda sem ver custo; contador sem CMV por ora; CMV% sem a taxa de entrega; só Premium | banco/tela | pequeno |
| N2 | ✅ NO AR (PR #24, 06/12) (03/12) · F10-C03: a fila lê em andamento e encerrados de hoje em 2 consultas, cada uma com os 300 mais novos (as duas sobras da conferência resolvidas) | tela | publicar |
| N3 | ✅ NO AR (PR #24, 06/12) (03/12) · F10-C01: migração `20261203010000_pedepizza_n3_indice_celular.sql` (índice parcial loja + celular normalizado). Teste: sem ela lê 5.000 linhas, com ela < 20; ensaio no banco real (BEGIN/ROLLBACK) = Index Scan no índice novo. Mesmo patch. Telas 3292/3292, banco 1088/1088, conferência cega Opus sem P0/P1/P2. F10-R04 (`updated_at` na restauração) fica junto com o N1 | banco | aplicar o patch, PR, aplicar a migração |
| N4 | Regra de ouro: F10-R01/R02/R03 avisados à sessão do sistema MayFlower em 02/12 (ela vai reproduzir o R03 e medir o R01) | — | feito (aviso) |
| O | ✅ F10: revisão de segurança independente feita (02/12, Opus, só leitura): nenhum P0; 3 P1 — (A) 2º fator não protege backups e ~40 rotinas que gravam; (B) CNPJ/ambiente da NFC-e gravável pela loja; (C) trote em massa no link de pedidos (IP do x-forwarded-for) — e P2/P3 de 2º fator em tabelas | sistema | — |
| O2 | ✅ Correção dos achados de segurança no ar (PR #23, merge 69c37a0): 2º fator em backups e 30 rotinas, backup só da admin, CNPJ fora do alcance da loja, origem pelo cf-connecting-ip (provado em produção) e teto do link; 21 tabelas com 2º fator. SQL 1086/1086, telas 3290/3290; 6 funções republicadas; cardápio público conferido | banco/funções | — |
| O4 | CNPJ/IE/ambiente da NFC-e: hoje só pelo SQL do painel (passo em `docs/fiscal/COMO_LIGAR.md`); tela no painel da Contera quando a nota for ligada | sistema | junto com o fiscal |
| O3 | Regra de ouro: P1-A e P1-C existem na MayFlower (main 24a9bf7) — avisado à sessão "Site MayFlower — continuação (01/12)" em 02/12 | — | feito (aviso) |

| K | Regra de ouro (sem urgência): o filtro de `roda-sabotagens.sh` da MayFlower lê "aprovado" como "prova" (corrigido aqui no PR #13); lá nenhum teste é afetado hoje, por isso não houve aviso | — | — |

| K2 | ✅ Técnica do J2 levada aos outros sistemas (pedido do dono, 18/11) — ver a tabela "Página pública leve nos outros sistemas" abaixo | — | — |

## 🌐 Página pública leve nos outros sistemas (18/11/2026)
| Sistema | Página da cliente | Antes (no ar) | Depois | Situação |
|---|---|---|---|---|
| Minha Maleta | /guias, /termos, /parceiras, /privacidade, guias | 704–710 kB | 226–378 kB | ✅ NO AR (PR #184, `ae5473b`); auditoria no ar ok; registro em `docs/qa/99_POS_DEPLOY.md` da Maleta |
| MayFlower | portal de pontos (/meus-pontos) | 770 kB | 513 kB | ✅ NO AR pela sessão da MayFlower (PR #78 de lá, `0fab2f58`); a conferência cega dela achou a falta do registro na Saúde na partida, corrigido lá e aplicado aqui (item 27) e na Gloss |
| Gloss Club | agendamento online e portal de pontos | 1.095–1.114 kB | 659–683 kB (no ar) | ✅ NO AR 18/11 19h (salão parado 0/0; `main` `7a98344` → `index-BtypTACa.js`); conferido no celular sem erros; registro em `docs/qa/CONTINUAR_AQUI.md` da Gloss |
| Cantina da Ná | portal de pontos | 831 kB | — | ⏸️ não aplicar por decisão do dono (18/11); anotado nas pendências da Cantina (`projeto/CONTINUIDADE.md`) |
| Loja online MayFlower (em breve) | site | 453 kB | — | já enxuto, nada a fazer |
| Red Adega, Fourteen, Cafuné, Contábil Hub | — | — | — | sem página pública para cliente (só telas com login) |
| CRM e BI, Financeiro V4, Portal do Franqueado, Central de Chamados, Espetinhos (demo) | — | — | — | não medidos; pelo tipo, só telas com login |

## 🙋 Depende do dono
| # | Item | Por quê | Recomendação |
|---|---|---|---|
| PUB | ✅ resolvido em 06/12: o dono liberou e pediu "publique o patch" → PR #24 juntado (`36aa80e`) | — | — |
| D1 | ~~Registrar pizzalia.com.br~~ → nome mudou para Pede Pizza; **pedepizzaapp.com.br comprado** (01/12/2026) | — | feito pelo dono |
| DOM | Ligar o domínio: `pedepizzaapp.com.br` → site de vendas (Cloudflare Pages, projeto pizzalia → Custom domains) e `app.pedepizzaapp.com.br` → sistema (Lovable → Settings → Domains); registros no registro.br (ou passar o DNS para a Cloudflare) | hoje só abrem pizzalia.pages.dev e pizzalia.lovable.app | o dono liga nos painéis; depois o Claude ajusta a entrada (Auth: Site URL e Redirect URLs), APP_URL/ALLOWED_ORIGINS das funções e o link do CRM, e confere |
| D3b | Instagram @pedepizza (ou parecido) e INPI do nome novo | marca | pesquisar e criar |
| 2FA | Ativar o código no seu login | sem isso o roteiro não libera o painel Contera | 5 minutos, passo a passo enviado |
| MP | Conta e chaves do Mercado Pago | cobrar a mensalidade e o Pix online (para ligar o Pix de uma pizzaria: as chaves dela nos segredos do servidor, `PEDIDO_LINK_<ID DA LOJA>_MP_ACCESS_TOKEN` e `_MP_WEBHOOK_SECRET`, e o aviso do Mercado Pago apontando para a função `pedido-link-aviso`) | quando for vender (a conciliação está pausada até lá) |
| R2 | Cópia do backup fora do Supabase (Cloudflare R2) | segurança se o Supabase falhar | AUTORIZADO em 13/11 ("PODE CRIAR O R2"), mas TRAVADO: a chave da Cloudflare desta sessão não tem permissão de R2 nem de criar chaves (Authentication error / Unauthorized). Falta o dono ampliar a permissão (opção A) ou criar o bucket e a chave no painel (opção B) |
| MP-pausa | A conciliação do Mercado Pago está PAUSADA (cron mp-reconcile-30min) até existirem as chaves | evitava um alarme crítico a cada 30 min | religar junto com o MP: `cron.alter_job(..., active := true)` |
| Fiscal | Emissor parceiro (NFC-e) e certificado A1 | nota fiscal é do plano Premium | decidir o parceiro antes de vender o Premium |
| Resend | Chave de e-mail | e-mails do sistema (cadastro, relatórios, cópia semanal) | junto com o domínio |
| Cadastro | Abrir o cadastro sozinho (chaves do "não sou robô") | lançamento | no lançamento |
| D2 | INPI | proteger a marca | pesquisar em busca.inpi.gov.br |
| D3 | @pizzalia no Instagram | marca | criar |
| D8 | Encarregado de dados e revisão jurídica | LGPD e contratos | escolher e mandar ao jurídico |

## ❓ Decisões de negócio deixadas pelos módulos (todas já com o padrão recomendado em uso; o dono só confirma ou muda)
| # | Decisão | Padrão em uso |
|---|---|---|
| N1 | Preço da pizza de vários sabores | o sabor mais caro (a loja pode escolher a média) |
| N2 | Pizzaria sem horário cadastrado no link | aceita pedido quando o link está ligado e sem pausa |
| N3 | Aniversariante sem nenhum pedido entra no CRM? | não entra (igual à especificação) |
| N4 | Texto da autorização de marketing (versão "v1") | o da especificação |
| N5 | Cardápio com mensalidade atrasada | só consulta, como as outras telas de gestão |
| N6 | NFC-e com a loja suspensa | continua emitindo (obrigação legal) |
| N7 | Como cobrar o módulo fiscal avulso (R$ 79) | hoje só liga o módulo; cobrança separada não existe |

