const KEY_STORAGE = "kasir_keranjang_123140168";
const BATAS_DISKON = 50000;
const PERSEN_DISKON = 0.1;
const KODE_PROMO_VALID = "HEMAT10";

const formatterRupiah = new Intl.NumberFormat("id-ID", {
  style: "currency",
  currency: "IDR",
  minimumFractionDigits: 0,
  maximumFractionDigits: 0
});

const formBarang = document.getElementById("form-barang");
const inputNama = document.getElementById("nama-barang");
const inputHarga = document.getElementById("harga-barang");
const inputQty = document.getElementById("qty-barang");
const errorNama = document.getElementById("error-nama");
const errorHarga = document.getElementById("error-harga");
const errorQty = document.getElementById("error-qty");

const inputPromo = document.getElementById("kode-promo");
const infoPromo = document.getElementById("info-promo");
const elTotalBelanja = document.getElementById("total-belanja");
const elLabelDiskon = document.getElementById("label-diskon");
const elNominalDiskon = document.getElementById("nominal-diskon");
const elTotalAkhir = document.getElementById("total-akhir");

const inputUangBayar = document.getElementById("uang-bayar");
const elNilaiKembalian = document.getElementById("nilai-kembalian");
const elStatusBayar = document.getElementById("status-bayar");
const btnReset = document.getElementById("btn-reset");

const tbodyKeranjang = document.getElementById("tbody-keranjang");
const elJumlahItem = document.getElementById("jumlah-item");

let daftarBarang = [];

function formatRupiah(angka) {
  return formatterRupiah.format(angka);
}

function simpanKeStorage() {
  localStorage.setItem(KEY_STORAGE, JSON.stringify(daftarBarang));
}

function muatDariStorage() {
  try {
    const dataMentah = localStorage.getItem(KEY_STORAGE);
    if (!dataMentah) {
      return [];
    }

    const parsed = JSON.parse(dataMentah);
    if (!Array.isArray(parsed)) {
      return [];
    }

    return parsed.filter(
      (item) =>
        item &&
        typeof item.id === "number" &&
        typeof item.nama === "string" &&
        typeof item.harga === "number" &&
        typeof item.qty === "number"
    );
  } catch (err) {
    return [];
  }
}

function tampilkanError(inputEl, errorEl, pesan) {
  inputEl.classList.add("input-error");
  errorEl.textContent = pesan;
}

function bersihkanErrorField(inputEl, errorEl) {
  inputEl.classList.remove("input-error");
  errorEl.textContent = "";
}

function bersihkanSemuaError() {
  bersihkanErrorField(inputNama, errorNama);
  bersihkanErrorField(inputHarga, errorHarga);
  bersihkanErrorField(inputQty, errorQty);
}

function validasiInput(namaRaw, hargaRaw, qtyRaw) {
  const nama = namaRaw.trim();
  const harga = Number(hargaRaw);
  const qty = Number(qtyRaw);
  const pesanError = { nama: "", harga: "", qty: "" };

  if (nama.length < 3) {
    pesanError.nama = "Nama barang wajib diisi minimal 3 karakter.";
  }

  if (hargaRaw.trim() === "" || !Number.isFinite(harga) || harga < 500) {
    pesanError.harga = "Harga satuan wajib angka minimal Rp 500.";
  }

  if (
    qtyRaw.trim() === "" ||
    !Number.isFinite(qty) ||
    !Number.isInteger(qty) ||
    qty < 1
  ) {
    pesanError.qty = "Jumlah harus angka bulat minimal 1.";
  }

  const valid = !pesanError.nama && !pesanError.harga && !pesanError.qty;
  return { valid, pesanError, nama, harga, qty };
}

function aturStatusBayar(pesan, jenis) {
  elStatusBayar.textContent = pesan;
  elStatusBayar.className = "status-bayar status-" + jenis;
}

function hitungKembalian(totalAkhir) {
  if (totalAkhir === 0) {
    elNilaiKembalian.textContent = "-";
    aturStatusBayar("Tambahkan barang ke keranjang terlebih dahulu.", "netral");
    return;
  }

  const bayarRaw = inputUangBayar.value.trim();
  if (bayarRaw === "") {
    elNilaiKembalian.textContent = "-";
    aturStatusBayar("Masukkan nominal uang bayar.", "netral");
    return;
  }

  const uangBayar = Number(bayarRaw);
  if (!Number.isFinite(uangBayar) || uangBayar < 0) {
    elNilaiKembalian.textContent = "-";
    aturStatusBayar("Nominal uang bayar tidak valid.", "kurang");
    return;
  }

  if (uangBayar < totalAkhir) {
    const kurang = totalAkhir - uangBayar;
    elNilaiKembalian.textContent = "-";
    aturStatusBayar(
      "Uang bayar belum mencukupi (kurang " + formatRupiah(kurang) + ").",
      "kurang"
    );
    return;
  }

  const kembalian = uangBayar - totalAkhir;
  elNilaiKembalian.textContent = formatRupiah(kembalian);
  aturStatusBayar("Pembayaran mencukupi.", "cukup");
}

function hitungRingkasan() {
  const totalBelanja = daftarBarang.reduce(
    (total, item) => total + item.harga * item.qty,
    0
  );

  const kodePromo = inputPromo.value.trim().toUpperCase();
  const promoValid = kodePromo === KODE_PROMO_VALID;
  const penuhiBatas = totalBelanja >= BATAS_DISKON;
  const dapatDiskon = totalBelanja > 0 && (penuhiBatas || promoValid);

  if (kodePromo === "") {
    infoPromo.textContent = "Diskon 10% otomatis jika total belanja minimal Rp 50.000.";
    infoPromo.className = "helper-text";
  } else if (promoValid) {
    infoPromo.textContent = "Kode promo HEMAT10 diterapkan (diskon 10%).";
    infoPromo.className = "helper-text promo-aktif";
  } else {
    infoPromo.textContent = "Kode promo tidak valid. Gunakan HEMAT10.";
    infoPromo.className = "helper-text promo-gagal";
  }

  const nominalDiskon = dapatDiskon ? Math.round(totalBelanja * PERSEN_DISKON) : 0;
  const totalAkhir = totalBelanja - nominalDiskon;

  elTotalBelanja.textContent = formatRupiah(totalBelanja);

  if (dapatDiskon && promoValid && !penuhiBatas) {
    elLabelDiskon.textContent = "Diskon (10% - HEMAT10)";
  } else if (dapatDiskon && penuhiBatas) {
    elLabelDiskon.textContent = "Diskon (10% - Belanja >= Rp 50.000)";
  } else {
    elLabelDiskon.textContent = "Diskon (10%)";
  }

  elNominalDiskon.textContent = "- " + formatRupiah(nominalDiskon);
  elTotalAkhir.textContent = formatRupiah(totalAkhir);

  hitungKembalian(totalAkhir);
}

function renderKeranjang() {
  tbodyKeranjang.textContent = "";

  const totalQty = daftarBarang.reduce((acc, item) => acc + item.qty, 0);
  elJumlahItem.textContent =
    daftarBarang.length === 0
      ? "0 item"
      : daftarBarang.length + " jenis (" + totalQty + " pcs)";

  if (daftarBarang.length === 0) {
    const barisKosong = document.createElement("tr");
    const selKosong = document.createElement("td");
    selKosong.colSpan = 6;
    selKosong.className = "empty-row";
    selKosong.textContent =
      "Belum ada barang di keranjang. Tambahkan barang lewat form di sebelah kiri.";
    barisKosong.appendChild(selKosong);
    tbodyKeranjang.appendChild(barisKosong);
    hitungRingkasan();
    return;
  }

  daftarBarang.forEach((item, index) => {
    const tr = document.createElement("tr");

    const tdNo = document.createElement("td");
    tdNo.className = "col-center angka";
    tdNo.textContent = String(index + 1);

    const tdNama = document.createElement("td");
    tdNama.textContent = item.nama;

    const tdHarga = document.createElement("td");
    tdHarga.className = "col-right angka";
    tdHarga.textContent = formatRupiah(item.harga);

    const tdQty = document.createElement("td");
    tdQty.className = "col-center angka";
    tdQty.textContent = String(item.qty);

    const tdSubtotal = document.createElement("td");
    tdSubtotal.className = "col-right angka";
    tdSubtotal.textContent = formatRupiah(item.harga * item.qty);

    const tdAksi = document.createElement("td");
    tdAksi.className = "col-center";
    const btnHapus = document.createElement("button");
    btnHapus.type = "button";
    btnHapus.className = "btn btn-hapus";
    btnHapus.dataset.id = String(item.id);
    btnHapus.textContent = "Hapus";
    tdAksi.appendChild(btnHapus);

    tr.append(tdNo, tdNama, tdHarga, tdQty, tdSubtotal, tdAksi);
    tbodyKeranjang.appendChild(tr);
  });

  hitungRingkasan();
}

function tambahBarang(event) {
  event.preventDefault();
  bersihkanSemuaError();

  const hasil = validasiInput(inputNama.value, inputHarga.value, inputQty.value);
  if (!hasil.valid) {
    if (hasil.pesanError.nama) {
      tampilkanError(inputNama, errorNama, hasil.pesanError.nama);
    }
    if (hasil.pesanError.harga) {
      tampilkanError(inputHarga, errorHarga, hasil.pesanError.harga);
    }
    if (hasil.pesanError.qty) {
      tampilkanError(inputQty, errorQty, hasil.pesanError.qty);
    }
    return;
  }

  const idBaru =
    daftarBarang.reduce((max, item) => (item.id > max ? item.id : max), 0) + 1;

  daftarBarang.push({
    id: idBaru,
    nama: hasil.nama,
    harga: hasil.harga,
    qty: hasil.qty
  });

  simpanKeStorage();
  renderKeranjang();

  formBarang.reset();
  inputQty.value = "1";
  bersihkanSemuaError();
  inputNama.focus();
}

function hapusBarang(id) {
  daftarBarang = daftarBarang.filter((item) => item.id !== id);
  simpanKeStorage();
  renderKeranjang();
}

function resetTransaksi() {
  daftarBarang = [];
  localStorage.removeItem(KEY_STORAGE);

  formBarang.reset();
  inputQty.value = "1";
  inputPromo.value = "";
  inputUangBayar.value = "";
  bersihkanSemuaError();
  renderKeranjang();
}

formBarang.addEventListener("submit", tambahBarang);

tbodyKeranjang.addEventListener("click", (event) => {
  const tombolHapus = event.target.closest(".btn-hapus");
  if (!tombolHapus) {
    return;
  }
  const id = Number(tombolHapus.dataset.id);
  hapusBarang(id);
});

inputPromo.addEventListener("input", hitungRingkasan);
inputUangBayar.addEventListener("input", hitungRingkasan);
btnReset.addEventListener("click", resetTransaksi);

inputNama.addEventListener("input", () => bersihkanErrorField(inputNama, errorNama));
inputHarga.addEventListener("input", () => bersihkanErrorField(inputHarga, errorHarga));
inputQty.addEventListener("input", () => bersihkanErrorField(inputQty, errorQty));

daftarBarang = muatDariStorage();
renderKeranjang();
