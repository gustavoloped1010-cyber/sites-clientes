-- Rodar UMA vez no Supabase: SQL Editor > New query > colar > Run
create extension if not exists pgcrypto;

create table if not exists public.lojas (
  slug text primary key,
  user_id uuid unique references auth.users(id) on delete set null,
  criado_em timestamptz default now()
);

create table if not exists public.agendamentos (
  id uuid primary key default gen_random_uuid(),
  loja text not null references public.lojas(slug) on delete cascade,
  cliente text not null check (char_length(cliente) between 2 and 80),
  telefone text not null check (telefone ~ '^[0-9]{10,13}$'),
  servico text not null check (char_length(servico) <= 80),
  preco numeric(10,2) check (preco >= 0 and preco < 100000),
  data date not null,
  hora text not null check (hora ~ '^[0-2][0-9]:[0-5][0-9]$'),
  status text not null default 'confirmado' check (status in ('confirmado','concluido','cancelado')),
  criado_em timestamptz default now()
);

-- impede dois agendamentos no mesmo horário da mesma loja
create unique index if not exists agend_unico on public.agendamentos (loja, data, hora) where status <> 'cancelado';

alter table public.lojas enable row level security;
alter table public.agendamentos enable row level security;

-- cliente do site (anônimo) só pode CRIAR agendamento confirmado, de hoje em diante
drop policy if exists "site cria agendamento" on public.agendamentos;
create policy "site cria agendamento" on public.agendamentos for insert to anon
  with check (status = 'confirmado' and data >= current_date and data <= current_date + 60);

-- dono logado vê e altera só os da própria loja
drop policy if exists "dono le" on public.agendamentos;
create policy "dono le" on public.agendamentos for select to authenticated
  using (loja in (select slug from public.lojas where user_id = auth.uid()));
drop policy if exists "dono altera" on public.agendamentos;
create policy "dono altera" on public.agendamentos for update to authenticated
  using (loja in (select slug from public.lojas where user_id = auth.uid()));
drop policy if exists "dono ve loja" on public.lojas;
create policy "dono ve loja" on public.lojas for select to authenticated using (user_id = auth.uid());

-- site público só descobre QUAIS horários estão ocupados (sem nomes/telefones)
create or replace function public.horarios_ocupados(p_loja text, p_data date)
returns table(hora text) language sql security definer set search_path = public as $$
  select a.hora from public.agendamentos a
  where a.loja = p_loja and a.data = p_data and a.status <> 'cancelado';
$$;
grant execute on function public.horarios_ocupados(text, date) to anon, authenticated;

-- ===== Ativar um cliente que pagou =====
-- 1) Authentication > Users > Add user: e-mail <usuario>@painel.rkgrowth.app + senha forte (marcar "Auto Confirm")
-- 2) Rodar:
--    insert into public.lojas (slug, user_id)
--    values ('<slug>', (select id from auth.users where email = '<usuario>@painel.rkgrowth.app'));
