# Step 1 — Halaman login: DONE

## What changed
- public/login.html (new): form email + password, elemen #login-error untuk pesan error
- public/login.js (new): mencegah submit, belum mengirim ke server
- server.js (changed): route GET /login

## Key decisions
- Pesan error ditampilkan di elemen #login-error (atribut hidden dilepas saat ada error)
- Styling memakai public/style.css yang sudah ada, tanpa CSS baru

## Tests that passed
1. `npm start`, buka http://localhost:3000/login → form tampil
2. Klik Masuk tanpa isi → browser menolak karena field wajib

## Notes for next steps
- Tombol Masuk belum mengirim data (step 2)
- cookie-parser dan bcryptjs sudah ada di package.json tapi belum dipakai
