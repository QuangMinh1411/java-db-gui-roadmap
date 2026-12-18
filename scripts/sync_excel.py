import json
import re
from datetime import datetime, timedelta
from pathlib import Path
import openpyxl

ROOT = Path(__file__).resolve().parent.parent
EXCEL_PATH = ROOT / "data" / "Lo_Trinh_Java_Database_GUI_6_Thang-v5.xlsx"
JSON_OUT = ROOT / "src" / "data" / "roadmap.json"
DOCS_DIR = ROOT / "src" / "content" / "docs"


def clean_str(val):
    return "" if val is None else str(val).strip()


def to_int(val, default=0):
    try:
        return int(float(val)) if val not in (None, "") else default
    except (ValueError, TypeError):
        return default


def to_float(val, default=0.0):
    try:
        return float(val) if val not in (None, "") else default
    except (ValueError, TypeError):
        return default


def esc_mdx(text):
    """Thoát ký tự <, >, {, } ngoài inline code `...` để tránh lỗi build MDX."""
    if not text:
        return ""
    parts = re.split(r"(`[^`]*`)", str(text))
    out = []
    for p in parts:
        if len(p) >= 2 and p.startswith("`") and p.endswith("`"):
            out.append(p)
        else:
            p = p.replace("{", "\\{").replace("}", "\\}")
            p = p.replace("<", "&lt;").replace(">", "&gt;")
            out.append(p)
    return "".join(out)


def esc_table_cell(text):
    return esc_mdx(text).replace("\n", " ").replace("|", "\\|")


def fmt_date_vn(iso_str):
    if not iso_str:
        return ""
    y, m, d = iso_str.split("-")
    return f"{d}/{m}/{y}"


def parse_urls(text):
    if not text:
        return []
    out, pending = [], ""
    for ln in [x.strip() for x in str(text).splitlines() if x.strip()]:
        m = re.search(r"(https?://\S+)", ln)
        if m:
            url = m.group(1).rstrip(".,;)")
            lbl = re.sub(r"^\d+\.\s*", "", ln[: m.start()].strip(" :-–—\t")).strip()
            out.append({"label": lbl or pending or url, "url": url})
            pending = ""
        else:
            pending = re.sub(r"^\d+\.\s*", "", ln).strip(" :-–—\t")
    return out


def parse_date_from_formula(val, formula, start_date):
    if isinstance(val, datetime):
        return val.date().isoformat()
    m = re.search(r"\$C\$5(?:\s*\+\s*(\d+))?", str(formula or ""))
    if m:
        offset = int(m.group(1)) if m.group(1) else 0
        return (start_date + timedelta(days=offset)).date().isoformat()
    return ""


def parse_hours_from_formula(val, formula, weekday_h, weekend_h):
    if isinstance(val, (int, float)):
        return float(val)
    f = str(formula or "")
    if "$C$6" in f:
        return weekday_h
    if "$C$7" in f:
        return weekend_h
    return 0.0


def bullet_lines(text):
    lines = []
    for raw in str(text or "").splitlines():
        s = raw.strip()
        if not s:
            continue
        s = re.sub(r"^[•\-]\s*", "", s)
        lines.append(f"- {esc_mdx(s)}")
    return "\n".join(lines) if lines else "- *(Đang cập nhật)*"


def main():
    if not EXCEL_PATH.exists():
        raise FileNotFoundError(f"Không tìm thấy file Excel tại: {EXCEL_PATH}")

    wb_f = openpyxl.load_workbook(EXCEL_PATH, data_only=False)
    wb_v = openpyxl.load_workbook(EXCEL_PATH, data_only=True)

    # 1. Config từ Dashboard_Tracker
    ws_dash = wb_v["Dashboard_Tracker"]
    raw_start = ws_dash["C5"].value
    start_date = raw_start if isinstance(raw_start, datetime) else datetime(2027, 1, 4)
    weekday_h = to_float(ws_dash["C6"].value, 2.0)
    weekend_h = to_float(ws_dash["C7"].value, 2.0)

    # 2. Ke_Hoach_Hang_Ngay (dòng 5..148)
    ws_kh_v = wb_v["Ke_Hoach_Hang_Ngay"]
    ws_kh_f = wb_f["Ke_Hoach_Hang_Ngay"]
    sessions = []
    for r in range(5, ws_kh_v.max_row + 1):
        sid = clean_str(ws_kh_v.cell(r, 1).value)
        if not re.match(r"^M\d+-W\d+-D\d+$", sid):
            continue
        q_lbl = clean_str(ws_kh_v.cell(r, 2).value)
        m_lbl = clean_str(ws_kh_v.cell(r, 3).value)
        w_lbl = clean_str(ws_kh_v.cell(r, 4).value)
        q_num = int(re.search(r"\d+", q_lbl).group())
        m_num = int(re.search(r"\d+", m_lbl).group())
        w_num = int(re.search(r"\d+", w_lbl).group())
        d_num = int(re.search(r"D(\d+)$", sid).group(1))
        sessions.append({
            "id": sid,
            "quarter": f"Q{q_num}",
            "quarterLabel": q_lbl,
            "month": f"M{m_num}",
            "monthLabel": m_lbl,
            "week": f"W{w_num:02d}",
            "weekLabel": w_lbl,
            "dayNum": d_num,
            "dayLabel": clean_str(ws_kh_v.cell(r, 5).value),
            "plannedDate": parse_date_from_formula(ws_kh_v.cell(r, 6).value, ws_kh_f.cell(r, 6).value, start_date),
            "plannedHours": parse_hours_from_formula(ws_kh_v.cell(r, 7).value, ws_kh_f.cell(r, 7).value, weekday_h, weekend_h),
            "topic": clean_str(ws_kh_v.cell(r, 9).value),
            "booksText": clean_str(ws_kh_v.cell(r, 10).value),
            "bookLinks": parse_urls(ws_kh_v.cell(r, 11).value),
            "exercisesText": clean_str(ws_kh_v.cell(r, 12).value),
            "exerciseCount": to_int(ws_kh_v.cell(r, 13).value, 2),
            "outcome": clean_str(ws_kh_v.cell(r, 15).value),
            "statusDefault": clean_str(ws_kh_v.cell(r, 16).value) or "Chưa học",
            "href": f"roadmap/q{q_num}/m{m_num}/tuan-{w_num:02d}/#buoi-{d_num}",
        })

    week_dates = {}
    for s in sessions:
        if s["plannedDate"]:
            week_dates.setdefault(s["week"], []).append(s["plannedDate"])
    week_range = {w: (min(ds), max(ds)) for w, ds in week_dates.items()}

    # 3. Lo_Trinh_24_Tuan (dòng 5..28)
    ws_lt = wb_v["Lo_Trinh_24_Tuan"]
    weeks = []
    for r in range(5, ws_lt.max_row + 1):
        w_lbl = clean_str(ws_lt.cell(r, 1).value)
        if not w_lbl.startswith("Tuần"):
            continue
        w_num = int(re.search(r"\d+", w_lbl).group())
        w_key = f"W{w_num:02d}"
        q_lbl = clean_str(ws_lt.cell(r, 2).value)
        m_lbl = clean_str(ws_lt.cell(r, 3).value)
        q_num = int(re.search(r"\d+", q_lbl).group())
        m_num = int(re.search(r"\d+", m_lbl).group())
        s_date, e_date = week_range.get(w_key, ("", ""))
        weeks.append({
            "id": w_key,
            "weekNum": w_num,
            "weekLabel": w_lbl,
            "quarter": f"Q{q_num}",
            "quarterLabel": q_lbl,
            "month": f"M{m_num}",
            "monthLabel": m_lbl,
            "startDate": s_date,
            "endDate": e_date,
            "theme": clean_str(ws_lt.cell(r, 6).value),
            "dbFocus": clean_str(ws_lt.cell(r, 7).value),
            "guiFocus": clean_str(ws_lt.cell(r, 8).value),
            "booksText": clean_str(ws_lt.cell(r, 9).value),
            "bookLinks": parse_urls(ws_lt.cell(r, 10).value),
            "exercisesText": clean_str(ws_lt.cell(r, 11).value),
            "milestone": clean_str(ws_lt.cell(r, 17).value),
            "plannedHours": round(sum(s["plannedHours"] for s in sessions if s["week"] == w_key), 1),
            "href": f"roadmap/q{q_num}/m{m_num}/tuan-{w_num:02d}/",
        })

    # 4. Bai_Tap_Tuan_120 (dòng 5..124)
    ws_bt = wb_v["Bai_Tap_Tuan_120"]
    weekly_exercises = []
    for r in range(5, ws_bt.max_row + 1):
        bid = clean_str(ws_bt.cell(r, 1).value)
        if not re.match(r"^W\d+-BT\d+$", bid):
            continue
        q_num = int(re.search(r"\d+", clean_str(ws_bt.cell(r, 2).value)).group())
        m_num = int(re.search(r"\d+", clean_str(ws_bt.cell(r, 3).value)).group())
        w_lbl = clean_str(ws_bt.cell(r, 4).value)
        w_num = int(re.search(r"\d+", w_lbl).group())
        weekly_exercises.append({
            "id": bid,
            "quarter": f"Q{q_num}",
            "month": f"M{m_num}",
            "week": f"W{w_num:02d}",
            "weekLabel": w_lbl,
            "category": clean_str(ws_bt.cell(r, 5).value),
            "content": clean_str(ws_bt.cell(r, 6).value),
            "difficulty": clean_str(ws_bt.cell(r, 7).value),
            "criteria": clean_str(ws_bt.cell(r, 8).value),
            "statusDefault": clean_str(ws_bt.cell(r, 9).value) or "Chưa làm",
            "href": f"roadmap/q{q_num}/m{m_num}/tuan-{w_num:02d}/#bai-tap-tuan",
        })

    # 5. Du_An_Thang_Quy_CuoiKhoa (dòng 5..13)
    ws_da_v = wb_v["Du_An_Thang_Quy_CuoiKhoa"]
    ws_da_f = wb_f["Du_An_Thang_Quy_CuoiKhoa"]
    projects = []
    for r in range(5, ws_da_v.max_row + 1):
        pid = clean_str(ws_da_v.cell(r, 1).value)
        if not pid or pid == "TỔNG CỘNG":
            continue
        q_lbl = clean_str(ws_da_v.cell(r, 3).value)
        q_num = int(re.search(r"\d+", q_lbl).group())
        dl_formula = str(ws_da_f.cell(r, 5).value or "")
        deadline = ""
        m_dl = re.search(r"Lo_Trinh_24_Tuan!E(\d+)", dl_formula)
        if m_dl:
            w_idx = int(m_dl.group(1)) - 4
            deadline = week_range.get(f"W{w_idx:02d}", ("", ""))[1]
        timing = clean_str(ws_da_v.cell(r, 4).value)
        m_month = re.search(r"Tháng\s*(\d+)", timing)
        level = "capstone" if pid.startswith("CAP") else ("quarter" if pid.startswith("QP") else "month")
        projects.append({
            "id": pid,
            "level": level,
            "levelLabel": clean_str(ws_da_v.cell(r, 2).value),
            "quarter": f"Q{q_num}",
            "quarterLabel": q_lbl,
            "month": f"M{m_month.group(1)}" if m_month else "",
            "timing": timing,
            "deadline": deadline,
            "name": clean_str(ws_da_v.cell(r, 6).value),
            "techStack": clean_str(ws_da_v.cell(r, 7).value),
            "dbRequirements": clean_str(ws_da_v.cell(r, 8).value),
            "guiRequirements": clean_str(ws_da_v.cell(r, 9).value),
            "rubric": clean_str(ws_da_v.cell(r, 10).value),
            "suggestedHours": to_float(ws_da_v.cell(r, 11).value, 0.0),
            "statusDefault": clean_str(ws_da_v.cell(r, 14).value) or "Chưa bắt đầu",
            "href": f"projects/#{pid.lower()}",
        })

    # 6. Tai_Lieu_20_Sach (dòng 5..24)
    ws_b = wb_v["Tai_Lieu_20_Sach"]
    books = []
    for r in range(5, ws_b.max_row + 1):
        idx = ws_b.cell(r, 1).value
        if not isinstance(idx, (int, float)):
            continue
        q_num = int(re.search(r"\d+", clean_str(ws_b.cell(r, 2).value)).group())
        m_lbl = clean_str(ws_b.cell(r, 3).value)
        m_num = int(re.search(r"\d+", m_lbl).group())
        books.append({
            "id": f"BOOK-{int(idx):02d}",
            "index": int(idx),
            "quarter": f"Q{q_num}",
            "month": f"M{m_num}",
            "monthLabel": m_lbl,
            "title": clean_str(ws_b.cell(r, 4).value),
            "author": clean_str(ws_b.cell(r, 5).value),
            "publisher": clean_str(ws_b.cell(r, 6).value),
            "topic": clean_str(ws_b.cell(r, 7).value),
            "chapters": clean_str(ws_b.cell(r, 8).value),
            "weeksApplied": clean_str(ws_b.cell(r, 9).value),
            "url": clean_str(ws_b.cell(r, 12).value),
            "statusDefault": clean_str(ws_b.cell(r, 10).value) or "Chưa đọc",
        })

    # 7. 22 tiêu chí năng lực từ Tracker_Quy (dòng 27..48, cột K = 11)
    ws_tq = wb_v["Tracker_Quy"]
    competencies = []
    for r in range(27, 49):
        cid = clean_str(ws_tq.cell(r, 1).value)
        if not cid:
            continue
        q_num = int(re.search(r"\d+", clean_str(ws_tq.cell(r, 2).value)).group())
        competencies.append({
            "id": cid,
            "quarter": f"Q{q_num}",
            "quarterLabel": clean_str(ws_tq.cell(r, 2).value),
            "group": clean_str(ws_tq.cell(r, 3).value),
            "criterion": clean_str(ws_tq.cell(r, 4).value),
            "levelDefault": clean_str(ws_tq.cell(r, 11).value) or "Chưa đạt",
        })

    # Xuất JSON gọn cho Tracker (giữ nguyên toàn bộ ID ổn định)
    total_session_h = round(sum(s["plannedHours"] for s in sessions), 1)
    total_proj_h = round(sum(p["suggestedHours"] for p in projects), 1)
    total_bt_day = sum(s["exerciseCount"] for s in sessions)
    total_bt_all = total_bt_day + len(weekly_exercises)
    last_week_key = weeks[-1]["id"] if weeks else "W24"
    payload = {
        "meta": {
            "startDate": start_date.date().isoformat(),
            "endDate": week_range.get(last_week_key, ("", ""))[1],
            "weekdayHours": weekday_h,
            "weekendHours": weekend_h,
            "totalSessionHours": total_session_h,
            "totalProjectHours": total_proj_h,
            "totalHours": round(total_session_h + total_proj_h, 1),
        },
        "weeks": [
            {
                "id": w["id"],
                "weekLabel": w["weekLabel"],
                "quarter": w["quarter"],
                "month": w["month"],
                "startDate": w["startDate"],
                "endDate": w["endDate"],
                "theme": w["theme"],
                "plannedHours": w["plannedHours"],
                "milestone": w["milestone"],
                "href": w["href"],
            }
            for w in weeks
        ],
        "sessions": [
            {
                "id": s["id"],
                "quarter": s["quarter"],
                "month": s["month"],
                "week": s["week"],
                "weekLabel": s["weekLabel"],
                "dayLabel": s["dayLabel"],
                "plannedDate": s["plannedDate"],
                "plannedHours": s["plannedHours"],
                "topic": s["topic"],
                "exerciseCount": s["exerciseCount"],
                "outcome": s["outcome"],
                "href": s["href"],
            }
            for s in sessions
        ],
        "weeklyExercises": [
            {
                "id": b["id"],
                "quarter": b["quarter"],
                "month": b["month"],
                "week": b["week"],
                "category": b["category"],
                "difficulty": b["difficulty"],
                "content": b["content"],
                "href": b["href"],
            }
            for b in weekly_exercises
        ],
        "projects": [
            {
                "id": p["id"],
                "level": p["level"],
                "levelLabel": p["levelLabel"],
                "quarter": p["quarter"],
                "month": p["month"],
                "timing": p["timing"],
                "deadline": p["deadline"],
                "name": p["name"],
                "suggestedHours": p["suggestedHours"],
                "href": p["href"],
            }
            for p in projects
        ],
        "books": [
            {
                "id": b["id"],
                "index": b["index"],
                "quarter": b["quarter"],
                "month": b["month"],
                "title": b["title"],
                "author": b["author"],
                "weeksApplied": b["weeksApplied"],
                "url": b["url"],
            }
            for b in books
        ],
        "competencies": competencies,
    }
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Sinh 24 trang tuần MDX (dùng <div id="..." class="rt-anchor"></div> thay vì {#id} để tương thích 100% MDX)
    for w in weeks:
        q_slug = w["quarter"].lower()
        m_slug = w["month"].lower()
        out_path = DOCS_DIR / "roadmap" / q_slug / m_slug / f"tuan-{w['weekNum']:02d}.mdx"
        out_path.parent.mkdir(parents=True, exist_ok=True)

        w_sessions = [s for s in sessions if s["week"] == w["id"]]
        w_exs = [e for e in weekly_exercises if e["week"] == w["id"]]
        links_md = "\n".join(
            f"- [{esc_mdx(lk['label'])}]({lk['url']})" for lk in w["bookLinks"]
        )

        sessions_md = []
        for s in w_sessions:
            s_links = "\n".join(
                f"  - [{esc_mdx(lk['label'])}]({lk['url']})" for lk in s["bookLinks"]
            )
            sessions_md.append(
                f"<div id=\"buoi-{s['dayNum']}\" class=\"rt-anchor\"></div>\n\n"
                f"### Buổi {s['dayNum']}: {esc_mdx(s['dayLabel'])} — {fmt_date_vn(s['plannedDate'])} ({s['plannedHours']:g}h)\n\n"
                f"**Mã buổi:** `{s['id']}` · **Chủ đề:** {esc_mdx(s['topic'])}\n\n"
                f"**Sách &amp; mục cụ thể:**\n{bullet_lines(s['booksText'])}\n\n"
                + (f"**Liên kết chính thức:**\n{s_links}\n\n" if s_links else "")
                + f"**{s['exerciseCount']} Bài tập áp dụng:**\n{bullet_lines(s['exercisesText'])}\n\n"
                f"**Đầu ra cần đạt:** {esc_mdx(s['outcome'])}\n"
            )

        ex_rows = "\n".join(
            f"| `{e['id']}` | {esc_table_cell(e['category'])} | {esc_table_cell(e['difficulty'])} | "
            f"{esc_table_cell(e['content'])} | {esc_table_cell(e['criteria'])} |"
            for e in w_exs
        )

        mdx = f"""---
title: {json.dumps(f"{w['weekLabel']} — {w['theme']}", ensure_ascii=False)}
description: {json.dumps(f"{w['quarterLabel']} • {w['monthLabel']} ({fmt_date_vn(w['startDate'])} – {fmt_date_vn(w['endDate'])})", ensure_ascii=False)}
sidebar:
  label: {json.dumps(w['weekLabel'], ensure_ascii=False)}
  order: {w['weekNum']}
tableOfContents:
  minHeadingLevel: 2
  maxHeadingLevel: 3
---

import {{ Badge, Card, LinkButton }} from '@astrojs/starlight/components';

<Badge text={json.dumps(w['quarterLabel'], ensure_ascii=False)} variant="note" />{' '}
<Badge text={json.dumps(w['monthLabel'], ensure_ascii=False)} variant="tip" />{' '}
<Badge text={json.dumps(f"{w['plannedHours']:g} giờ KH", ensure_ascii=False)} variant="caution" />

<Card title="Mốc đầu ra tuần" icon="approve-check">
  **Thời gian:** {fmt_date_vn(w['startDate'])} – {fmt_date_vn(w['endDate'])}

  **Trọng tâm Database:** {esc_mdx(w['dbFocus'])}

  **Trọng tâm Java GUI:** {esc_mdx(w['guiFocus'])}

  **Đầu ra:** {esc_mdx(w['milestone'])}
</Card>

<LinkButton href="../../../../tracker/" variant="secondary" icon="open-book">Cập nhật tiến độ tuần này trong Tracker</LinkButton>

## Tài liệu tham khảo trọng tâm tuần

{bullet_lines(w['booksText'])}

{links_md}

### 2 Bài tập trọng tâm tuần

{bullet_lines(w['exercisesText'])}

## Kế hoạch chi tiết 6 buổi học

{chr(10).join(sessions_md)}

<div id="bai-tap-tuan" class="rt-anchor"></div>

## 5 Bài tập thực hành tuần

| Mã BT | Mảng kiến thức | Độ khó | Nội dung | Tiêu chí đạt |
| :--- | :--- | :--- | :--- | :--- |
{ex_rows}
"""
        out_path.write_text(mdx, encoding="utf-8")

    # Sinh trang projects.mdx (9 dự án)
    proj_sections = []
    for p in projects:
        proj_sections.append(
            f"<div id=\"{p['id'].lower()}\" class=\"rt-anchor\"></div>\n\n"
            f"## {p['id']} — {esc_mdx(p['name'])}\n\n"
            f"- **Cấp độ:** {esc_mdx(p['levelLabel'])} · **Quý:** {esc_mdx(p['quarterLabel'])} · **Thời điểm:** {esc_mdx(p['timing'])}\n"
            f"- **Deadline dự kiến:** {fmt_date_vn(p['deadline'])} · **Giờ gợi ý:** {p['suggestedHours']:g}h\n"
            f"- **Tech Stack:** {esc_mdx(p['techStack'])}\n\n"
            f"### Yêu cầu chức năng &amp; Database\n{bullet_lines(p['dbRequirements'])}\n\n"
            f"### Yêu cầu giao diện GUI &amp; Kiến trúc\n{bullet_lines(p['guiRequirements'])}\n\n"
            f"### Tiêu chí nghiệm thu (Rubric)\n{bullet_lines(p['rubric'])}\n"
        )
    (DOCS_DIR / "projects.mdx").write_text(
        f"""---
title: Hệ thống {len(projects)} Dự án thực hành
description: 6 Mini Project tháng, 2 Milestone Project quý và 1 Đồ án cuối khóa Desktop ERP.
tableOfContents:
  minHeadingLevel: 2
  maxHeadingLevel: 2
---

Tổng quỹ thời gian dự án gợi ý: **{total_proj_h:g} giờ**. Cập nhật trạng thái từng dự án tại trang [Tracker](../tracker/).

{chr(10).join(proj_sections)}
""",
        encoding="utf-8",
    )

    # Sinh trang books.mdx (20 sách)
    book_rows = "\n".join(
        f"| {b['index']} | {esc_table_cell(b['quarter'])} / {esc_table_cell(b['monthLabel'])} | [{esc_table_cell(b['title'])}]({b['url']}) | "
        f"{esc_table_cell(b['author'])} | {esc_table_cell(b['topic'])} | {esc_table_cell(b['chapters'])} | {esc_table_cell(b['weeksApplied'])} |"
        for b in books
    )
    (DOCS_DIR / "books.mdx").write_text(
        f"""---
title: Danh mục {len(books)} sách tham khảo
description: Tài liệu chuẩn theo lộ trình 6 tháng Java Database + Java GUI.
tableOfContents: false
---

Đánh dấu tiến độ đọc từng cuốn tại tab **Dự án &amp; Sách** trong [Tracker](../tracker/).

| STT | Giai đoạn | Tên sách | Tác giả | Mảng trọng tâm | Chương trọng tâm | Áp dụng |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
{book_rows}
""",
        encoding="utf-8",
    )

    # Sinh trang chủ index.mdx
    tagline_str = (
        f"{fmt_date_vn(payload['meta']['startDate'])} – {fmt_date_vn(payload['meta']['endDate'])} • "
        f"{total_session_h:g}h buổi học + {total_proj_h:g}h dự án • "
        f"{len(sessions)} buổi • {total_bt_all} BT • {len(projects)} dự án • {len(books)} sách"
    )
    (DOCS_DIR / "index.mdx").write_text(
        f"""---
title: Lộ trình Java Database + Java GUI (6 Tháng)
description: Kế hoạch học tập {len(weeks)} tuần, {len(sessions)} buổi, {total_bt_all} bài tập, {len(projects)} dự án và {len(books)} sách tham khảo.
template: splash
hero:
  tagline: {json.dumps(tagline_str, ensure_ascii=False)}
  actions:
    - text: Mở Tracker 4 cấp
      link: ./tracker/
      icon: right-arrow
    - text: Bắt đầu Tuần 01
      link: ./roadmap/q1/m1/tuan-01/
      icon: open-book
      variant: minimal
---

import {{ Card, CardGrid }} from '@astrojs/starlight/components';

<CardGrid stagger>
  <Card title="Quý 1 — Nền tảng (Tuần 01–12)" icon="document">
    OOP/Records/Collections, ERD 3NF, SQL nâng cao, Swing + JDBC + DAO/MVC, JavaFX 21+ FXML/CSS &amp; dự án **QP-01**.
  </Card>
  <Card title="Quý 2 — Production Desktop ERP (Tuần 13–24)" icon="rocket">
    Concurrency/Task, HikariCP, Flyway, MVVM, JPA/Hibernate, Spring Boot Non-Web, Testcontainers, VisualVM, `jpackage` &amp; **CAP-01**.
  </Card>
  <Card title="Tracker đồng bộ Excel" icon="approve-check">
    Chấm tiến độ Ngày / Tuần / Tháng / Quý theo đúng trọng số Excel, cộng thêm **{len(competencies)} tiêu chí năng lực** và sao lưu JSON.
  </Card>
  <Card title="Portfolio thực chiến" icon="github">
    6 Mini Project tháng, 2 Milestone quý, 1 Đồ án cuối khóa Desktop ERP kèm rubric nghiệm thu rõ ràng.
  </Card>
</CardGrid>
""",
        encoding="utf-8",
    )

    print(
        f"OK! Đã xuất {len(sessions)} buổi, {len(weeks)} tuần, "
        f"{len(weekly_exercises)} BT tuần, {len(projects)} dự án, "
        f"{len(books)} sách, {len(competencies)} tiêu chí -> {JSON_OUT}"
    )


if __name__ == "__main__":
    main()
