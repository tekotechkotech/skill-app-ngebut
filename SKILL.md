---
name: app-ngebut
description: Diagnosis dan perbaikan performa web, API, dan database. Gunakan saat user mengeluh app lemot, loading lama, LCP/INP/CLS atau PageSpeed jelek, API atau query lambat, atau minta audit performa.
---
# App Ngebut

Ukur, perbaiki maksimal 3 hal, ukur lagi, berhenti saat cukup cepat.

## Alur
1. **Kenali keluhan dan metriknya.**
   - Halaman web: LCP <= 2,5 dtk, INP <= 200 ms, CLS <= 0,1
   - API/DB: p95 dan jumlah query (target disepakati dengan user)
   - Mobile native: waktu buka dan frame yang tersendat
2. **Cari bukti.** Ukur sendiri jika bisa. Jika tidak, minta SATU pengukuran paling relevan.
   Masalah yang jelas di kode (gambar raksasa, N+1) boleh diperbaiki, tandai "dampak belum diukur".
3. **Pilih maks 3**, urut dari dampak dibanding usaha + risiko.
4. **Perbaiki**, lalu ukur ulang dengan alat dan kondisi sama (median 3x). Jika memburuk, rollback.
5. **Berhenti** jika target tercapai. Setelah 2 putaran belum tercapai, laporkan dan tanya user.

## Baca hanya yang sesuai bottleneck
- Tampilan, gambar, JS: `references/frontend.md`
- API, server, cache, queue: `references/backend.md`
- Query dan database: `references/database.md`

## Hemat token
- Jangan baca JSON Lighthouse mentah. Jalankan `python3 scripts/ringkas.py lh1.json lh2.json lh3.json`.
- Log: filter dulu (grep/tail), jangan dibaca utuh.
- Cari file lewat pencarian; lewati `node_modules`, `vendor`, hasil build.

## Larangan
- Mengarang angka atau klaim percepatan. Tidak ada data berarti "Belum diukur".
- Optimistic UI untuk transaksi uang.
- Menaruh data per-user di cache publik/CDN.
- Mengubah produksi (index, migrasi, config, load test) tanpa izin user dan backup.

## Laporan (hanya setelah ada perbaikan)
Bottleneck + bukti; perubahan (maks 3) + risikonya; sebelum vs sesudah; yang sengaja tidak diubah.
Sebelum itu, jawab singkat.
