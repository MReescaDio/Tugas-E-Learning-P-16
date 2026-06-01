class Node:
    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None

def cari_minimum(akar):
    while akar.kiri is not None:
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
        if akar.kiri is None and akar.kanan is None:
            return None

        elif akar.kiri is None:
            return akar.kanan

        elif akar.kanan is None:
            return akar.kiri

        else:
            sementara = cari_minimum(akar.kanan)
            akar.data = sementara.data
            akar.kanan = hapus_node(akar.kanan, sementara.data)

    return akar

def inorder(akar):
    if akar:
        inorder(akar.kiri)
        print(akar.data, end=" ")
        inorder(akar.kanan)

akar = Node(50)
akar.kiri = Node(30)
akar.kanan = Node(70)
akar.kiri.kiri = Node(20)
akar.kiri.kanan = Node(40)

print("Sebelum dihapus:")
inorder(akar)

akar = hapus_node(akar, 30)

print("\nSesudah menghapus 30:")
inorder(akar)