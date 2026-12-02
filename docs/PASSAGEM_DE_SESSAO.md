# Passagem de sessão — Pede Pizza (antigo Pizzalia)

## ▶️ RETOMADA (03/12/2026) — comece por aqui

**O que esta sessão fez (disparada por aviso automático, sem o dono presente):**
- N2 e N3 prontos e provados, mas **NÃO publicados**: o acesso de escrita ao `vagnermartins2026/pizzalia` foi recusado pelo controle de
  permissões da sessão (o pedido veio de um aviso automático, não de uma mensagem do dono). O trabalho está em
  `docs/patches/N2-N3-fila-e-celular.patch` (2 commits sobre a main `69c37a0`). Provas: telas 3292/3292, banco 1088/1088, teste do N2 falha
  no código antigo, teste do N3 compara base sem/com a migração (5.000 linhas lidas → < 20), ensaio no banco real em BEGIN/ROLLBACK com
  Index Scan no índice novo (nada ficou: o índice não existe na produção), conferência cega Opus sem P0/P1/P2 (P3 corrigidos).
- **Para publicar** (precisa do dono liberar a escrita no pizzalia nesta ou noutra sessão): `git am docs/patches/N2-N3-fila-e-celular.patch`
  num clone da main do pizzalia → ramo `claude/n2-n3-fila-e-celular` → PR → merge (SHA completo) → `aplica.py` aplica a migração
  20261203010000 (a integração do GitHub pode aplicar sozinha) → conferir `to_regclass('public.idx_customers_user_celular')` e o texto no ar.

**N1 · desenho recomendado (não implementado):** função `restaurar-backup` que recebe o arquivo já conferido pela tela (o texto, sem
reinterpretar o JSON, para poupar memória), confere o login e abre uma conexão direta ao banco (`SUPABASE_DB_URL`) numa transação com
`SET LOCAL statement_timeout = '140s'`, `set_config('request.jwt.claims', <claims do JWT conferido>, true)` e `SET LOCAL ROLE authenticated`,
e chama a MESMA `restore_backup_atomic` — todas as travas de hoje (dona, 2º fator, assinatura, arquivo incoerente) continuam valendo, só o
limite de tempo muda (o `statement_timeout` do papel vale no login, não no SET ROLE — conferir isso no Supabase antes). Resolve o F10-R01
(até ~118 MB / 30 mil vendas). O F10-R02 (> 256 MB) continua: exige restaurar por tabela, item separado. Junto: F10-R04 (`updated_at`).
Alternativas descartadas: subir o limite do papel `authenticated` (vale para todo o sistema); chamar com a chave de serviço (perde o
`auth.uid()` e as travas).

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
