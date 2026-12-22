const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:6543/api/v1";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers
    },
    ...options
  });

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    let pesan = data?.error || `Permintaan gagal (${response.status}).`;
    if (data?.details && typeof data.details === "object") {
      const rincian = Object.entries(data.details)
        .map(([field, msg]) => `${field}: ${Array.isArray(msg) ? msg.join(", ") : msg}`)
        .join(" | ");
      if (rincian) {
        pesan = `${pesan} (${rincian})`;
      }
    }
    throw new Error(pesan);
  }

  return data;
}

export const ambilKategori = () => request("/categories");

export const tambahKategori = (payload) =>
  request("/categories", { method: "POST", body: JSON.stringify(payload) });

export const hapusKategori = (id) =>
  request(`/categories/${id}`, { method: "DELETE" });

export const ambilProduk = (categoryId = "") => {
  const query = categoryId ? `?category_id=${encodeURIComponent(categoryId)}` : "";
  return request(`/products${query}`);
};

export const tambahProduk = (payload) =>
  request("/products", { method: "POST", body: JSON.stringify(payload) });

export const ubahProduk = (id, payload) =>
  request(`/products/${id}`, { method: "PUT", body: JSON.stringify(payload) });

export const hapusProduk = (id) =>
  request(`/products/${id}`, { method: "DELETE" });
