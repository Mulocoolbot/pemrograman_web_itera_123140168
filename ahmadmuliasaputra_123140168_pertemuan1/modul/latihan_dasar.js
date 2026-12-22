// 1. Variabel const dan let
const namaToko = "Koperasi Mahasiswa ITERA";
const tarifDiskon = 0.1;
let stokBarang = 5;

const formatRupiah = (angka) =>
  new Intl.NumberFormat("id-ID", {
    style: "currency",
    currency: "IDR",
    minimumFractionDigits: 0
  }).format(angka);

const elVariabel = document.getElementById("output-variabel");
elVariabel.textContent =
  "Toko: " + namaToko + " | Tarif diskon: " + tarifDiskon * 100 + "% | Stok awal: " + stokBarang + " unit";

const contohBarang = [
  { nama: "Buku Tulis", harga: 5000 },
  { nama: "Pulpen Hitam", harga: 3000 },
  { nama: "Map Plastik", harga: 10000 },
  { nama: "Kalkulator Mini", harga: 35000 }
];

// 2. Kondisional
const totalUji = 53000;
let keteranganDiskon = "";
if (totalUji >= 100000) {
  keteranganDiskon = "Kategori belanja besar (diskon prioritas).";
} else if (totalUji >= 50000) {
  keteranganDiskon = "Memenuhi syarat diskon 10% otomatis.";
} else {
  keteranganDiskon = "Belum memenuhi batas minimal diskon.";
}

const elKondisional = document.getElementById("output-kondisional");
elKondisional.textContent =
  "Total uji " + formatRupiah(totalUji) + " -> " + keteranganDiskon;

// 3. Perulangan for
const elLoop = document.getElementById("output-loop");
for (let i = 0; i < contohBarang.length; i++) {
  const li = document.createElement("li");
  li.textContent = "Barang #" + (i + 1) + ": " + contohBarang[i].nama;
  elLoop.appendChild(li);
}

// 4. Array map, filter, reduce
const labelProduk = contohBarang.map(
  (barang) => barang.nama + " (" + formatRupiah(barang.harga) + ")"
);
const barangMahal = contohBarang.filter((barang) => barang.harga >= 10000);
const totalHargaSampel = contohBarang.reduce((total, barang) => total + barang.harga, 0);

const elMap = document.getElementById("output-map");
labelProduk.forEach((teks) => {
  const li = document.createElement("li");
  li.textContent = teks;
  elMap.appendChild(li);
});

const elFilter = document.getElementById("output-filter");
barangMahal.forEach((barang) => {
  const li = document.createElement("li");
  li.textContent = barang.nama + " - " + formatRupiah(barang.harga);
  elFilter.appendChild(li);
});

const elReduce = document.getElementById("output-reduce");
elReduce.textContent = formatRupiah(totalHargaSampel);

// 5. Manipulasi DOM dengan event click
const btnTambahStok = document.getElementById("btn-tambah-stok");
const infoStok = document.getElementById("info-stok");

btnTambahStok.addEventListener("click", () => {
  stokBarang += 1;
  infoStok.textContent = "Stok saat ini: " + stokBarang + " unit";
});
