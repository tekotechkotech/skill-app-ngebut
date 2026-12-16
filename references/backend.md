# Backend (gejala -> perbaikan -> risiko)
- Belum tahu lambat di mana -> trace/APM atau log durasi per tahap -> jangan log data sensitif
- TTFB tinggi (PHP/Laravel) -> OPcache, cache config dan route -> cache ulang tiap deploy
- Response besar -> paginasi/cursor, kompresi -> cek klien yang bergantung pada data penuh
- Request dobel / berurutan -> dedupe, jalankan paralel -> satu gagal bisa menggagalkan semua
- API eksternal lambat -> timeout + fallback -> jangan menebak harga/ongkir yang ditagihkan
- Tugas berat di request -> queue -> wajib retry, log, notifikasi gagal, job idempoten
- Data sering dibaca -> cache/Redis dengan TTL dan invalidasi -> data basi; key harus dipisah per user/tenant
- Latensi jaringan -> server dekat user dan dekat DB -> biaya, downtime, aturan data
- Satu server penuh -> scale up dulu, baru load balancer -> session dan file upload harus terbagi
