# Changelog

Seluruh perubahan penting pada proyek Robot Kia didokumentasikan dalam file ini.

## [0.1.0]

### Added

- Struktur monorepo untuk pengembangan sistem robotika.
- Implementasi PID Controller menggunakan Python 3.
- Validasi sampling time.
- Pembatasan keluaran PID (output saturation).
- Fitur anti-windup dengan conditional integration.
- Tujuh unit test awal untuk PID Controller.
- Tiga unit test tambahan untuk validasi NaN, infinity, dan negative infinity.
- Pipeline Continuous Integration menggunakan GitHub Actions.

### Fixed

- Memperbaiki validasi sampling time berdasarkan hasil code review.
- Menambahkan fungsi `math.isfinite()` untuk menolak nilai NaN dan infinity.

### Documentation

- Dokumentasi struktur repositori.
- Dokumentasi penggunaan PID Controller.
- Dokumentasi unit testing dan Continuous Integration.
- Dokumentasi code review.
- Release notes versi v0.1.0.