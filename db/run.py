# -*- coding: utf-8 -*-
"""Запуск SQL-запросов к базе стенда без psql — через драйвер psycopg.

Использование:
  python db/run.py --host <хост_стенда> sql/01_задание_курьеры_в_доставке.sql
  python db/run.py --host <хост_стенда> -c "select count(*) from \"Orders\""
  python db/run.py --host <хост_стенда> --check      только проверка соединения

Прокси PostgreSQL выбирает стенд по application_name, поэтому он подставляется
автоматически из первой части имени хоста (идентификатор стенда).
"""
import argparse
import io
import os
import sys

import psycopg


def connect(args):
    """Подключение к базе стенда.

    Прокси PostgreSQL определяет, к какому именно стенд-контейнеру идти, по
    application_name — если его не задать, сервер отвечает
    «FATAL: Cannot determine server UUID». Поэтому по умолчанию берём первую
    часть имени хоста (идентификатор стенда).
    """
    app_name = args.app_name or args.host.split('.')[0]
    return psycopg.connect(
        host=args.host, port=args.port, user=args.user, password=args.password,
        dbname=args.dbname, sslmode=args.sslmode, connect_timeout=args.timeout,
        application_name=app_name,
    )


def print_table(cols, rows):
    widths = [len(c) for c in cols]
    text_rows = []
    for r in rows:
        cells = ['' if v is None else str(v) for v in r]
        text_rows.append(cells)
        widths = [max(a, len(b)) for a, b in zip(widths, cells)]
    line = ' | '.join(c.ljust(w) for c, w in zip(cols, widths))
    print(line)
    print('-' * len(line))
    for cells in text_rows:
        print(' | '.join(v.ljust(w) for v, w in zip(cells, widths)))
    print(f'({len(text_rows)} строк)')


def split_statements(sql: str):
    """Разбивает текст .sql на запросы.

    Фрагмент считается запросом, если в нём есть хотя бы одна строка, не являющаяся
    комментарием. Старая версия отбрасывала весь фрагмент, если он начинался с `--`,
    из-за чего файлы с пояснениями выполнялись вхолостую.
    """
    parts = []
    for chunk in sql.split(';'):
        body = chunk.strip()
        if not body:
            continue
        code_lines = [ln for ln in body.splitlines()
                      if ln.strip() and not ln.strip().startswith('--')]
        if code_lines:
            parts.append(body)
    return parts


def run_sql(conn, sql, label=''):
    parts = split_statements(sql)
    if not parts:
        print('   (в файле нет исполняемых запросов)')
        return
    with conn.cursor() as cur:
        for i, q in enumerate(parts, start=1):
            if label:
                print(f'\n--- {label}: запрос {i} из {len(parts)} ---')
            print(' '.join(q.split())[:300])
            cur.execute(q)
            if cur.description:
                print_table([d.name for d in cur.description], cur.fetchall())
            else:
                print(f'-> выполнено, затронуто строк: {cur.rowcount}')
    conn.commit()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--host', default=os.environ.get('STAND_HOST', ''))
    ap.add_argument('--port', type=int, default=5432)
    ap.add_argument('--user', default='morty')
    ap.add_argument('--password', default=os.environ.get('STAND_DB_PASSWORD', 'smith'))
    ap.add_argument('--dbname', default='scooter_rent')
    ap.add_argument('--sslmode', default='disable')
    ap.add_argument('--app-name', default='',
                    help='имя приложения для прокси БД; по умолчанию — идентификатор стенда из хоста')
    ap.add_argument('--timeout', type=int, default=15)
    ap.add_argument('--check', action='store_true', help='только проверить соединение')
    ap.add_argument('-c', '--command', help='выполнить SQL из командной строки')
    ap.add_argument('files', nargs='*', help='пути к .sql файлам')
    args = ap.parse_args()

    if not args.host:
        print('нужен адрес стенда: --host <id>.serverhub.praktikum-services.ru')
        sys.exit(2)

    print(f'подключение: {args.user}@{args.host}:{args.port}/{args.dbname}')
    try:
        conn = connect(args)
    except Exception as e:
        print(f'НЕ ПОДКЛЮЧИЛОСЬ: {type(e).__module__}.{type(e).__name__}: {e}')
        print('\nЧто попробовать:')
        print('  1) проверить порт: Test-NetConnection <хост> -Port 5432')
        print('  2) спросить у наставника точные host/port/sslmode для psql')
        print('  3) если нужен именно psql — запустить Docker Desktop и использовать db/psql.ps1')
        sys.exit(1)

    with conn:
        v = conn.execute('select version()').fetchone()[0]
        print('соединение установлено:', ' '.join(v.split())[:80])
        if args.check:
            tables = conn.execute(
                "select table_name from information_schema.tables "
                "where table_schema='public' order by table_name").fetchall()
            print('таблицы:', [t[0] for t in tables])
            return
        if args.command:
            run_sql(conn, args.command)
        for f in args.files:
            path = f if os.path.isabs(f) else os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f)
            if not os.path.exists(path):
                print(f'файл не найден: {path}')
                continue
            print(f'\n########## {os.path.basename(path)} ##########')
            sql = io.open(path, encoding='utf-8-sig').read()
            run_sql(conn, sql, label=os.path.basename(path))


if __name__ == '__main__':
    main()
