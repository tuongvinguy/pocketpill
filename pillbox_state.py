import json
import uuid
from datetime import date, datetime
import streamlit as st

SLOTS = {"Morning": ("🌅", "08:00"), "Noon": ("☀️", "12:00"), "Evening": ("🌇", "18:00"), "Bedtime": ("🌙", "22:00")}


def today():
    return date.today().isoformat()


def add_med(name, dose="", times=("Morning",), stock=30, per_dose=1, notes=""):
    st.session_state.pillbox.append({
        "id": uuid.uuid4().hex[:8], "name": name, "dose": dose, "times": list(times),
        "stock": int(stock), "per_dose": int(per_dose), "notes": notes,
    })


def remove_med(med_id):
    st.session_state.pillbox = [m for m in st.session_state.pillbox if m["id"] != med_id]


def doses_today():
    return [(m, t) for m in st.session_state.pillbox for t in m["times"]]


def is_taken(med_id, slot):
    return f"{med_id}|{slot}" in st.session_state.taken.get(today(), [])


def set_taken(med, slot, value):
    day = st.session_state.taken.setdefault(today(), [])
    key = f"{med['id']}|{slot}"
    if value and key not in day:
        day.append(key)
        med["stock"] = max(0, med["stock"] - med["per_dose"])
    elif not value and key in day:
        day.remove(key)
        med["stock"] += med["per_dose"]


def progress():
    doses = doses_today()
    done = sum(is_taken(m["id"], t) for m, t in doses)
    return done, len(doses)


def days_left(med):
    per_day = med["per_dose"] * max(1, len(med["times"]))
    return med["stock"] // per_day


def streak():
    # consecutive days (ending today or yesterday) where every dose was checked off
    n_doses = len(doses_today())
    if not n_doses:
        return 0
    days = sorted((d for d, v in st.session_state.taken.items() if len(v) >= n_doses), reverse=True)
    count, cursor = 0, date.today()
    for d in days:
        d = date.fromisoformat(d)
        if (cursor - d).days > 1:
            break
        count, cursor = count + 1, d
    return count


def to_ics():
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    start = date.today().strftime("%Y%m%d")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//PocketPill//EN"]
    for m in st.session_state.pillbox:
        for t in m["times"]:
            hhmm = SLOTS[t][1].replace(":", "")
            lines += [
                "BEGIN:VEVENT", f"UID:{m['id']}-{t}@pocketpill", f"DTSTAMP:{stamp}",
                f"DTSTART:{start}T{hhmm}00", "DURATION:PT15M", "RRULE:FREQ=DAILY",
                f"SUMMARY:💊 {m['name']} {m['dose']}".strip(),
                f"DESCRIPTION:{m['notes'] or 'PocketPill reminder'}",
                "BEGIN:VALARM", "TRIGGER:-PT0M", "ACTION:DISPLAY", "DESCRIPTION:Time for your meds!", "END:VALARM",
                "END:VEVENT",
            ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines)


def backup():
    return json.dumps({"pillbox": st.session_state.pillbox, "taken": st.session_state.taken}, indent=2)


def restore(raw):
    data = json.loads(raw)
    st.session_state.pillbox = data.get("pillbox", [])
    st.session_state.taken = data.get("taken", {})
