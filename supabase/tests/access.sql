-- Use only with a disposable database or the dedicated portfolio project.
-- Test identities never commit. No live user identity or session is read.
begin;
select set_config('test.owner',gen_random_uuid()::text,true);
select set_config('test.peer',gen_random_uuid()::text,true);
insert into auth.users(id) values (current_setting('test.owner')::uuid),(current_setting('test.peer')::uuid);
insert into public.engineering365_releases values
 (920001,'fixture-public',repeat('a',40),'{}',true),
 (920002,'fixture-draft',repeat('b',40),'{}',false);
insert into public.engineering365_examples values
 (920001,'sample','{}','{}'),(920002,'sample','{}','{}');
set local role anon;
do $$ begin
 if (select count(*) from public.engineering365_releases where day in (920001,920002))<>1
    or (select count(*) from public.engineering365_examples where day in (920001,920002))<>1
    or exists(select 1 from public.engineering365_examples where day=920002)
    or has_table_privilege(current_user,'public.engineering365_runs','select')
    or has_any_column_privilege(current_user,'public.engineering365_runs','insert')
    or has_table_privilege(current_user,'public.engineering365_releases','insert,update,delete')
    or has_table_privilege(current_user,'public.engineering365_examples','insert,update,delete')
    then raise exception 'anonymous permission failure'; end if;
end $$;
reset role;
set local role authenticated;
select set_config('request.jwt.claim.sub',current_setting('test.owner'),true);
insert into public.engineering365_runs(day,parameters) values(920001,'{"budget_N":12000}');
do $$ begin
 if (select count(*) from public.engineering365_runs where day=920001)<>1
    or exists(select 1 from public.engineering365_releases where day=920002)
    or has_table_privilege(current_user,'public.engineering365_runs','update,delete')
    or has_table_privilege(current_user,'public.engineering365_releases','insert,update,delete')
    or has_table_privilege(current_user,'public.engineering365_examples','insert,update,delete')
    then raise exception 'owner permission failure'; end if;
 begin
   insert into public.engineering365_runs(day,parameters) values(920002,'{}');
   raise exception 'draft accepted';
 exception when insufficient_privilege then null; end;
 begin
   insert into public.engineering365_runs(day,parameters,owner_id) values(920001,'{}',current_setting('test.peer')::uuid);
   raise exception 'spoof accepted';
 exception when insufficient_privilege then null; end;
 begin
   insert into public.engineering365_runs(day,parameters) values(920001,jsonb_build_object('p',repeat('x',16385)));
   raise exception 'oversize accepted';
 exception when check_violation then null; end;
end $$;
select set_config('request.jwt.claim.sub',current_setting('test.peer'),true);
do $$ begin
 if exists(select 1 from public.engineering365_runs where day=920001) then raise exception 'peer access'; end if;
end $$;
reset role;
rollback;
