import "@testing-library/jest-dom/vitest";

// Node 26 menyertakan stub global localStorage bernilai undefined tanpa --localstorage-file
if (typeof globalThis.localStorage === "undefined" || typeof globalThis.localStorage?.clear !== "function") {
  const penyimpanan = new Map();
  const mockLocalStorage = {
    getItem: (key) => (penyimpanan.has(key) ? penyimpanan.get(key) : null),
    setItem: (key, value) => {
      penyimpanan.set(String(key), String(value));
    },
    removeItem: (key) => {
      penyimpanan.delete(String(key));
    },
    clear: () => {
      penyimpanan.clear();
    }
  };
  Object.defineProperty(globalThis, "localStorage", {
    value: mockLocalStorage,
    configurable: true,
    writable: true
  });
}

