# Advanced Node-Based Data Structures & Simulations in Python

Repositori berisi implementasi mandiri (*from scratch*) berbagai jenis struktur data berbasis penunjuk objek (*Node & Pointer*) untuk mensimulasikan sistem dunia nyata. Proyek mandiri ini saya gunakan hanya untuk berlatih

## Modul & Struktur Data yang Diimplementasikan

### 1. Mini Blockchain Simulator (`Singly Linked List + Hashing`)
* **Konsep:** Setiap data transaksi dibungkus ke dalam objek `Block`. Setiap blok mengamankan integritas data dengan merujuk pada hash blok sebelumnya (`prev_hash`) menggunakan algoritma `SHA-256`. Modul ini dilengkapi fungsi otomatisasi acak untuk mensimulasikan lalu lintas transaksi.

### 2. Music Playlist Manager (`Standard Singly Linked List`)
* **Konsep:** Representasi dasar dari struktur data linear satu arah. Lagu dimasukkan ke urutan paling belakang dengan menelusuri pointer `.next_song` dari ujung kepala (*Head*) hingga menemukan node kosong.

### 3. Token Ring Protocol Simulation (`Circular Linked List`)
* **Konsep:** Meniru arsitektur jaringan lokal klasik (*Token Ring*). Komputer (`Computer`) saling terhubung membentuk lingkaran tanpa putus (`tail.next -> head`). Token dilemparkan berputar secara konstan; komputer yang memegang token status `True` diizinkan mengirim data ke jaringan sebelum token dilempar kembali.

### 4. Turn-Based RPG Battle Engine (`Dynamic Circular Pointer Bypass`)
* **Konsep:** Mesin pertempuran otomatis melingkar. Fitur utama dari modul ini adalah kemampuan menangani **eliminasi objek di memori secara real-time**. Ketika `Player` kehabisan darah (HP $\le$ 0), mesin memutuskan rantai pointer target dan menghubungkan penunjuk penyerang langsung melompati target ke node selanjutnya demi menjaga integritas siklus permainan tanpa merusak alur memori.

### 5. Text Editor Undo-Redo Manager (`Doubly Linked List`)
* **Konsep:** Sistem riwayat perubahan teks menggunakan pointer dua arah (`next` dan `prev`). Ketika pengguna melakukan pengetikan baru (`write`), node keadaan baru dibuat dan pointer digeser maju. Fungsi `undo` menarik mundur pointer keadaan saat ini ke belakang, sementara `redo` mendorongnya kembali ke depan.

---

## Run 

1. Instal Python 3.x 
2. Clone repositori :
   ```bash
   git clone [https://github.com/AscEvan/NAMA_REPOSITORI.git](https://github.com/AscEvan/NAMA_REPOSITORI.git)
