# Запуск у теці матеріалів: python dispatch.py
# Одна хвилина в журналі відповідає одному кроку.
import csv
from pathlib import Path

with Path(__file__).with_name('orders.csv').open(encoding='utf8') as source:
    queue = [row['номер'] for row in list(csv.DictReader(source))[:6]]
sent = []
for minute in range(16):
    if not queue:
        continue
    order = queue.pop(0)
    try:
        if minute == 1:
            raise ConnectionError()
        if minute == 3:
            queue.insert(0, order)
        sent.append(order)
        if minute == 4:
            raise TimeoutError()
        print(minute, order, 'прийнято')
    except (ConnectionError, TimeoutError):
        print(minute, 'немає відповіді')
print('Журнал кур’єра', sent)
