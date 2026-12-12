-- Trace Prompt Library, used by developer.html.
-- Run once in Supabase → SQL Editor → New query → Run. Safe to run again.
-- Only accounts already in public.admins (the same people who use admin.html) can read or change blocks.

create table if not exists public.prompt_blocks (
  id uuid primary key default gen_random_uuid(),
  cat text not null check (cat in ('base', 'style', 'images', 'copy', 'interact', '3d')),
  title text not null check (char_length(btrim(title)) > 0),
  body text not null check (char_length(btrim(body)) > 0),
  used text not null default '',
  tags text[] not null default '{}',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists prompt_blocks_cat_title_idx on public.prompt_blocks (cat, title);

alter table public.prompt_blocks enable row level security;

revoke all on table public.prompt_blocks from anon, public;
grant select, insert, update, delete on table public.prompt_blocks to authenticated;

drop policy if exists prompt_blocks_admin_select on public.prompt_blocks;
create policy prompt_blocks_admin_select on public.prompt_blocks
  for select to authenticated
  using (public.is_admin());

drop policy if exists prompt_blocks_admin_insert on public.prompt_blocks;
create policy prompt_blocks_admin_insert on public.prompt_blocks
  for insert to authenticated
  with check (public.is_admin());

drop policy if exists prompt_blocks_admin_update on public.prompt_blocks;
create policy prompt_blocks_admin_update on public.prompt_blocks
  for update to authenticated
  using (public.is_admin())
  with check (public.is_admin());

drop policy if exists prompt_blocks_admin_delete on public.prompt_blocks;
create policy prompt_blocks_admin_delete on public.prompt_blocks
  for delete to authenticated
  using (public.is_admin());
