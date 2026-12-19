-- Run only in a disposable test database after migration. Two authenticated test users required.
begin;
do $$ begin
 if (select count(*) from auth.users)<2 then raise exception 'seed two test users'; end if;
end $$;
select set_config('test.owner',(select id::text from auth.users order by id limit 1),true);
select set_config('test.peer',(select id::text from auth.users order by id offset 1 limit 1),true);
insert into public.engineering365_releases values
(920001,'fixture',repeat('a',40),'{}',true),(920002,'fixture',repeat('b',40),'{}',false);
set local role anon;
do $$ begin
 if (select count(*) from public.engineering365_releases where day in (920001,920002))<>1
    or has_table_privilege(current_user,'public.engineering365_runs','select')
    then raise exception 'anonymous access failed'; end if;
end $$;
reset role;
set local role authenticated;
select set_config('request.jwt.claim.sub',current_setting('test.owner'),true);
insert into public.engineering365_runs(day,parameters) values(920001,'{"budget_N":12000}');
do $$ begin
 if (select count(*) from public.engineering365_runs where day=920001)<>1 then raise exception 'owner read'; end if;
 begin
   insert into public.engineering365_runs(day,parameters) values(920002,'{}');
   raise exception 'draft accepted';
 exception when insufficient_privilege then null; end;
 begin
   insert into public.engineering365_runs(day,parameters,owner_id) values(920001,'{}',current_setting('test.peer')::uuid);
   raise exception 'spoof accepted';
 exception when insufficient_privilege then null; end;
end $$;
select set_config('request.jwt.claim.sub',current_setting('test.peer'),true);
do $$ begin
 if exists(select 1 from public.engineering365_runs where day=920001) then raise exception 'peer access'; end if;
end $$;
rollback;
