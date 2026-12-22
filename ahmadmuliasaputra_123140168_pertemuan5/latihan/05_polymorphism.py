"""Latihan 5: Polymorphism melalui method overriding."""


class Notifikasi:
    """Class dasar pengiriman notifikasi."""

    def kirim(self, pesan):
        """Mengirim pesan notifikasi umum."""
        return f"[Umum] {pesan}"


class EmailNotifikasi(Notifikasi):
    """Notifikasi melalui email."""

    def kirim(self, pesan):
        """Mengirim pesan via email."""
        return f"[Email] Mengirim ke kotak masuk: {pesan}"


class SmsNotifikasi(Notifikasi):
    """Notifikasi melalui SMS."""

    def kirim(self, pesan):
        """Mengirim pesan via SMS."""
        return f"[SMS] Mengirim ke nomor HP: {pesan}"


def main():
    """Memanggil method kirim() yang sama pada objek berbeda."""
    saluran = [EmailNotifikasi(), SmsNotifikasi()]
    pesan = "Pengumpulan tugas PAW pukul 23.59 WIB."

    for media in saluran:
        print(media.kirim(pesan))


if __name__ == "__main__":
    main()
