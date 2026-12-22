const KEY_STORAGE = "dashboard_mahasiswa_123140168";
const URL_CUACA_ITERA =
  "https://api.open-meteo.com/v1/forecast?latitude=-5.36&longitude=105.31&current_weather=true";
const URL_KUTIPAN = "https://dummyjson.com/quotes/random";

const escapeHtml = (teks) =>
  String(teks)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");

const formatTanggal = (tanggalIso) => {
  if (!tanggalIso) {
    return "-";
  }
  const [tahun, bulan, hari] = tanggalIso.split("-").map(Number);
  const tanggal = new Date(tahun, bulan - 1, hari);
  return new Intl.DateTimeFormat("id-ID", {
    day: "numeric",
    month: "short",
    year: "numeric"
  }).format(tanggal);
};

const deskripsiCuaca = (kode) => {
  if (kode === 0) return "Cerah";
  if (kode >= 1 && kode <= 3) return "Cerah Berawan";
  if (kode === 45 || kode === 48) return "Berkabut";
  if (kode >= 51 && kode <= 57) return "Gerimis";
  if (kode >= 61 && kode <= 67) return "Hujan";
  if (kode >= 80 && kode <= 82) return "Hujan Lokal";
  if (kode >= 95) return "Hujan Petir";
  return "Berawan";
};

class TaskItem {
  constructor({ id, judul, mataKuliah, deadline, selesai = false }) {
    this.id = id;
    this.judul = judul;
    this.mataKuliah = mataKuliah;
    this.deadline = deadline;
    this.selesai = selesai;
  }

  toggleSelesai() {
    return new TaskItem({ ...this, selesai: !this.selesai });
  }
}

class DashboardApp {
  constructor() {
    this.daftarTugas = [];
    this.idEdit = null;

    this.elTanggal = document.getElementById("tanggal-hari-ini");
    this.elCuaca = document.getElementById("konten-cuaca");
    this.elKutipan = document.getElementById("konten-kutipan");
    this.btnRefreshCuaca = document.getElementById("btn-refresh-cuaca");
    this.btnRefreshKutipan = document.getElementById("btn-refresh-kutipan");

    this.formTugas = document.getElementById("form-tugas");
    this.elJudulForm = document.getElementById("judul-form");
    this.inputJudul = document.getElementById("judul-tugas");
    this.inputMatkul = document.getElementById("matkul-tugas");
    this.inputDeadline = document.getElementById("deadline-tugas");
    this.errorJudul = document.getElementById("error-judul");
    this.errorMatkul = document.getElementById("error-matkul");
    this.errorDeadline = document.getElementById("error-deadline");
    this.btnSubmit = document.getElementById("btn-submit-tugas");
    this.btnBatalEdit = document.getElementById("btn-batal-edit");

    this.elRingkasan = document.getElementById("ringkasan-tugas");
    this.elDaftarTugas = document.getElementById("daftar-tugas");
  }

  init() {
    this.elTanggal.textContent = new Intl.DateTimeFormat("id-ID", {
      weekday: "long",
      day: "numeric",
      month: "long",
      year: "numeric"
    }).format(new Date());

    this.daftarTugas = this.muatDariStorage();
    this.pasangEventListener();
    this.renderSemua();
    this.fetchCuaca();
    this.fetchKutipan();
  }

  pasangEventListener() {
    this.formTugas.addEventListener("submit", (event) => this.handleSubmit(event));
    this.btnBatalEdit.addEventListener("click", () => this.batalEdit());
    this.btnRefreshCuaca.addEventListener("click", () => this.fetchCuaca());
    this.btnRefreshKutipan.addEventListener("click", () => this.fetchKutipan());

    this.elDaftarTugas.addEventListener("click", (event) => {
      const tombol = event.target.closest("button[data-aksi]");
      if (!tombol) {
        return;
      }
      const { aksi, id } = tombol.dataset;
      const idTugas = Number(id);

      if (aksi === "toggle") this.toggleTugas(idTugas);
      if (aksi === "edit") this.mulaiEdit(idTugas);
      if (aksi === "hapus") this.hapusTugas(idTugas);
    });

    this.inputJudul.addEventListener("input", () => this.bersihkanError(this.inputJudul, this.errorJudul));
    this.inputMatkul.addEventListener("input", () => this.bersihkanError(this.inputMatkul, this.errorMatkul));
    this.inputDeadline.addEventListener("input", () => this.bersihkanError(this.inputDeadline, this.errorDeadline));
  }

  muatDariStorage() {
    try {
      const dataMentah = localStorage.getItem(KEY_STORAGE);
      if (!dataMentah) {
        return [];
      }
      const parsed = JSON.parse(dataMentah);
      if (!Array.isArray(parsed)) {
        return [];
      }
      return parsed.map((item) => new TaskItem(item));
    } catch (err) {
      return [];
    }
  }

  simpanKeStorage() {
    localStorage.setItem(KEY_STORAGE, JSON.stringify(this.daftarTugas));
  }

  tampilkanError(inputEl, errorEl, pesan) {
    inputEl.classList.add("input-error");
    errorEl.textContent = pesan;
  }

  bersihkanError(inputEl, errorEl) {
    inputEl.classList.remove("input-error");
    errorEl.textContent = "";
  }

  bersihkanSemuaError() {
    this.bersihkanError(this.inputJudul, this.errorJudul);
    this.bersihkanError(this.inputMatkul, this.errorMatkul);
    this.bersihkanError(this.inputDeadline, this.errorDeadline);
  }

  validasiForm(judul, mataKuliah, deadline) {
    let valid = true;

    if (judul.length < 3) {
      this.tampilkanError(this.inputJudul, this.errorJudul, "Judul tugas minimal 3 karakter.");
      valid = false;
    }
    if (mataKuliah.length < 2) {
      this.tampilkanError(this.inputMatkul, this.errorMatkul, "Mata kuliah atau kategori wajib diisi.");
      valid = false;
    }
    if (!deadline) {
      this.tampilkanError(this.inputDeadline, this.errorDeadline, "Deadline wajib dipilih.");
      valid = false;
    }

    return valid;
  }

  handleSubmit(event) {
    event.preventDefault();
    this.bersihkanSemuaError();

    const judul = this.inputJudul.value.trim();
    const mataKuliah = this.inputMatkul.value.trim();
    const deadline = this.inputDeadline.value;

    if (!this.validasiForm(judul, mataKuliah, deadline)) {
      return;
    }

    if (this.idEdit !== null) {
      this.daftarTugas = this.daftarTugas.map((item) =>
        item.id === this.idEdit
          ? new TaskItem({ ...item, judul, mataKuliah, deadline })
          : item
      );
      this.batalEdit();
    } else {
      const idBaru = this.daftarTugas.reduce((max, item) => (item.id > max ? item.id : max), 0) + 1;
      const tugasBaru = new TaskItem({ id: idBaru, judul, mataKuliah, deadline, selesai: false });
      this.daftarTugas = [...this.daftarTugas, tugasBaru];
      this.formTugas.reset();
    }

    this.simpanKeStorage();
    this.renderSemua();
  }

  mulaiEdit(id) {
    const target = this.daftarTugas.find((item) => item.id === id);
    if (!target) {
      return;
    }

    const { judul, mataKuliah, deadline } = target;
    this.idEdit = id;
    this.inputJudul.value = judul;
    this.inputMatkul.value = mataKuliah;
    this.inputDeadline.value = deadline;
    this.bersihkanSemuaError();

    this.elJudulForm.textContent = "Edit Tugas";
    this.btnSubmit.textContent = "Simpan Perubahan";
    this.btnBatalEdit.classList.remove("hidden");
    this.inputJudul.focus();
  }

  batalEdit() {
    this.idEdit = null;
    this.formTugas.reset();
    this.bersihkanSemuaError();
    this.elJudulForm.textContent = "Tambah Tugas";
    this.btnSubmit.textContent = "Tambah Tugas";
    this.btnBatalEdit.classList.add("hidden");
  }

  toggleTugas(id) {
    this.daftarTugas = this.daftarTugas.map((item) =>
      item.id === id ? item.toggleSelesai() : item
    );
    this.simpanKeStorage();
    this.renderSemua();
  }

  hapusTugas(id) {
    this.daftarTugas = this.daftarTugas.filter((item) => item.id !== id);
    if (this.idEdit === id) {
      this.batalEdit();
    }
    this.simpanKeStorage();
    this.renderSemua();
  }

  renderStatistik() {
    const total = this.daftarTugas.length;
    const jumlahSelesai = this.daftarTugas.filter((item) => item.selesai).length;
    const belumSelesai = total - jumlahSelesai;

    this.elRingkasan.innerHTML = `
      <span class="stat-chip">Total: ${total}</span>
      <span class="stat-chip stat-chip-pending">Belum: ${belumSelesai}</span>
      <span class="stat-chip stat-chip-done">Selesai: ${jumlahSelesai}</span>
    `;
  }

  renderDaftarTugas() {
    if (this.daftarTugas.length === 0) {
      this.elDaftarTugas.innerHTML = `
        <li class="empty-state">
          Belum ada tugas tersimpan. Tambahkan tugas atau jadwal kuliah lewat form di sebelah kiri.
        </li>
      `;
      return;
    }

    this.elDaftarTugas.innerHTML = this.daftarTugas
      .map((tugas) => {
        const { id, judul, mataKuliah, deadline, selesai } = tugas;
        const kelasItem = selesai ? "task-item task-selesai" : "task-item";
        const kelasBadge = selesai ? "status-badge badge-selesai" : "status-badge badge-aktif";
        const teksBadge = selesai ? "Selesai" : "Aktif";
        const teksToggle = selesai ? "Batal Selesai" : "Tandai Selesai";

        return `
          <li class="${kelasItem}">
            <div class="task-info">
              <div class="task-heading">
                <h3 class="task-title">${escapeHtml(judul)}</h3>
                <span class="${kelasBadge}">${teksBadge}</span>
              </div>
              <p class="task-meta">
                <span>Mata Kuliah: ${escapeHtml(mataKuliah)}</span>
                <span>Deadline: ${formatTanggal(deadline)}</span>
              </p>
            </div>
            <div class="task-actions">
              <button type="button" class="btn btn-sm btn-success" data-aksi="toggle" data-id="${id}">${teksToggle}</button>
              <button type="button" class="btn btn-sm btn-secondary" data-aksi="edit" data-id="${id}">Edit</button>
              <button type="button" class="btn btn-sm btn-danger" data-aksi="hapus" data-id="${id}">Hapus</button>
            </div>
          </li>
        `;
      })
      .join("");
  }

  renderSemua() {
    this.renderStatistik();
    this.renderDaftarTugas();
  }

  async fetchCuaca() {
    this.elCuaca.innerHTML = `<p class="loading-text">Memuat data cuaca ITERA...</p>`;

    try {
      const response = await fetch(URL_CUACA_ITERA);
      if (!response.ok) {
        throw new Error(`Status HTTP ${response.status}`);
      }
      const data = await response.json();
      const { current_weather: cuaca } = data;
      const { temperature, windspeed, weathercode, time } = cuaca;

      this.elCuaca.innerHTML = `
        <div class="weather-main">
          <span class="weather-temp">${temperature}&deg;C</span>
          <span class="weather-condition">${deskripsiCuaca(weathercode)}</span>
        </div>
        <p class="weather-meta">
          <span>Angin: ${windspeed} km/jam</span>
          <span>Koordinat: -5.36, 105.31 (ITERA)</span>
          <span>Update: ${escapeHtml(time.replace("T", " "))} GMT</span>
        </p>
      `;
    } catch (err) {
      this.elCuaca.innerHTML = `
        <div class="fallback-note">
          <p><strong>Data cuaca offline / gagal dimuat.</strong></p>
          <p>Lokasi kampus ITERA, Lampung Selatan (-5.36, 105.31). Periksa koneksi internet lalu tekan Muat Ulang.</p>
        </div>
      `;
    }
  }

  async fetchKutipan() {
    this.elKutipan.innerHTML = `<p class="loading-text">Memuat kutipan harian...</p>`;

    try {
      const response = await fetch(URL_KUTIPAN);
      if (!response.ok) {
        throw new Error(`Status HTTP ${response.status}`);
      }
      const data = await response.json();
      const { quote, author } = data;

      this.elKutipan.innerHTML = `
        <blockquote class="quote-text">"${escapeHtml(quote)}"</blockquote>
        <p class="quote-author">- ${escapeHtml(author)}</p>
      `;
    } catch (err) {
      this.elKutipan.innerHTML = `
        <div class="fallback-note">
          <p>"Belajar sedikit setiap hari lebih baik daripada menunda sampai malam sebelum deadline."</p>
          <p>- Kutipan cadangan (gagal terhubung ke server kutipan).</p>
        </div>
      `;
    }
  }
}

const app = new DashboardApp();
app.init();
