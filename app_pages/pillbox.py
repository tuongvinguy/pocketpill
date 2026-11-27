import streamlit as st
from style import ribbon, label, lace
from i18n import tr
import pillbox_state as pb

ribbon(tr("My Pill Box"), "pink-d")

box = st.session_state.pillbox
done, total = pb.progress()

c1, c2, c3 = st.columns(3)
c1.metric(tr("doses today"), f"{done}/{total}" if total else "—")
c2.metric(tr("day streak"), f"{pb.streak()} 🔥")
low = [m for m in box if pb.days_left(m) <= 7]
c3.metric(tr("refills soon"), len(low))

left, right = st.columns([1.35, 1], gap="medium")

with left:
    with st.container(key="card_yellow_menu"):
        label(tr("Today's Menu"), "yellow")
        if not box:
            st.write(tr("Your pill box is empty! Add a medicine on the right, or from Lookup 💊"))
        else:
            st.progress(done / total if total else 0, text=f"{done} {tr('of')} {total} {tr('doses taken')}")
            for slot, (icon, clock) in pb.SLOTS.items():
                meds = [m for m in box if slot in m["times"]]
                if not meds:
                    continue
                st.markdown(f"**{icon} {tr(slot)}** · {clock}")
                for m in meds:
                    key = f"tk_{m['id']}_{slot}"
                    was = pb.is_taken(m["id"], slot)
                    now = st.checkbox(f"{m['name']} {m['dose']}".strip() + (f" · _{m['notes']}_" if m["notes"] else ""), value=was, key=key)
                    if now != was:
                        pb.set_taken(m, slot, now)
                        if now and pb.progress()[0] == total:
                            st.balloons()
                            st.toast(tr("All done for today! So proud of you ♡"), icon="🎉")
                        st.rerun()

    if low:
        with st.container(key="card_orange_refill"):
            label("⏰ " + tr("Refill reminders"), "orange")
            for m in low:
                d = pb.days_left(m)
                st.write(f"**{m['name']}**: {m['stock']} {tr('left')}, {tr('about')} {d} {tr('days')}")
                st.progress(min(1.0, d / 30))

with right:
    with st.container(key="card_pink_add"):
        label("➕ " + tr("Add a medicine"), "pink")
        with st.form("add_med", clear_on_submit=True, border=False):
            name = st.text_input(tr("Name"), placeholder="Vitamin D / Dolo 650")
            dose = st.text_input(tr("Dose"), placeholder="1 tablet")
            times = st.multiselect(tr("When"), list(pb.SLOTS), default=["Morning"],
                                   format_func=lambda s: f"{pb.SLOTS[s][0]} {tr(s)}")
            a, b = st.columns(2)
            stock = a.number_input(tr("Pills you have"), 0, 1000, 30)
            per = b.number_input(tr("Per dose"), 1, 10, 1)
            notes = st.text_input(tr("Notes"), placeholder=tr("with food"))
            if st.form_submit_button("💊 " + tr("Add"), type="primary", width="stretch") and name:
                pb.add_med(name, dose, times or ["Morning"], stock, per, notes)
                st.rerun()

    if box:
        with st.container(key="card_blue_manage"):
            label(tr("Manage"), "blue")
            for m in box:
                a, b = st.columns([4, 1], vertical_alignment="center")
                a.write(f"💊 **{m['name']}** · {', '.join(tr(t) for t in m['times'])} · {m['stock']} {tr('left')}")
                if b.button("🗑️", key=f"rm_{m['id']}", help=tr("remove")):
                    pb.remove_med(m["id"])
                    st.rerun()
                with a.popover(tr("refill"), width="content"):
                    add = st.number_input(tr("Add pills"), 1, 1000, 30, key=f"rf_{m['id']}")
                    if st.button(tr("Save"), key=f"rfb_{m['id']}"):
                        m["stock"] += add
                        st.rerun()

lace()
with st.container(key="card_green_export"):
    label("📅 " + tr("Reminders & backup"), "green")
    st.caption(tr("Add your doses to Google/Apple Calendar for phone notifications. Your pill box lives in this browser tab, so download a backup to keep it."))
    a, b, c = st.columns(3)
    a.download_button("📅 " + tr("Calendar reminders"), pb.to_ics(), "pocketpill.ics", "text/calendar", width="stretch", disabled=not box)
    b.download_button("💾 " + tr("Download backup"), pb.backup(), "pocketpill-backup.json", "application/json", width="stretch", disabled=not box)
    up = c.file_uploader(tr("Restore backup"), type="json", label_visibility="collapsed")
    if up and st.session_state.get("restored") != up.file_id:
        pb.restore(up.read())
        st.session_state.restored = up.file_id
        st.toast(tr("Pill box restored!"), icon="💾")
        st.rerun()
