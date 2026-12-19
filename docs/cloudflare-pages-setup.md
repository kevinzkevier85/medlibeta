# ตั้งเว็บที่ medlibeta.pages.dev (Cloudflare Pages · ฟรี)

เว็บเดิม `kevinzkevier85.github.io/medlibeta` ยังใช้ได้ตามเดิม อันนี้เป็นลิงก์ที่สอง ดึงจาก repo เดียวกัน
push เข้า `main` เมื่อไร Cloudflare ทำเว็บใหม่ให้เองภายใน 1–2 นาที

## 1. สร้างเว็บ
1. เข้า https://dash.cloudflare.com → **Workers & Pages** → **Create application**
2. หน้านี้เปิดมาที่ Workers เป็นค่าเริ่ม **อย่าสร้างที่นี่** (จะได้ `workers.dev` และ deploy ด้วย `wrangler`) → กดลิงก์ **"Looking to deploy Pages? Get started"** (หรือแท็บ **Pages**)
3. **Import an existing Git repository** → เลือก repo `kevinzkevier85/medlibeta` → **Begin setup**
4. ตั้งค่า:

| ช่อง | ใส่ |
|---|---|
| Project name | `medlibeta` (ได้ลิงก์ `medlibeta.pages.dev` · ถ้าชื่อถูกใช้แล้ว Cloudflare จะเติมตัวอักษรต่อท้าย) |
| Production branch | `main` |
| Framework preset | `None` |
| Build command | `mkdir dist && git archive HEAD \| tar -x -C dist && find dist -type f -size +25M -print -delete` |
| Build output directory | `dist` |

5. กด **Save and Deploy**

> Build command: เอาเฉพาะไฟล์ใน repo ไปใส่ `dist` (ไม่เอา `.git`) แล้วตัดไฟล์ที่เกิน 25 MB ออก เพราะ Cloudflare รับไฟล์ไม่เกิน 25 MiB (ไฟล์ใน repo ไม่ถูกลบ)
> PDF lecture ต้องอยู่บน Google Drive (`drive_file_id`) ห้ามใส่ไฟล์ PDF ลง repo

## 2. ให้ Worker ยอมเว็บใหม่ (ไม่ทำ = เปิด PDF จาก Drive ไม่ได้)
Worker `medlib-drive` → **Settings** → **Variables and Secrets** → แก้ `ALLOWED_ORIGINS` เติมท้ายด้วย
`,https://medlibeta.pages.dev` แล้ว **Deploy**

## 3. ทดสอบ
- เปิด https://medlibeta.pages.dev → เห็นหน้าแรก
- เปิด lecture ที่อยู่บน Drive 1 บท → PDF ขึ้น
- เปิด END › L1 → PDF ขึ้น (CC2v1, CC2v2 ยังไม่ขึ้นจนกว่าจะอัปไฟล์ขึ้น Drive)

## รู้ไว้
- ความคืบหน้า/ค่าที่ตั้งไว้เก็บแยกตามเว็บ เว็บใหม่เริ่มว่าง ย้ายได้ด้วย ส่งออก/นำเข้า ข้อมูลส่วนตัวในหน้าตั้งค่า
- branch อื่นที่ push ขึ้นไป Cloudflare ทำเว็บทดลองให้ด้วย (`<branch>.medlibeta.pages.dev`) แต่เว็บทดลองเปิด PDF จาก Drive ผ่าน Worker ไม่ได้ เพราะไม่อยู่ใน `ALLOWED_ORIGINS`
