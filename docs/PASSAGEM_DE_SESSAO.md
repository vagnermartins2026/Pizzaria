# Passagem de sessão — Pede Pizza (antigo Pizzalia)

## ▶️ RETOMADA (07/12/2026, fim da noite) — comece por aqui

**M15 · Insumos, ficha técnica e CMV NO AR (07/12):** PR #27 (`f402c81`); migração 20261209010000 aplicada (203/203); edges daily-backup v15
(backup 3.17.0) e manage-users v16; `docs/auditoria/pedepizza-insumos-planos.sql` rodado (2 planos Premium, loja demo ligada); site no ar conferido
(marcas "só dos pedidos com baixa" e "insumo_custo_unitario_alto"). Conferência cega Opus: 1 P1 (ficha da base não se corrigia), 1 P2 ("1.500" virava
1,5) e P3 corrigidos. Regra de ouro: nada vale na MayFlower (suspeita do cancel_sale descartada: a versão atual já trava por id). Pendências: M15b.
Próximos sugeridos: M11 Cupons e fidelidade (R2) ou M16 Compras (fecha o ciclo do estoque).

## RETOMADA de 07/12/2026 (noite)

**M10 · Entregas e entregadores NO AR (07/12):** PR #26 (`e577d60`); migração 20261208010000 aplicada (202/202); edges entrega-link v1
(sem JWT; código falso → 404 link_invalido conferido) e daily-backup v14 (backup 3.16.0); `docs/auditoria/pedepizza-entregas-planos.sql` rodado
(4 planos, loja demo ligada); site no ar conferido (marcas "Despachar em Entregas" e "Entregas e entregadores"; /entrega/<falso> mostra o aviso).
Conferência cega Opus: 0 P1; 2 P2 (fila contornava o despacho; limite do link contava acessos válidos) e 7 P3 corrigidos. Regra de ouro:
o achado do limite não vale na MayFlower (nenhuma página pública dela se atualiza sozinha). Pendências e decisões: backlog M10b.
Próximo da R2 sugerido: M15 Insumos/CMV.

## RETOMADA de 07/12/2026 (manhã)

**M09 · Tela de cozinha NO AR (07/12):** PR #25 (`6439085`); migração 20261207010000 aplicada (201/201); `docs/auditoria/pedepizza-cozinha-planos.sql`
rodado (módulo nos 4 planos Profissional/Premium; loja demo com 'cozinha' ativo); edges daily-backup v13 e manage-users v15; site publicado pelo
conector desta vez (`index-DsyCNTrG`). Pendências: backlog M09b. Próximos da R2 sugeridos: M10 Entregadores, M15 Insumos/CMV.

## RETOMADA de 06/12/2026

**PUBLICADO em 06/12:** PR #24 juntado (`36aa80e`); 3 migrações aplicadas (200/200); edge `restaurar-backup` v1 (verify_jwt, 401 sem
login); site publicado pelo dono no Lovable (o `deploy_project` pelo conector não pegou duas vezes) — no ar `index-CQSWv-pi` com
`restaurar-backup`, `x-loja` e `inativo_dias` no pacote; /login e /pedir/forno-da-vila-demo sem erro. Falta: ensaio real do N1 (restaurar
o backup da loja demo pela tela, logado como dona, e anotar o tempo) — o controle de permissões barrou a chamada contra a loja real.

**06/12:** o dono repetiu "adiante tudo"; `add_repo` com escrita no `pizzalia` foi recusado de novo (item PUB). Feito: **F10-R04**
(migração `20261206010000`: a restauração preserva o `updated_at` do arquivo na parte principal; nos módulos marca a hora atual),
ensaio na produção em BEGIN/ROLLBACK, conferência cega Opus (1 P3, corrigido com teste e sabotagem). O patch passou a ter 6 commits:
`docs/patches/pede-pizza-N1-N2-N3-L-R04.patch`. F10-R02 ficou desenhado no backlog (N5), sem código.

## RETOMADA de 03/12/2026 (fim do dia)

**Pedido do dono (03/12):** "Adiante tudo que der; o que precisar de decisão minha, anote no backlog e pule."

**Prontos e provados, NÃO publicados** (o controle de permissões recusa `add_repo` com escrita no `pizzalia`, mesmo com o pedido do
dono — item PUB do backlog). Tudo em `docs/patches/pede-pizza-N1-N2-N3-L-R04.patch` = 5 commits sobre a main `69c37a0`
(o clone local tinha o ramo `claude/n2-n3-fila-e-celular`):
1. **N2** · a fila lê em andamento e encerrados de hoje em 2 consultas, cada uma com os 300 mais novos (pedido novo nunca some).
2. **N3** · migração `20261203010000` (índice do celular normalizado; ensaio na produção = Index Scan).
3. **L** · migração `20261203020000` (a ficha explica o segmento com os parâmetros do CRM da loja) + nome da planilha sem quebra de linha.
4. **N1** · edge `restaurar-backup` (F10-R01): confere o JWT, conexão direta (`SUPABASE_DB_URL`), transação com `statement_timeout` 140 s,
   claims do JWT + `SET LOCAL ROLE authenticated`, confere `auth.uid()` = sub (a rotina PULA as travas sem pessoa) e chama a MESMA
   `restore_backup_atomic`. Teto 60 MB lido em partes. Tela usa a edge (cai na chamada direta só com 404). Conferido na produção em
   BEGIN/ROLLBACK: `postgres` é membro de `authenticated`, não é superusuário; depois do SET ROLE o limite fica 140 s e `auth.uid()` é a pessoa.
Provas: telas 3304/3304; banco 1092+ (ver o fim da rodada); conferências cegas Opus sem P0/P1 (P3 corrigidos); sabotagens pegas.

**Para publicar:** `git am docs/patches/pede-pizza-N1-N2-N3-L-R04.patch` num clone da main do pizzalia → PR → merge (SHA completo;
a integração publica a edge nova e aplica as 2 migrações) → conferir `idx_customers_user_celular`, `clientes_o_que_sabemos` com
'limites', a edge `restaurar-backup` respondendo 401 sem login, e o texto no ar (`procura-no-ar.py`). Depois, restaurar o backup da
loja demo pela tela (ensaio real do N1) e anotar o tempo.

**Próximos sem o dono:** F10-R02 (restaurar por tabela, loja > 60 MB) · F10-R04 (`updated_at` na restauração) · M2 (Resumo enxuto, só se crescer).
**Decisões do dono:** PUB (liberar escrita) · nome curto da planilha (recomendado: só preencher vazio) · as de sempre (domínio, MP, fiscal, R2…).

## RETOMADA anterior (02/12/2026)

**Autorização vigente do dono (01/12/2026):** "Faça tudo o que conseguir fazer, aprovo toda aplicação e publicação. Adiante tudo
sem mim e sem interrupções; o que depender de mim, pule e deixe no backlog." Vale para aplicar migrations no banco do Pede Pizza,
publicar funções e o site (Lovable `deploy_project`) e o site de vendas (Cloudflare). NÃO vale para mexer na MayFlower.

**Nome:** o produto agora é **Pede Pizza** · slogan "Pediu, pagou, tá no forno" · domínio `pedepizzaapp.com.br` (comprado, ainda não ligado).
Desenho recomendado: site de vendas em `pedepizzaapp.com.br` (Cloudflare Pages, projeto `pizzalia`, ramo `claude/sweet-faraday-9fvbeh` do
repositório Pizzaria, pasta `site/`) e sistema em `app.pedepizzaapp.com.br` (Lovable).

**No ar e conferido (main do `vagnermartins2026/pizzalia` = `69c37a0`; banco com 197 migrations):**
- PR #19 nome Pede Pizza (17 funções republicadas) · site de vendas com o nome novo (commit `0295673` no ramo do site)
- PR #20 ficha do cliente "O que sabemos" + importar planilha · PR #21 M08 Resumo de hoje
- PR #22 F10 ensaio de backup e carga 10× (relatório `docs/qa/F10_BACKUP_E_CARGA.md`; F10-R03 aplicado)
- PR #23 correções da revisão de segurança (2º fator em backups e 30 rotinas, CNPJ fora da loja, cf-connecting-ip, teto do link)
- MayFlower avisada (regra de ouro) de: 2FA nos backups, x-forwarded-for, F10-R01/R02/R03 — sessão do sistema MayFlower
  `session_01GPRJ8FAh1NbAHH7Si84vWb` respondeu que vai reproduzir; referência do commit enviada.

**Próximos passos sem o dono (por prioridade), ver `docs/BACKLOG.md`:**
1. N1 · função do servidor `restaurar-backup` (F10-R01/R02: restaurar pela tela estoura ~8 s; loja grande passa do teto do jsonb).
2. N2 · fila corta em 300 pelos mais antigos → cortar pelos mais novos. N3 · índice de celular ao concluir pedido; `updated_at` na restauração.
3. L · sobras da ficha de clientes (número da linha com quebra; explicação fixa dos segmentos). M2 · Resumo mais leve se crescer.
4. Revisão independente (Opus) de cada entrega antes de publicar; prova falha-antes/passa-depois.

**Decisões do dono (com a ação recomendada):**
- Domínio (DOM no backlog): ligar `pedepizzaapp.com.br` → site de vendas (Cloudflare Pages → Custom domains) e `app.pedepizzaapp.com.br` →
  Lovable (Settings → Domains); depois o Claude ajusta Auth (Site URL/Redirect URLs), APP_URL/ALLOWED_ORIGINS e o link do CRM.
- Nome curto na planilha: recomendado "só preencher quando o cadastro estiver vazio" (hoje substitui).
- Mercado Pago, emissor fiscal + A1, 2FA do dono, R2 (backup fora do Supabase — nunca rodou), Resend, Turnstile do link, INPI, Instagram, jurídico.

**Avisos técnicos:**
- Ferramentas `mcp__github__` aposentadas: PR por `gh api repos/{o}/{r}/pulls -f ...`; merge `gh api -X PUT .../pulls/N/merge -f sha=<SHA completo>`
  (405 "Base branch was modified" logo depois de abrir = espere 15 s e repita).
- Postgres local: `service postgresql start`; senha `ALTER USER postgres PASSWORD 'postgres'` se pedir.
- Ensaio no banco real: `scripts/ops/ensaio.py <migration> "<consulta>"` (BEGIN…ROLLBACK); aplicar: `python3 scripts/ops/aplica.py
  supabase/migrations` (de dentro do repo pizzalia); publicar funções: `python3 scripts/ops/publica.py <slugs>`. Também em `scripts/ops/`:
  `crmhash.py` (assinatura do motor do CRM antes/depois de uma migração) e `procura-no-ar.py <site> "<texto>"` (conferência no ar).
- Conferência no ar: procurar o texto da entrega nos JS de https://pizzalia.lovable.app (seguindo os imports a partir de /login).
- Duas migrações no mesmo dia: combine o número de versão entre os ramos (já houve choque 20261202030000).

## Ferramentas e fatos que economizam tempo
- SQL no banco real: `POST https://api.supabase.com/v1/projects/tsidqofldtkkgexbmtor/database/query` com `{"query": ...}` — a chave entra sozinha pelo proxy (`Authorization: Bearer x`). Nunca imprimir segredo.
- Loja demo "Forno da Vila (DEMO)": `1e45234c-bd80-52ab-b4e0-983c9d2eee6b`; link público `/pedir/forno-da-vila-demo`.
- Teste de tela no ar: link mágico (`generate_link` admin → `/auth/v1/verify` com `email_otp`) e gravar a sessão em `localStorage["sb-tsidqofldtkkgexbmtor-auth-token"]`; bloquear fontes do Google no Playwright (senão o print trava).
- Prova vale só com "falha no código antigo, passa no novo" (sabotagem). Merge só com SHA completo (já errei duas vezes com SHA errado → 409).
- Regra de ouro: erro achado aqui que possa existir na MayFlower → conferir no `mayflowermoda-adca489c` e avisar a sessão ativa dela (`send_message`).
- Tudo em português; subagentes Opus, nunca Fable; 1 ou 2 ajudantes por vez.
- Carga da demo: `db/seed/montar_carga_base.py` + prova `db/seed/testar_carga_base.sh` (ver `db/seed/LEIAME.md`).
