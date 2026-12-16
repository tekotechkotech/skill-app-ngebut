# Database (gejala -> perbaikan -> risiko)
- Jumlah query naik seiring jumlah baris (N+1) -> eager load / join / batching -> join besar bisa boros memori
- Query lambat -> cek slow query log dan EXPLAIN, baru tambah index -> memperlambat write; bisa mengunci tabel saat dibuat
- Data terlalu lebar -> select kolom yang dipakai -> akses kolom yang tidak diambil bisa error/kosong
- Koneksi sering dibuka -> connection pooling -> pool terlalu besar membebani DB
- Offset besar lambat -> cursor/keyset pagination -> tidak bisa lompat ke halaman tertentu
