from django.contrib import admin
from django.http import HttpResponse
from django.urls import path

admin.site.site_header = 'AutoRemind — Servis Kendaraan Admin'
admin.site.site_title = 'AutoRemind Admin'
admin.site.index_title = 'Manajemen Servis Kendaraan'


def home(request):
    html = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AutoRemind — Sistem Jadwal & Pengingat Servis Kendaraan</title>
  <style>
    :root {
      --primary: #0f4c81;
      --primary-light: #1e6fb8;
      --accent: #0ea5e9;
      --bg: #f4f7fb;
      --card: #ffffff;
      --text: #1e293b;
      --muted: #64748b;
      --border: #e2e8f0;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }
    body { background: var(--bg); color: var(--text); line-height: 1.5; }
    header {
      background: linear-gradient(135deg, var(--primary), var(--primary-light));
      color: #fff;
      padding: 18px 32px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 2px 10px rgba(15, 76, 129, 0.15);
    }
    .brand { display: flex; align-items: center; gap: 12px; }
    .brand-badge {
      background: rgba(255,255,255,0.18);
      padding: 8px 12px;
      border-radius: 10px;
      font-weight: 700;
      letter-spacing: 0.5px;
    }
    .brand h1 { font-size: 1.25rem; font-weight: 700; }
    .brand p { font-size: 0.82rem; opacity: 0.85; }
    .nav-actions a {
      color: #fff;
      text-decoration: none;
      background: rgba(255,255,255,0.16);
      padding: 8px 16px;
      border-radius: 8px;
      font-size: 0.88rem;
      font-weight: 600;
      transition: 0.2s;
    }
    .nav-actions a:hover { background: rgba(255,255,255,0.28); }
    .container { max-width: 1120px; margin: 28px auto; padding: 0 20px; }
    .stats {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }
    .stat-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
    }
    .stat-label { font-size: 0.82rem; color: var(--muted); font-weight: 600; text-transform: uppercase; letter-spacing: 0.4px; }
    .stat-value { font-size: 1.75rem; font-weight: 700; color: var(--primary); margin-top: 6px; }
    .stat-sub { font-size: 0.8rem; color: var(--muted); margin-top: 4px; }
    .grid-main { display: grid; grid-template-columns: 2fr 1fr; gap: 22px; }
    @media (max-width: 860px) { .grid-main { grid-template-columns: 1fr; } }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
    .card-header h2 { font-size: 1.08rem; color: var(--primary); }
    .pill-live {
      font-size: 0.76rem;
      background: #dcfce7;
      color: #166534;
      padding: 4px 10px;
      border-radius: 999px;
      font-weight: 600;
    }
    table { width: 100%; border-collapse: collapse; font-size: 0.9rem; }
    th {
      text-align: left;
      padding: 11px 10px;
      background: #f8fafc;
      color: var(--muted);
      font-size: 0.78rem;
      text-transform: uppercase;
      border-bottom: 1px solid var(--border);
    }
    td { padding: 13px 10px; border-bottom: 1px solid var(--border); vertical-align: middle; }
    tr:last-child td { border-bottom: none; }
    .badge {
      display: inline-block;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.76rem;
      font-weight: 600;
    }
    .badge-urgent { background: #fee2e2; color: #b91c1c; }
    .badge-soon { background: #fef3c7; color: #b45309; }
    .badge-safe { background: #e0f2fe; color: #0369a1; }
    .form-group { margin-bottom: 13px; }
    .form-group label { display: block; font-size: 0.84rem; font-weight: 600; margin-bottom: 5px; color: var(--text); }
    .form-group input, .form-group select {
      width: 100%;
      padding: 9px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 0.9rem;
      background: #fff;
    }
    .form-group input:focus, .form-group select:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.15);
    }
    .btn {
      width: 100%;
      padding: 10px 14px;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 8px;
      font-weight: 600;
      font-size: 0.92rem;
      cursor: pointer;
      transition: 0.2s;
    }
    .btn:hover { background: var(--primary-light); }
    .btn-sm {
      padding: 5px 10px;
      font-size: 0.78rem;
      background: #eff6ff;
      color: var(--primary);
      border: 1px solid #bfdbfe;
      border-radius: 6px;
      cursor: pointer;
      font-weight: 600;
    }
    .btn-sm:hover { background: #dbeafe; }
    .toast {
      margin-top: 12px;
      padding: 10px 12px;
      border-radius: 8px;
      background: #ecfdf5;
      color: #065f46;
      font-size: 0.84rem;
      display: none;
      border: 1px solid #a7f3d0;
    }
    footer { text-align: center; color: var(--muted); font-size: 0.8rem; margin: 28px 0 18px; }
  </style>
</head>
<body>
  <header>
    <div class="brand">
      <div class="brand-badge">AR</div>
      <div>
        <h1>AutoRemind Servis Kendaraan</h1>
        <p>Sistem Monitoring Jadwal Perawatan &amp; Notifikasi Berkala</p>
      </div>
    </div>
    <div class="nav-actions">
      <a href="/admin/">Panel Admin Django</a>
    </div>
  </header>

  <main class="container">
    <section class="stats">
      <div class="stat-card">
        <div class="stat-label">Total Armada Terdaftar</div>
        <div class="stat-value" id="statTotal">4</div>
        <div class="stat-sub">Motor &amp; Mobil Operasional</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Jatuh Tempo &le; 7 Hari</div>
        <div class="stat-value" id="statUrgent" style="color:#b91c1c;">1</div>
        <div class="stat-sub">Siap dikirim pengingat Celery</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Servis Mendatang</div>
        <div class="stat-value" id="statSoon" style="color:#b45309;">2</div>
        <div class="stat-sub">Dalam 30 hari ke depan</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Status Worker &amp; Broker</div>
        <div class="stat-value" style="font-size:1.25rem;color:#15803d;">Aktif / Siap</div>
        <div class="stat-sub">PostgreSQL + Redis Queue</div>
      </div>
    </section>

    <section class="grid-main">
      <div class="card">
        <div class="card-header">
          <h2>Daftar Jadwal Pengingat Servis</h2>
          <span class="pill-live">Auto-Reminder Aktif</span>
        </div>
        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr>
                <th>Kendaraan &amp; Plat</th>
                <th>Jenis Servis</th>
                <th>KM / Tanggal Target</th>
                <th>Status</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody id="scheduleBody">
              <tr>
                <td><strong>Honda Vario 160</strong><br><small style="color:#64748b;">D 4821 ABC</small></td>
                <td>Ganti Oli Mesin &amp; Gardan</td>
                <td>12.000 km<br><small style="color:#64748b;">05 Des 2026</small></td>
                <td><span class="badge badge-urgent">3 Hari Lagi</span></td>
                <td><button class="btn-sm" onclick="kirimPengingat('D 4821 ABC')">Kirim Notif</button></td>
              </tr>
              <tr>
                <td><strong>Toyota Avanza Veloz</strong><br><small style="color:#64748b;">D 1904 KLM</small></td>
                <td>Servis Berkala 40.000 km</td>
                <td>40.000 km<br><small style="color:#64748b;">18 Des 2026</small></td>
                <td><span class="badge badge-soon">16 Hari Lagi</span></td>
                <td><button class="btn-sm" onclick="kirimPengingat('D 1904 KLM')">Kirim Notif</button></td>
              </tr>
              <tr>
                <td><strong>Yamaha NMAX 155</strong><br><small style="color:#64748b;">D 6112 XYZ</small></td>
                <td>Cek CVT &amp; Kampas Rem</td>
                <td>18.500 km<br><small style="color:#64748b;">27 Des 2026</small></td>
                <td><span class="badge badge-soon">25 Hari Lagi</span></td>
                <td><button class="btn-sm" onclick="kirimPengingat('D 6112 XYZ')">Kirim Notif</button></td>
              </tr>
              <tr>
                <td><strong>Daihatsu Gran Max</strong><br><small style="color:#64748b;">D 8730 PQR</small></td>
                <td>Spooring, Balancing &amp; Filter</td>
                <td>55.000 km<br><small style="color:#64748b;">14 Jan 2027</small></td>
                <td><span class="badge badge-safe">Terjadwal</span></td>
                <td><button class="btn-sm" onclick="kirimPengingat('D 8730 PQR')">Kirim Notif</button></td>
              </tr>
            </tbody>
          </table>
        </div>
        <div id="notifBanner" class="toast"></div>
      </div>

      <div class="card">
        <div class="card-header">
          <h2>Tambah Pengingat Baru</h2>
        </div>
        <form onsubmit="tambahJadwal(event)">
          <div class="form-group">
            <label>Nama Kendaraan</label>
            <input type="text" id="namaKendaraan" placeholder="Contoh: Honda Beat Street" required />
          </div>
          <div class="form-group">
            <label>Nomor Polisi</label>
            <input type="text" id="platNomor" placeholder="Contoh: D 2345 BDG" required />
          </div>
          <div class="form-group">
            <label>Jenis Perawatan</label>
            <select id="jenisServis">
              <option>Ganti Oli &amp; Tune Up</option>
              <option>Servis Berkala Kelipatan 10.000 km</option>
              <option>Pengecekan Rem &amp; Ban</option>
              <option>Ganti Aki / Kelistrikan</option>
            </select>
          </div>
          <div class="form-group">
            <label>Tanggal Target Servis</label>
            <input type="date" id="tanggalServis" required />
          </div>
          <button type="submit" class="btn">+ Simpan Jadwal Pengingat</button>
        </form>
        <div id="formToast" class="toast"></div>
      </div>
    </section>
  </main>

  <footer>
    AutoRemind Servis Kendaraan &bull; Deployed on Coolify (Django + PostgreSQL + Redis + Celery)
  </footer>

  <script>
    function kirimPengingat(plat) {
      const banner = document.getElementById('notifBanner');
      banner.style.display = 'block';
      banner.textContent = 'Pengingat servis untuk kendaraan ' + plat + ' berhasil dimasukkan ke antrean notifikasi!';
    }

    function tambahJadwal(e) {
      e.preventDefault();
      const nama = document.getElementById('namaKendaraan').value;
      const plat = document.getElementById('platNomor').value.toUpperCase();
      const jenis = document.getElementById('jenisServis').value;
      const tgl = document.getElementById('tanggalServis').value;

      const tbody = document.getElementById('scheduleBody');
      const row = document.createElement('tr');
      row.innerHTML = `
        <td><strong>${nama}</strong><br><small style="color:#64748b;">${plat}</small></td>
        <td>${jenis}</td>
        <td>Target Baru<br><small style="color:#64748b;">${tgl}</small></td>
        <td><span class="badge badge-safe">Terjadwal</span></td>
        <td><button class="btn-sm" onclick="kirimPengingat('${plat}')">Kirim Notif</button></td>
      `;
      tbody.prepend(row);

      const totalEl = document.getElementById('statTotal');
      totalEl.textContent = parseInt(totalEl.textContent, 10) + 1;

      const toast = document.getElementById('formToast');
      toast.style.display = 'block';
      toast.textContent = 'Jadwal servis ' + nama + ' (' + plat + ') berhasil ditambahkan!';
      e.target.reset();
    }
  </script>
</body>
</html>"""
    return HttpResponse(html)


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]
