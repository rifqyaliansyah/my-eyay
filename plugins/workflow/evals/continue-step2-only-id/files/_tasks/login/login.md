# Fitur login
Status: approved

## Goal
Admin toko bisa masuk dengan email dan password sebelum membuka dashboard.

## Scope
- In: halaman login, endpoint login, proteksi dashboard, logout, batas percobaan login
- Out: daftar akun baru, lupa password, login Google

## Decisions
- Tanpa database: akun disimpan di data/users.json, password di-hash dengan bcryptjs
- Session: cookie httpOnly bernama `session`, ditandatangani dengan cookie-parser memakai env SESSION_SECRET
- Front-end memakai fetch dari public/login.js, tanpa framework

## Steps
### Step 1 — Halaman login
- What: public/login.html, public/login.js (belum submit), route GET /login
- Done when: /login menampilkan form email + password
### Step 2 — Endpoint login
- What: POST /api/login yang cek data/users.json, set cookie session; script seed akun tes; login.js kirim form dan redirect ke /dashboard; tampilkan pesan error
- Done when: akun tes bisa masuk dan diarahkan ke /dashboard; password salah memunculkan pesan error
### Step 3 — Proteksi dashboard
- What: middleware yang mengarahkan ke /login kalau belum ada session
- Done when: buka /dashboard tanpa login → diarahkan ke /login
### Step 4 — Logout & batas percobaan
- What: tombol keluar di dashboard; kunci 5 menit setelah 5 kali gagal
- Done when: keluar menghapus session; 5 kali salah → pesan "Coba lagi dalam 5 menit"
