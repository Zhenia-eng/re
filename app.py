def assign_technician(ticket: dict, technician: dict) -> tuple[bool, str]:
    """
    Призначає майстра на нову заявку відповідно до вимоги FR-01 (Варіант 1).  
    Повертає кортеж (успіх: bool, повідомлення: str).
    """
    if ticket.get("status") != "new" or ticket.get("technician_id") is not None:
        return False, "Відмова: заявка не є новою або вже має призначеного майстра."

    if not technician.get("active"):
        return False, "Відмова: майстер неактивний (active = False)."

    if ticket.get("category") != technician.get("specialty"):
        return (
            False,
            f"Відмова: спеціалізація майстра ({technician.get('specialty')}) "
            f"не збігається з категорією заявки ({ticket.get('category')}).",
        )

    ticket["technician_id"] = technician["id"]
    ticket["status"] = "in_progress"
    return True, f"Успіх: майстра #{technician['id']} призначено на заявку."


if __name__ == "__main__":
    # AC-01: Активний майстер electrical для заявки electrical
    ticket_1 = {"id": 101, "category": "electrical", "status": "new", "technician_id": None}
    tech_1 = {"id": 1, "specialty": "electrical", "active": True}
    ok_1, msg_1 = assign_technician(ticket_1, tech_1)
    assert ok_1 is True and ticket_1["technician_id"] == 1 and ticket_1["status"] == "in_progress"
    print(f"AC-01: {msg_1} -> {ticket_1}")

    # AC-02: Активний майстер mechanical для заявки electrical
    ticket_2 = {"id": 102, "category": "electrical", "status": "new", "technician_id": None}
    tech_2 = {"id": 2, "specialty": "mechanical", "active": True}
    ok_2, msg_2 = assign_technician(ticket_2, tech_2)
    assert ok_2 is False and ticket_2["technician_id"] is None and ticket_2["status"] == "new"
    print(f"AC-02: {msg_2} -> {ticket_2}")

    # AC-03: Неактивний майстер electrical для заявки electrical
    ticket_3 = {"id": 103, "category": "electrical", "status": "new", "technician_id": None}
    tech_3 = {"id": 3, "specialty": "electrical", "active": False}
    ok_3, msg_3 = assign_technician(ticket_3, tech_3)
    assert ok_3 is False and ticket_3["technician_id"] is None and ticket_3["status"] == "new"
    print(f"AC-03: {msg_3} -> {ticket_3}")
