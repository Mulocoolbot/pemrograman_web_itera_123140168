"""Unit test endpoint REST API v1 Categories dan Products."""


def test_get_categories_list_and_cors(client):
    """Menguji GET /api/v1/categories mengembalikan list kosong dan header CORS."""
    res = client.get("/api/v1/categories", status=200)
    assert res.json == {"data": []}
    assert res.headers.get("Access-Control-Allow-Origin") == "*"


def test_post_category_valid(client):
    """Menguji POST /api/v1/categories valid menghasilkan status 201."""
    res = client.post_json(
        "/api/v1/categories",
        {"name": "Elektronik", "description": "Perangkat kuliah"},
        status=201,
    )
    assert res.json["data"]["name"] == "Elektronik"
    assert res.json["data"]["product_count"] == 0


def test_post_category_invalid_returns_400(client):
    """Menguji validasi Marshmallow saat field name kosong/kurang panjang."""
    res = client.post_json("/api/v1/categories", {"name": "A"}, status=400)
    assert res.json["error"] == "Validasi gagal."
    assert "name" in res.json["details"]


def test_get_category_not_found_returns_404(client):
    """Menguji GET kategori yang tidak ada menghasilkan status 404."""
    res = client.get("/api/v1/categories/999", status=404)
    assert "tidak ditemukan" in res.json["error"].lower()


def test_post_product_valid_with_category_relation(client):
    """Menguji POST produk valid menyertakan objek relasi category."""
    cat_res = client.post_json("/api/v1/categories", {"name": "Alat Tulis"}, status=201)
    cat_id = cat_res.json["data"]["id"]

    res = client.post_json(
        "/api/v1/products",
        {"name": "Buku Catatan A5", "price": 18000, "stock": 10, "category_id": cat_id},
        status=201,
    )
    data = res.json["data"]
    assert data["name"] == "Buku Catatan A5"
    assert data["category"]["id"] == cat_id
    assert data["category"]["name"] == "Alat Tulis"


def test_post_product_invalid_price_and_stock_returns_400(client):
    """Menguji validasi Marshmallow menolak price <= 0 dan stock < 0."""
    res = client.post_json(
        "/api/v1/products",
        {"name": "Produk Salah", "price": -5000, "stock": -1, "category_id": 1},
        status=400,
    )
    assert "price" in res.json["details"]
    assert "stock" in res.json["details"]


def test_update_product(client):
    """Menguji PUT /api/v1/products/{id} memperbarui harga dan stok."""
    cat_id = client.post_json("/api/v1/categories", {"name": "Buku"}, status=201).json["data"]["id"]
    prod_id = client.post_json(
        "/api/v1/products",
        {"name": "Python Dasar", "price": 90000, "stock": 5, "category_id": cat_id},
        status=201,
    ).json["data"]["id"]

    res = client.put_json(
        f"/api/v1/products/{prod_id}",
        {"price": 95000, "stock": 8},
        status=200,
    )
    assert res.json["data"]["price"] == 95000.0
    assert res.json["data"]["stock"] == 8


def test_delete_product_and_category(client):
    """Menguji DELETE produk dan kategori serta verifikasi 404 setelah terhapus."""
    cat_id = client.post_json("/api/v1/categories", {"name": "Aksesoris"}, status=201).json["data"]["id"]
    prod_id = client.post_json(
        "/api/v1/products",
        {"name": "Stand Laptop", "price": 75000, "stock": 4, "category_id": cat_id},
        status=201,
    ).json["data"]["id"]

    client.delete(f"/api/v1/products/{prod_id}", status=200)
    client.get(f"/api/v1/products/{prod_id}", status=404)

    client.delete(f"/api/v1/categories/{cat_id}", status=200)
    client.get(f"/api/v1/categories/{cat_id}", status=404)
