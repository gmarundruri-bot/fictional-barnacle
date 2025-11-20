class WarungNasiPadang:
    def __init__(self):
        self.menu = {
            'Rendang': 25000,
            'Ayam Pop': 20000,
            'Gulai Ikan': 22000,
            'Sate Padang': 18000,
            'Dendeng Balado': 23000,
            'Nasi Putih': 5000,
            'Teh Tawar': 3000,
            'Teh Manis': 5000,
            'Jeruk': 6000
        }
        
        self.pesanan = {}
        self.diskon_member = 0.1  # 10% diskon untuk member
        self.diskon_minimum = 50000  # Minimum pembelian untuk diskon
    
    def tampilkan_menu(self):
        """Menampilkan daftar menu yang tersedia"""
        print("\n" + "="*40)
        print("       MENU WARUNG NASI PADANG")
        print("="*40)
        for i, (item, harga) in enumerate(self.menu.items(), 1):
            print(f"{i}. {item:<15} Rp {harga:>6,}")
        print("="*40)
    
    def tambah_pesanan(self, item, jumlah):
        """Menambahkan item ke dalam pesanan"""
        if item in self.menu:
            if item in self.pesanan:
                self.pesanan[item] += jumlah
            else:
                self.pesanan[item] = jumlah
            print(f"✓ {jumlah} porsi {item} ditambahkan ke pesanan")
        else:
            print(f"✗ Menu {item} tidak tersedia")
    
    def hapus_pesanan(self, item):
        """Menghapus item dari pesanan"""
        if item in self.pesanan:
            del self.pesanan[item]
            print(f"✓ {item} dihapus dari pesanan")
        else:
            print(f"✗ {item} tidak ditemukan dalam pesanan")
    
    def tampilkan_pesanan(self):
        """Menampilkan pesanan saat ini"""
        if not self.pesanan:
            print("\nBelum ada pesanan")
            return
        
        print("\n" + "="*40)
        print("          PESANAN ANDA")
        print("="*40)
        total = 0
        for item, jumlah in self.pesanan.items():
            subtotal = self.menu[item] * jumlah
            total += subtotal
            print(f"{item:<15} {jumlah:>2} x Rp {self.menu[item]:>6,} = Rp {subtotal:>6,}")
        print("="*40)
        print(f"TOTAL SEBELUM DISKON: Rp {total:>6,}")
        return total
    
    def hitung_total(self, is_member=False):
        """Menghitung total pembayaran termasuk diskon"""
        total = 0
        for item, jumlah in self.pesanan.items():
            total += self.menu[item] * jumlah
        
        diskon = 0
        if is_member and total >= self.diskon_minimum:
            diskon = total * self.diskon_member
        
        total_bayar = total - diskon
        
        print("\n" + "="*40)
        print("          RINCIAN PEMBAYARAN")
        print("="*40)
        print(f"Subtotal:        Rp {total:>10,}")
        if diskon > 0:
            print(f"Diskon Member:   Rp {diskon:>10,}")
        print(f"TOTAL BAYAR:     Rp {total_bayar:>10,}")
        print("="*40)
        
        return total_bayar
    
    def reset_pesanan(self):
        """Mengosongkan pesanan"""
        self.pesanan = {}
        print("✓ Pesanan telah direset")
    
    def cari_menu(self, keyword):
        """Mencari menu berdasarkan kata kunci"""
        print(f"\nHasil pencarian untuk '{keyword}':")
        found = False
        for item, harga in self.menu.items():
            if keyword.lower() in item.lower():
                print(f"  {item:<15} Rp {harga:>6,}")
                found = True
        if not found:
            print("  Menu tidak ditemukan")


# Contoh penggunaan
if __name__ == "__main__":
    warung = WarungNasiPadang()
    
    # Menampilkan menu
    warung.tampilkan_menu()
    
    # Menambah pesanan
    warung.tambah_pesanan('Rendang', 2)
    warung.tambah_pesanan('Nasi Putih', 2)
    warung.tambah_pesanan('Teh Manis', 2)
    
    # Menampilkan pesanan
    warung.tampilkan_pesanan()
    
    # Menghitung total dengan diskon member
    warung.hitung_total(is_member=True)
    
    # Mencari menu
    warung.cari_menu("teh")