import sistem as s

def main():
    while True:
        s.menu_login()
        pilihan = input("Pilih (1-3): ")

        if pilihan == "1":
            s.proses_login()
            if s.pengguna_login:
                while True:
                    s.tampilkan_menu_utama(s.pengguna_login)
                    pilihan_menu = input("Pilih menu (1-5): ")
                    kontak_saya = s.kontak_pengguna[s.pengguna_login]

                    if pilihan_menu == "1":
                        s.tambah_kontak(kontak_saya)
                    elif pilihan_menu == "2":
                        s.lihat_kontak(kontak_saya)
                    elif pilihan_menu == "3":
                        s.ubah_kontak(kontak_saya)
                    elif pilihan_menu == "4":
                        s.hapus_kontak(kontak_saya)
                    elif pilihan_menu == "5":
                        s.logout()
                        input("Tekan Enter untuk kembali...")
                        break
                    else:
                        print("Pilihan tidak valid!")
                        input("Tekan Enter untuk kembali...")

        elif pilihan == "2":
            s.proses_registrasi()
            input("Tekan Enter untuk kembali...")

        elif pilihan == "3":
            print("Terima kasih telah menggunakan aplikasi!")
            break

        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali...")

if __name__ == "__main__":
    main()