-- Задание по базе: разведка схемы.
-- Важно: таблицы называются с заглавной буквы, поэтому в psql их нужно брать в двойные кавычки.

-- список таблиц
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;

-- колонки таблицы заказов
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'Orders'
ORDER BY ordinal_position;

-- колонки таблицы курьеров
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'Couriers'
ORDER BY ordinal_position;

-- масштаб выборки
SELECT (SELECT COUNT(*) FROM "Orders")    AS orders_total,
       (SELECT COUNT(*) FROM "Couriers")  AS couriers_total;

-- замечание, важное для задания 2: колонки status в базе нет.
-- Статус заказа — производная от флагов finished / cancelled / inDelivery.
SELECT column_name
FROM information_schema.columns
WHERE table_name = 'Orders' AND column_name = 'status';
