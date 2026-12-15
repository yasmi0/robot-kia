# Robot Kia

![Version](https://img.shields.io/badge/version-v0.1.0-blue)
![Python](https://img.shields.io/badge/Python-3-yellow)
![CI](https://github.com/yasmi0/robot-kia/actions/workflows/robot-ci.yml/badge.svg)

## Deskripsi Proyek

Robot Kia merupakan proyek praktikum Version Control System (VCS) dan Continuous Integration/Continuous Delivery (CI/CD) untuk pengembangan sistem robotika.

Proyek ini menerapkan pengelolaan kode sumber menggunakan Git dan GitHub, struktur monorepo, pengembangan PID Controller dengan mekanisme anti-windup, kolaborasi melalui Pull Request dan code review, serta pengujian otomatis menggunakan GitHub Actions.

## Tujuan

- Menerapkan Git dan GitHub sebagai Version Control System.
- Membuat struktur monorepo untuk pengembangan sistem robotika.
- Mengembangkan PID Controller menggunakan Python.
- Mengimplementasikan anti-windup dengan metode conditional integration.
- Menerapkan Conventional Commits.
- Menerapkan branching, merging, dan Pull Request.
- Melakukan kolaborasi melalui code review.
- Melakukan pengujian otomatis menggunakan GitHub Actions.
- Menerapkan versioning dan release management.

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python 3 | Pengembangan PID Controller |
| Git | Pengelolaan versi kode sumber |
| GitHub | Remote repository dan kolaborasi |
| GitHub Actions | Continuous Integration |
| Unittest | Pengujian program Python |
| Markdown | Dokumentasi proyek |

## Struktur Repositori

```text
robot-kia/
├── .github/
│   └── workflows/
│       ├── .gitkeep
│       └── robot-ci.yml
├── docker/
│   └── .gitkeep
├── docs/
│   └── .gitkeep
├── firmware/
│   ├── .gitkeep
│   ├── __init__.py
│   └── pid.py
├── hardware/
│   └── .gitkeep
├── ros2_ws/
│   └── src/
│       ├── robot_control/
│       ├── robot_description/
│       ├── robot_navigation/
│       └── robot_perception/
├── tests/
│   └── test_pid.py
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
└── README.md
```

### Fungsi Direktori

| Direktori | Fungsi |
|---|---|
| `.github/workflows/` | Konfigurasi pipeline CI |
| `docker/` | Direktori persiapan konfigurasi container |
| `docs/` | Dokumentasi pengembangan |
| `firmware/` | Implementasi program PID Controller |
| `hardware/` | Direktori persiapan dokumentasi perangkat keras |
| `ros2_ws/src/` | Struktur awal workspace ROS 2 |
| `tests/` | Pengujian program |

File `.gitkeep` digunakan agar direktori yang masih kosong dapat dipertahankan dalam repositori Git.

## Fitur PID Controller

PID Controller diimplementasikan pada file `firmware/pid.py` dengan fitur berikut:

- Proportional control.
- Integral control.
- Derivative control.
- Output saturation.
- Anti-windup menggunakan conditional integration.
- Validasi sampling time (`dt`).
- Validasi NaN dan infinity.
- Pembaruan previous error pada setiap iterasi.

### Persamaan PID

Persamaan dasar PID Controller adalah:

$$
u(t)=K_p e(t)+K_i\int_0^t e(\tau)d\tau+K_d\frac{de(t)}{dt}
$$

Keterangan:

- `Kp`: proportional gain.
- `Ki`: integral gain.
- `Kd`: derivative gain.
- `e(t)`: selisih antara setpoint dan measurement.
- `u(t)`: keluaran PID Controller.

### Anti-Windup

Mekanisme anti-windup menggunakan metode conditional integration untuk mencegah akumulasi integral berlebihan ketika keluaran PID mengalami saturasi.

Kandidat integral dihitung tanpa mengubah nilai integral sebelumnya. Nilai integral hanya diperbarui apabila penambahannya tidak memperburuk kondisi saturasi.

### Validasi Sampling Time

Sampling time harus berupa bilangan berhingga dan lebih besar dari nol.

```python
if not math.isfinite(dt) or dt <= 0:
    raise ValueError(
        "dt must be finite and greater than zero"
    )
```

Validasi tersebut mencegah penggunaan nilai nol, negatif, NaN, infinity, dan negative infinity sebagai sampling time.

## Instalasi

### Persyaratan

- Git
- Python 3

Clone repositori:

```bash
git clone https://github.com/yasmi0/robot-kia.git
cd robot-kia
```

Program menggunakan standard library Python sehingga tidak membutuhkan instalasi library tambahan.

## Contoh Penggunaan

```python
from firmware.pid import PIDController

pid = PIDController(
    kp=1.0,
    ki=0.5,
    kd=0.1,
    output_min=-100.0,
    output_max=100.0
)

output = pid.update(
    setpoint=10.0,
    measurement=5.0,
    dt=0.1
)

print("PID Output:", output)
```

## Unit Testing

Pengujian dilakukan menggunakan modul `unittest` pada Python.

Pengujian mencakup:

- Proportional control.
- Integral control.
- Output saturation.
- Validasi sampling time.
- Anti-windup pada batas maksimum.
- Anti-windup pada batas minimum.
- Recovery from saturation.
- Validasi NaN.
- Validasi infinity.
- Validasi negative infinity.

Untuk menjalankan seluruh unit test:

```bash
python3 -m unittest discover -s tests -v
```

## Continuous Integration

Continuous Integration diimplementasikan menggunakan GitHub Actions melalui file:

```text
.github/workflows/robot-ci.yml
```

Pipeline menjalankan pemeriksaan sintaks Python dan unit testing secara otomatis sesuai konfigurasi workflow.

Alur Continuous Integration:

```mermaid
flowchart TD
    A[Perubahan Program] --> B[Git Commit]
    B --> C[Git Push]
    C --> D[GitHub Actions]
    D --> E[Pemeriksaan Sintaks]
    E --> F[Unit Testing]
    F --> G{Pengujian Berhasil?}
    G -->|Ya| H[CI Passed]
    G -->|Tidak| I[Perbaikan Program]
    I --> A
```

## Branching Strategy

| Branch | Fungsi |
|---|---|
| `main` | Branch utama proyek |
| `feature/anti-windup` | Pengembangan fitur anti-windup dan pengujian |

Pengembangan fitur dilakukan pada branch terpisah dan digabungkan ke branch utama melalui Pull Request.

## Conventional Commits

Proyek menggunakan format Conventional Commits agar riwayat perubahan dapat ditelusuri dengan mudah.

Riwayat Conventional Commits:

```text
chore: initialize robot monorepo structure
feat(fw): implement basic PID controller
fix(fw): validate PID sampling time
feat(fw): add PID output saturation
test(fw): add PID controller unit tests
feat(fw): implement conditional integration anti-windup
test(fw): add anti-windup and recovery tests
ci: add GitHub Actions PID testing workflow
docs: prepare release notes for v0.1.0
fix(fw): reject non-finite PID sampling time
test(fw): add NaN and infinity sampling time tests
```

## Code Review dan Kolaborasi

Pengembangan fitur anti-windup dilakukan melalui Pull Request #1 dengan melibatkan rekan sebagai reviewer.

Reviewer memberikan masukan mengenai validasi sampling time agar nilai NaN dan infinity tidak diterima oleh PID Controller.

Tindak lanjut yang dilakukan:

- Menambahkan fungsi `math.isfinite()` pada validasi sampling time.
- Menambahkan tiga unit test untuk NaN, infinity, dan negative infinity.
- Menjalankan kembali pengujian melalui GitHub Actions.
- Mendokumentasikan tanggapan terhadap masukan reviewer.
- Menggabungkan perubahan ke branch `main`.

## Versioning dan Release

Proyek menggunakan Semantic Versioning dengan format:

```text
MAJOR.MINOR.PATCH
```

Rilis awal proyek menggunakan versi `v0.1.0`.

Informasi rilis dan riwayat perubahan dapat dilihat melalui:

- [Changelog](CHANGELOG.md)
- [GitHub Releases](https://github.com/yasmi0/robot-kia/releases)
- [Pull Request #1](https://github.com/yasmi0/robot-kia/pull/1)

## Status Praktikum

- [x] Instalasi dan konfigurasi Git
- [x] Pembuatan repositori monorepo
- [x] Konfigurasi `.gitignore` dan `.gitattributes`
- [x] Implementasi PID Controller
- [x] Minimal lima Conventional Commits
- [x] Implementasi anti-windup
- [x] Pull Request dan code review
- [x] Perbaikan berdasarkan review
- [x] Unit testing
- [x] Continuous Integration
- [x] Merge Pull Request
- [x] Tag v0.1.0 dan release notes

## Pengembang

**GitHub:** [yasmi0](https://github.com/yasmi0)

Proyek ini dikembangkan untuk memenuhi tugas praktikum Version Control System dan CI/CD dalam pengembangan sistem robotika.