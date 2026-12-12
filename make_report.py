import sqlite3, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, Preformatted, KeepTogether, ListFlowable, ListItem
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

out = r"D:\dokument v\semester 5\tugas akhir jee\Laporan_UAS_Cloud_Computing_Alvianita_Nurahma_43050240003.pdf"
doc = SimpleDocTemplate(out, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='C', alignment=TA_CENTER, fontSize=12, leading=16, spaceAfter=6))
styles.add(ParagraphStyle(name='CT', alignment=TA_CENTER, fontSize=16, leading=22, spaceAfter=6, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='CS', alignment=TA_CENTER, fontSize=12, leading=16, spaceAfter=4))
styles.add(ParagraphStyle(name='J', alignment=TA_JUSTIFY, fontSize=10.5, leading=14, spaceAfter=6))
styles.add(ParagraphStyle(name='Jb', alignment=TA_JUSTIFY, fontSize=10.5, leading=14, spaceAfter=6, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='H2c', fontSize=12, leading=16, spaceBefore=6, spaceAfter=4, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='H3c', fontSize=10.5, leading=14, spaceBefore=4, spaceAfter=2, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='Small', fontSize=9, leading=12, spaceAfter=4, alignment=TA_JUSTIFY))
styles.add(ParagraphStyle(name='CodeBlk', fontName='Courier', fontSize=7.2, leading=9, spaceAfter=4, leftIndent=6, backColor=colors.HexColor('#f5f5f5')))
styles.add(ParagraphStyle(name='Cap', alignment=TA_CENTER, fontSize=9, leading=12, spaceAfter=8, textColor=colors.HexColor('#444444'), italic=True))

story = []
# COVER
story.append(Spacer(1, 3.2*cm))
story.append(Paragraph("LAPORAN TUGAS UJIAN AKHIR SEMESTER (UAS)", styles['CT']))
story.append(Paragraph("Mata Kuliah: Cloud Computing", styles['CS']))
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph("<b>Portofolio Pribadi Berbasis Docker<br/>(Web + Form Kontak + MariaDB dalam Satu Image)</b>", ParagraphStyle('sub', alignment=TA_CENTER, fontSize=12, leading=16, spaceAfter=6)))
story.append(Spacer(1, 2.2*cm))
# logo/line
story.append(Table([['']], colWidths=[10*cm], style=TableStyle([('LINEABOVE',(0,0),(-1,-1),1,colors.HexColor('#8B3A3A'))])))
story.append(Spacer(1, 0.6*cm))
for label,val in [("Nama","Alvianita Nurahma"),("NIM","43050240003"),("Program Studi","S1 Teknologi Informasi"),("Mata Kuliah","Cloud Computing"),("Tahun","2026")]:
    story.append(Paragraph(f"<b>{label}</b> : {val}", ParagraphStyle('id', alignment=TA_CENTER, fontSize=11, leading=16, spaceAfter=2)))
story.append(Spacer(1, 2.5*cm))
story.append(Paragraph("UIN Sunan Ampel Surabaya", styles['C']))
story.append(PageBreak())

# 1. Deskripsi
story.append(Paragraph("1. Deskripsi Singkat", styles['H2c']))
story.append(Paragraph(
"Proyek ini merupakan halaman web portofolio pribadi bernama <b>Floria Portfolio</b> milik Alvianita Nurahma. "
"Portofolio menampilkan informasi pribadi, karya/proyek, keahlian, pengalaman, serta menyediakan <b>form kontak</b> "
"agar pengunjung dapat mengirim pesan. Tampilan dibuat responsif dengan HTML, CSS, dan JavaScript.", styles['J']))
story.append(Paragraph(
"Fitur kontak terhubung ke <i>backend</i> PHP (<font name='Courier'>api/contact.php</font>) yang menerima data JSON (nama, email, pesan), "
"melakukan validasi, lalu menyimpannya ke database <b>MariaDB</b> pada tabel <font name='Courier'>contacts</font>. "
"Seluruh komponen (file web statis, Apache+PHP, MariaDB, dan skema database) dikemas dalam <b>satu Docker image</b> sehingga bersifat <i>zero-config</i>.", styles['J']))
story.append(Paragraph("<b>Alur image Docker:</b>", styles['H3c']))
alur = [
"1. <b>Build image</b>: Dockerfile memakai base <font name='Courier'>php:8.2-apache</font>, menginstal MariaDB + ekstensi <font name='Courier'>mysqli</font>.",
"2. <b>Inisialisasi DB saat build</b>: <font name='Courier'>init.sql</font> disalin lalu dieksekusi (membuat database <font name='Courier'>portfolio_db</font>, tabel <font name='Courier'>contacts</font>, dan user DB) sehingga skema sudah tertanam di image.",
"3. <b>Salin aplikasi</b>: seluruh isi folder <font name='Courier'>portofolio_v/</font> disalin ke <font name='Courier'>/var/www/html/</font>.",
"4. <b>Run container</b>: <font name='Courier'>docker-entrypoint.sh</font> menyalakan MariaDB (socket lokal), memastikan skema ada (idempoten), lalu menjalankan Apache (<font name='Courier'>apache2-foreground</font>).",
"5. <b>Akses</b>: pengguna membuka <font name='Courier'>http://localhost:8080</font>; form kontak mengirim POST ke <font name='Courier'>/api/contact.php</font> dan data masuk ke MariaDB di dalam container yang sama.",
]
for a in alur:
    story.append(Paragraph(a, ParagraphStyle('al', fontSize=10, leading=13, spaceAfter=2, leftIndent=10)))
story.append(Spacer(1,0.2*cm))

# 2. Implementasi
story.append(Paragraph("2. Implementasi & Hasil", styles['H2c']))
story.append(Paragraph("<b>2.1 Ringkasan Implementasi</b>", styles['H3c']))
story.append(Paragraph(
"<b>Aplikasi web:</b> HTML/CSS/JS statis (folder <font name='Courier'>portofolio_v/</font>) dengan form kontak (nama, email, pesan) yang dikirim via <font name='Courier'>fetch()</font> ke <font name='Courier'>api/contact.php</font>. "
"<b>Backend:</b> PHP + ekstensi mysqli, menerima JSON POST, validasi input, insert ke tabel <font name='Courier'>contacts</font>. "
"<b>Database:</b> MariaDB embedded, database <font name='Courier'>portfolio_db</font>, user <font name='Courier'>portfolio_user</font>. "
"<b>Docker:</b> satu image berisi web+PHP+MariaDB, dijalankan tanpa konfigurasi tambahan.", styles['J']))

def codeblock(title, code, maxlines=60):
    lines = code.split('\n')
    if len(lines) > maxlines:
        code = '\n'.join(lines[:maxlines]) + '\n... (dipotong)'
    # escape
    code = code.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    story.append(Paragraph(f"<b>{title}</b>", styles['H3c']))
    story.append(Preformatted(code, styles['CodeBlk']))

dockerfile = r"""FROM php:8.2-apache
RUN apt-get update \
    && apt-get install -y --no-install-recommends mariadb-server mariadb-client \
    && rm -rf /var/lib/apt/lists/* \
    && docker-php-ext-install mysqli
# Inisialisasi MariaDB dan bake schema ke dalam image (embedded DB)
COPY init.sql /docker-entrypoint-initdb.d/init.sql
RUN mkdir -p /run/mysqld /var/lib/mysql \
    && chown -R mysql:mysql /run/mysqld /var/lib/mysql \
    && mariadb-install-db --user=mysql --datadir=/var/lib/mysql > /dev/null \
    && if command -v mariadbd >/dev/null 2>&1; then DBBIN=mariadbd; else DBBIN=mysqld; fi \
    && $DBBIN --user=mysql --datadir=/var/lib/mysql --socket=/run/mysqld/mysqld.sock --bind-address=127.0.0.1 & \
       pid="$!"; \
       for i in $(seq 1 30); do \
         if command -v mariadb-admin >/dev/null 2>&1; then mariadb-admin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break; \
         else mysqladmin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break; fi; \
         sleep 1; \
       done; \
       if command -v mariadb >/dev/null 2>&1; then mariadb --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql; \
       else mysql --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql; fi; \
       if command -v mariadb-admin >/dev/null 2>&1; then mariadb-admin --socket=/run/mysqld/mysqld.sock shutdown; \
       else mysqladmin --socket=/run/mysqld/mysqld.sock shutdown; fi; \
       wait "$pid" || true
# Salin web app (portofolio + backend PHP)
COPY portofolio_v/ /var/www/html/
RUN chown -R www-data:www-data /var/www/html
COPY docker-entrypoint.sh /usr/local/bin/docker-entrypoint.sh
RUN sed -i 's/\r$//' /usr/local/bin/docker-entrypoint.sh \
    && chmod +x /usr/local/bin/docker-entrypoint.sh
EXPOSE 80
ENTRYPOINT ["docker-entrypoint.sh"]"""

init_sql = r"""CREATE DATABASE IF NOT EXISTS portfolio_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE portfolio_db;

CREATE TABLE IF NOT EXISTS contacts (
  id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) NOT NULL,
  message TEXT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'portfolio_user'@'127.0.0.1' IDENTIFIED BY 'portfolio_pass';
CREATE USER IF NOT EXISTS 'portfolio_user'@'localhost' IDENTIFIED BY 'portfolio_pass';
GRANT ALL PRIVILEGES ON portfolio_db.* TO 'portfolio_user'@'127.0.0.1';
GRANT ALL PRIVILEGES ON portfolio_db.* TO 'portfolio_user'@'localhost';
FLUSH PRIVILEGES;"""

entry = r"""#!/bin/bash
set -e
mkdir -p /run/mysqld
chown -R mysql:mysql /run/mysqld /var/lib/mysql

if command -v mariadbd >/dev/null 2>&1; then DBBIN=mariadbd; else DBBIN=mysqld; fi
$DBBIN --user=mysql --datadir=/var/lib/mysql --socket=/run/mysqld/mysqld.sock \
       --pid-file=/run/mysqld/mysqld.pid --bind-address=127.0.0.1 &
MYSQL_PID=$!

for i in $(seq 1 30); do
  if command -v mariadb-admin >/dev/null 2>&1; then
    mariadb-admin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break
  else
    mysqladmin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break
  fi
  sleep 1
done

# Pastikan skema ada (idempoten)
if command -v mariadb >/dev/null 2>&1; then
  mariadb --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql || true
else
  mysql --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql || true
fi

echo "MariaDB is ready. Starting Apache..."
exec apache2-foreground"""

php = r"""<?php
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') { http_response_code(204); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['ok' => false, 'error' => 'Method not allowed']); exit;
}
$input = json_decode(file_get_contents('php://input'), true);
if (!is_array($input)) { $input = $_POST; }
$name = trim((string)($input['name'] ?? ''));
$email = trim((string)($input['email'] ?? ''));
$message = trim((string)($input['message'] ?? ''));
if ($name === '' || $email === '' || $message === '') {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Semua field wajib diisi.']); exit;
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Format email tidak valid.']); exit;
}
$dbHost = getenv('DB_HOST') ?: '127.0.0.1';
$dbUser = getenv('DB_USER') ?: 'portfolio_user';
$dbPass = getenv('DB_PASS') ?: 'portfolio_pass';
$dbName = getenv('DB_NAME') ?: 'portfolio_db';
$conn = @new mysqli($dbHost, $dbUser, $dbPass, $dbName);
if ($conn->connect_error) {
    http_response_code(500);
    echo json_encode(['ok' => false, 'error' => 'Koneksi database gagal.']); exit;
}
$conn->set_charset('utf8mb4');
$stmt = $conn->prepare('INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)');
$stmt->bind_param('sss', $name, $email, $message);
$ok = $stmt->execute();
$stmt->close(); $conn->close();
if (!$ok) { http_response_code(500); echo json_encode(['ok'=>false,'error'=>'Gagal menyimpan pesan.']); exit; }
echo json_encode(['ok' => true, 'message' => 'Pesan berhasil dikirim.']);"""

jsfetch = r"""// Potongan pengiriman form (js/main.js)
fetch('api/contact.php', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ name: name, email: email, message: message })
})
  .then(function (res) { return res.json().then(function (data) { return { ok: res.ok, data: data }; }); })
  .then(function (result) {
    if (result.ok && result.data && result.data.ok) {
      status.textContent = result.data.message || 'Pesan berhasil dikirim.';
      form.reset();
    } else {
      status.textContent = (result.data && result.data.error) || 'Gagal mengirim pesan.';
    }
  });"""

codeblock("2.2 Dockerfile (kemasan satu image: web + MariaDB + skema)", dockerfile, 80)
story.append(Paragraph("<i>Penjelasan:</i> Base image <font name='Courier'>php:8.2-apache</font> dipakai agar Apache+PHP siap pakai. MariaDB diinstal lalu diinisialisasi saat build; <font name='Courier'>init.sql</font> dieksekusi sehingga database/tabel/user sudah tertanam (embedded). File portofolio disalin ke <font name='Courier'>/var/www/html</font>. Entrypoint di-set ke skrip startup agar MariaDB dan Apache otomatis jalan saat container dijalankan (zero-config).", styles['Small']))

codeblock("2.3 init.sql (skema database)", init_sql, 40)
story.append(Paragraph("<i>Penjelasan:</i> Membuat database <font name='Courier'>portfolio_db</font> dan tabel <font name='Courier'>contacts</font> (id, name, email, message, created_at). User <font name='Courier'>portfolio_user</font> diberi hak akses pada database tersebut. Perintah bersifat idempoten (<font name='Courier'>IF NOT EXISTS</font>) sehingga aman dijalankan ulang.", styles['Small']))

codeblock("2.4 docker-entrypoint.sh (startup otomatis)", entry, 60)
story.append(Paragraph("<i>Penjelasan:</i> Saat container start, skrip menyalakan MariaDB di background, menunggu sampai siap (ping), menjalankan <font name='Courier'>init.sql</font> untuk memastikan skema ada, lalu menjalankan Apache di foreground. Dengan ini container langsung siap dipakai tanpa konfigurasi manual.", styles['Small']))

codeblock("2.5 api/contact.php (backend form kontak -> database)", php, 80)
story.append(Paragraph("<i>Penjelasan:</i> Endpoint menerima POST JSON, memvalidasi field dan format email, lalu konek ke MariaDB lokal (127.0.0.1) menggunakan kredensial bawaan image dan menyimpan data dengan prepared statement (<font name='Courier'>INSERT INTO contacts</font>). Respons dikembalikan dalam JSON.", styles['Small']))

codeblock("2.6 Potongan JavaScript pengiriman form", jsfetch, 40)
story.append(Paragraph("<i>Penjelasan:</i> Form kontak di front-end mengirim data ke <font name='Courier'>api/contact.php</font> memakai <font name='Courier'>fetch</font> (POST JSON) dan menampilkan status sukses/gagal ke pengguna.", styles['Small']))

story.append(Paragraph("<b>2.7 Pengujian Bersih (pull & run)</b>", styles['H3c']))
story.append(Paragraph(
 "Image diuji dari repositori publik pada lingkungan container baru: <font name='Courier'>docker pull alvianita/portofolio-alvianita:latest</font> dilanjutkan "
 "<font name='Courier'>docker run -d --name portfolio-clean -p 8081:80 alvianita/portofolio-alvianita:latest</font>. "
 "Hasil: halaman utama merespons <b>HTTP 200</b> dan pengiriman form kontak merespons <b>HTTP 200</b> dengan pesan <i>\"Pesan berhasil dikirim.\"</i> tanpa konfigurasi tambahan, "
 "membuktikan image berjalan <i>zero-config</i> (MariaDB otomatis aktif dan skema sudah tertanam).", styles['J']))

hasil_block = [Paragraph("<b>2.8 Hasil (Screenshot)</b>", styles['H3c'])]
img_path = r"D:\dokument v\semester 5\tugas akhir jee\screenshot-portofolio.png"
if os.path.exists(img_path):
    hasil_block.append(Image(img_path, width=14*cm, height=9.72*cm))
    hasil_block.append(Paragraph("Gambar 1. Tampilan portofolio berjalan di dalam container Docker (http://localhost:8080).", styles['Cap']))
story.append(KeepTogether(hasil_block))

img_proj = r"D:\dokument v\semester 5\tugas akhir jee\screenshot-projects.png"
if os.path.exists(img_proj):
    proj_block = [Image(img_proj, width=12*cm, height=12.63*cm)]
    proj_block.append(Paragraph("Gambar 2. Bagian \"Proyek Terpilih\" setelah perbaikan layout (grid dua baris penuh tanpa ruang kosong).", styles['Cap']))
    story.append(KeepTogether(proj_block))

# DB evidence screenshot
img_db = r"D:\dokument v\semester 5\tugas akhir jee\screenshot-database.png"
if os.path.exists(img_db):
    db_block = [Paragraph("<b>Bukti data kontak masuk ke database (hasil query):</b>", styles['H3c'])]
    db_block.append(Image(img_db, width=15*cm, height=3.8*cm))
    db_block.append(Paragraph("Gambar 3. Hasil query <font name='Courier'>SELECT</font> pada tabel <font name='Courier'>contacts</font> di MariaDB dalam container menunjukkan data dari form kontak tersimpan.", styles['Cap']))
    story.append(KeepTogether(db_block))

# 3. Instruksi
story.append(Paragraph("3. Instruksi Instalasi (Zero-Config)", styles['H2c']))
story.append(Paragraph("Alamat image Docker Hub:", styles['H3c']))
story.append(Paragraph("<font name='Courier'>https://hub.docker.com/r/alvianita/portofolio-alvianita</font>", styles['J']))
story.append(Paragraph("Perintah pull image:", styles['H3c']))
story.append(Preformatted("docker pull alvianita/portofolio-alvianita:latest", styles['CodeBlk']))
story.append(Paragraph("Perintah menjalankan container:", styles['H3c']))
story.append(Preformatted("docker run -d --name portfolio-web -p 8080:80 alvianita/portofolio-alvianita:latest", styles['CodeBlk']))
story.append(Paragraph("Setelah container berjalan, buka browser ke:", styles['H3c']))
story.append(Preformatted("http://localhost:8080", styles['CodeBlk']))
story.append(Paragraph(
"<i>Catatan:</i> Tidak diperlukan konfigurasi tambahan (tanpa env/volume/setup manual). Database MariaDB dan skema tabel sudah tertanam di dalam image dan otomatis aktif saat container dijalankan. "
"Untuk menghentikan/menghapus container uji: <font name='Courier'>docker rm -f portfolio-web</font>.", styles['Small']))

doc.build(story)
print('OK', out)

