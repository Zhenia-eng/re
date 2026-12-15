# Перевірка критеріїв приймання (FR-01)

| Критерій | Вхідні дані | Очікуваний результат | Фактичний результат | Статус | 
| :--- | :--- | :--- | :--- | :---: |
| **AC-01** | Заявка: `category="electrical"`, `status="new"`, `technician_id=None`<br>Майстер: `id=1`, `specialty="electrical"`, `active=True` | Призначення успішне: `technician_id=1`, `status="in_progress"` | Призначення успішне: `technician_id=1`, `status="in_progress"` | **PASS** |
| **AC-02** | Заявка: `category="electrical"`, `status="new"`, `technician_id=None`<br>Майстер: `id=2`, `specialty="mechanical"`, `active=True` | Відмова (невідповідність спеціалізації); заявка без змін (`status="new"`, `technician_id=None`) | Відмова (спеціалізація не збігається); заявка без змін (`status="new"`, `technician_id=None`) | **PASS** |
| **AC-03** | Заявка: `category="electrical"`, `status="new"`, `technician_id=None`<br>Майстер: `id=3`, `specialty="electrical"`, `active=False` | Відмова (майстер неактивний); заявка без змін (`status="new"`, `technician_id=None`) | Відмова (майстер неактивний); заявка без змін (`status="new"`, `technician_id=None`) | **PASS** |
