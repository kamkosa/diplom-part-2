-- задание 1: логины курьеров и сколько у них заказов в доставке
-- левый джойн, чтобы курьеры без таких заказов тоже попали в ответ, с нулём

select c.login,
    count(o.id) as orders_in_delivery
from "Couriers" as c
left join "Orders" as o
    on o."courierId" = c.id
    and o."inDelivery" = true
group by c.login
order by c.login;