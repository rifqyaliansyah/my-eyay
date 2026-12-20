# Examples — the user-approved benchmark

These come from a demo the user reviewed and called exactly right. The examples are in Indonesian (the user's own language); the same principles apply in English. "Over" is the typical AI output to avoid; the other three are the levels.

## Table of contents
1. Form: "Add user"
2. Dashboard: "Orders"
3. Landing page: coffee roastery (with the four styles)

---

## 1. Form: "Add user"

**Over (avoid)**
- Title: "Formulir Tambah Pengguna Baru"
- Intro: "Silakan isi formulir di bawah ini dengan lengkap dan benar untuk menambahkan pengguna baru ke dalam sistem. Pastikan semua data sudah sesuai sebelum menekan tombol kirim."
- Nama lengkap — placeholder "Masukkan nama lengkap Anda", helper "Silakan masukkan nama lengkap Anda pada kolom ini."
- Email — helper "Masukkan alamat email yang valid dan aktif.", error "Terjadi kesalahan. Silakan coba lagi."
- Password — helper "Masukkan password yang kuat untuk keamanan akun Anda."
- Peran — helper "Pilih peran pengguna dari daftar pilihan yang tersedia."
- Button: "Submit"

Why it's bad: every helper restates its label, the intro tells the user to fill in a form they're looking at, the error doesn't say what's wrong, the button doesn't say what happens.

**Minimal**
- Title: "Tambah pengguna"
- Fields: Nama lengkap · Email · Nomor HP (placeholder `08xx-xxxx-xxxx`) · Password sementara · Peran · Tanggal mulai
- Error on email: "Format email salah"
- Buttons: "Tambah pengguna" · "Batal"

**Medium** — Minimal plus:
- Email error: "Format email salah, contoh: nama@kantor.com"
- Password helper: "Min. 8 karakter, ada angka."
- Peran helper: "Admin bisa menghapus data."
(Name, email, phone, date stay bare — nothing confusing there.)

**Rich** — Medium plus:
- Intro: "Pengguna baru akan menerima email undangan untuk login."
- Nama lengkap: "Sesuai KTP, dipakai di slip gaji."
- Email: "Undangan login dikirim ke alamat ini."
- Nomor HP: "Untuk kode verifikasi lewat SMS."
- Password: "Min. 8 karakter, ada angka. Bisa diganti setelah login."
- Peran: "Admin: semua akses. Staf: tambah dan ubah data. Tamu: hanya melihat."
- Tanggal mulai: "Akun aktif mulai tanggal ini."

Note that even Rich helpers say *why* or *what happens*, never *what to type*.

---

## 2. Dashboard: "Orders"

**Over (avoid)**
- Title: "Selamat Datang di Dashboard Pesanan!"
- Intro: "Halaman ini digunakan untuk melihat, memantau, dan mengelola seluruh data pesanan Anda dengan mudah dan efisien."
- Card "Total pesanan 1.284" — "Menunjukkan jumlah keseluruhan pesanan yang masuk ke sistem."
- Under the table: "Tabel di atas menampilkan daftar pesanan terbaru Anda."
- Button: "Lihat Selengkapnya Di Sini"

**Minimal**
- Title: "Pesanan"
- Cards: Total pesanan 1.284 · Perlu dikirim 37 · Dibatalkan 12
- Table, then button "Semua pesanan"

**Medium** — cards add a line with new information:
- "+8% dari bulan lalu" · "5 lewat 2 hari" (highlighted) · "−3 dari bulan lalu"

**Rich**
- Subtitle: "30 hari terakhir · diperbarui 5 menit lalu"
- Cards: "+8% dari bulan lalu (1.189)" · "5 lewat 2 hari, kirim hari ini" · "−3 dari bulan lalu, paling sering karena stok habis"
- Under the table: "3 dari 1.284 pesanan terbaru"

---

## 3. Landing page: coffee roastery "Sangrai" (fictional)

**Over (avoid)**
- Headline: "Solusi Kopi Terbaik untuk Kebutuhan Anda"
- Sub: "Tingkatkan pengalaman ngopi Anda ke level berikutnya dengan produk kopi premium berkualitas tinggi yang dirancang khusus untuk Anda."
- Features: "Kualitas Terbaik" / "Pengiriman Cepat" / "Harga Terjangkau", each with a generic sentence
- Section: "Mengapa Memilih Kami?" + "Kami berkomitmen untuk memberikan pengalaman terbaik…"
- CTA: "Mulai Sekarang"

Why it's bad: nothing here is specific to this business; it could be any shop.

**Levels** (shown in the Professional style)
- Minimal: headline "Biji kopi sangrai, dikirim di hari yang sama" + CTA "Lihat katalog"; features as titles only: "Langsung dari petani" · "Sangrai sesuai pesanan" · "Kirim hari yang sama".
- Medium: + sub "Disangrai di Bandung setiap pagi. Pengiriman ke seluruh Indonesia."; features get one line ("Pesanan sebelum 14.00 dikirim hari itu.").
- Rich: + paragraph "Kami bekerja langsung dengan petani di Garut, Toraja, dan Gayo. Setiap pesanan disangrai setelah Anda membayar…"; + a different-structure section: big number "40" with "petani mitra di Garut, Toraja, dan Gayo".

**Styles** (same facts)
| Style | Headline | Sub | CTA |
|---|---|---|---|
| Professional & formal | Biji kopi sangrai, dikirim di hari yang sama | Disangrai di Bandung setiap pagi. Pengiriman ke seluruh Indonesia. | Lihat katalog |
| Casual & friendly | Kopinya baru disangrai tadi pagi | Dari Bandung, sampai ke rumahmu. | Pilih kopimu |
| Persuasive / sales | Rasakan beda kopi umur 2 hari | Disangrai setelah Anda pesan. Gratis ongkir di atas Rp150.000. | Pesan sekarang |
| Short & punchy | Kopi segar. Sangrai hari ini. | Garut · Toraja · Gayo | Belanja |
