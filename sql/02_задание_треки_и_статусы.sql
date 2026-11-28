-- задание 2: все трекеры и их статусы
-- колонки status в базе нет, поэтому считаем из флагов
-- приоритет: сначала finished, потом cancelled, потом inDelivery

select track,
    case
        when finished then 2
        when cancelled then -1
        when "inDelivery" then 1
        else 0
    end as status
from "Orders"
order by track;
