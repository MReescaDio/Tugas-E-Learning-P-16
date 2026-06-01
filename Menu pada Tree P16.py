class Node:
    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None

def tambah_node(akar, data):
    if akar is None:
        return Node(data)

    if data < akar.data:
        akar.kiri = tambah_node(akar.kiri, data)
    elif data > akar.data:
        akar.kanan = tambah_node(akar.kanan, data)

    return akar

def inorder(akar):
    if akar:
        inorder(akar.kiri)
        print(akar.data, end=" ")
        inorder(akar.kanan)

def cari_data(akar, data):
    if akar is None:
        return False

    if akar.data == data:
        return True

    if data < akar.data:
        return cari_data(akar.kiri, data)

    return cari_data(akar.kanan, data)

def cari_minimum(akar):
    while akar.kiri:
        akar = akar.kiri
    return akar

def hapus_node(akar, data):
    if akar is None:
        return akar

    if data < akar.data:
        akar.kiri = hapus_node(akar.kiri, data)

    elif data > akar.data:
        akar.kanan = hapus_node(akar.kanan, data)

    else:
        if akar.kiri is None:
            return akar.kanan

        elif akar.kanan is None:
            return akar.kiri

        temp = cari_minimum(akar.kanan)
        akar.data = temp.data
        akar.kanan = hapus_node(akar.kanan, temp.data)

    return akar


akar = None

while True:
    print("\n===== MENU TREE =====")
    print("1. Tambah Data")
    print("2. Tampilkan Tree")
    print("3. Cari Data")
    print("4. Hapus Data")
    print("5. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        data = int(input("Masukkan data: "))
        akar = tambah_node(akar, data)
        print("Data berhasil ditambahkan.")

    elif pilihan == "2":
        print("Isi Tree (Inorder): ", end="")
        inorder(akar)
        print()

    elif pilihan == "3":
        data = int(input("Masukkan data yang dicari: "))
        if cari_data(akar, data):
            print("Data ditemukan.")
        else:
            print("Data tidak ditemukan.")

    elif pilihan == "4":
        data = int(input("Masukkan data yang akan dihapus: "))
        akar = hapus_node(akar, data)
        print("Data berhasil dihapus.")

    elif pilihan == "5":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")