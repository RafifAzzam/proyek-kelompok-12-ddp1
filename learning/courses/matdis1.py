"""Materi Matematika Diskret 1 dengan arsitektur OOP CodeQuest."""
from .base import Course, Lesson, Step, Topic


RAW_TOPICS = [
    {
        "id": "logika-proposisi",
        "title": "Logika Proposisi",
        "description": "Menyusun pernyataan logis dan mengevaluasi nilai kebenaran.",
        "badge": "🧠",
        "lessons": [
            {"id": "matdis-prop-logic", "title": "Proposisi & Tabel Kebenaran", "duration": "8 menit", "summary": "Memahami proposisi, operator logika, implikasi, dan tabel kebenaran.", "is_locked": False},
            {"id": "matdis-predikat", "title": "Ekuivalensi Logika", "duration": "7 menit", "summary": "Memahami hubungan kesetaraan (ekuivalen) dan hukum-hukum logika.", "is_locked": True},
        ],
    },
    {
        "id": "logika-predikat",
        "title": "Logika Predikat",
        "description": "Menyusun pernyataan logis dan mengevaluasi nilai kebenaran dengan menggunakan kuantor.",
        "badge": "🔷",
        "lessons": [
            {"id": "matdis-kuantor", "title": "Kuantor", "duration": "8 menit", "summary": "Mengenal konsep kuantor universal (semua) dan eksistensial (ada/sebagian).", "is_locked": True},
            {"id": "matdis-kuantor-bersarang", "title": "Kuantor Bersarang", "duration": "8 menit", "summary": "Memahami pernyataan yang mengandung lebih dari satu kuantor (bersarang).", "is_locked": True},
        ],
    },
    {
        "id": "aturan-inferensi",
        "title": "Aturan Inferensi",
        "description": "Menentukan kebenaran suatu argumen menggunakan aturan inferensi.",
        "badge": "🔗",
        "lessons": [
            {"id": "matdis-relasi", "title": "Aturan Inferensi pada Logika Proposisi", "duration": "8 menit", "summary": "Memahami kaidah penarikan kesimpulan yang valid dalam logika proposisi.", "is_locked": True},
            {"id": "matdis-fungsi", "title": "Aturan Inferensi pada Logika Predikat", "duration": "7 menit", "summary": "Memahami kaidah penarikan kesimpulan pada pernyataan berkuantor.", "is_locked": True},
        ],
    },
    {
        "id": "metode-pembuktian",
        "title": "Metode Pembuktian",
        "description": "Pembuktian untuk menunjukkan kebenaran dari sebuah pernyataan.",
        "badge": "🧮",
        "lessons": [
            {"id": "matdis-direct-proof", "title": "Direct Proof", "duration": "8 menit", "summary": "Membuktikan kebenaran pernyataan secara langsung dari asumsi ke kesimpulan.", "is_locked": True},
            {"id": "matdis-indirect-proof", "title": "Indirect Proof", "duration": "8 menit", "summary": "Membuktikan kebenaran pernyataan secara tidak langsung (kontraposisi/kontradiksi).", "is_locked": True},
        ],
    },
]


RAW_LESSONS = {
    "matdis-prop-logic": {
        "xp_reward": 50,
        "steps": [
            {"id": "step-1", "type": "material", "badge": "Konsep Dasar", "title": "Apa Itu Proposisi?", "content_blocks": [
                {"type": "paragraph", "text": "<strong>Proposisi</strong> adalah kalimat deklaratif yang mempunyai tepat satu nilai kebenaran: benar (True) atau salah (False). Proposisi dapat dinyatakan dengan huruf seperti <code>p</code> dan <code>q</code>, lalu digabungkan menjadi proposisi majemuk."},
                {"type": "image", "is_note": True, "src": "/static/learning/notes/proposisi-konsep.svg", "alt": "Catatan materi tentang definisi dan contoh proposisi."},
                {"type": "callout", "title": "Cara mengenali proposisi", "items": ["Kalimat deklaratif yang dapat dinilai benar atau salah adalah proposisi.", "Pertanyaan dan perintah bukan proposisi.", "Kalimat terbuka seperti <code>x &gt; 3</code> belum memiliki nilai kebenaran sebelum nilai x ditentukan."]},
            ]},
            {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Pernyataan manakah yang merupakan proposisi?", "choices": [{"id": "A", "text": "Tolong tutup pintu."}, {"id": "B", "text": "Bulan November memiliki 30 hari."}, {"id": "C", "text": "Berapa hasil 15 * 4?"}, {"id": "D", "text": "x - 5 > 0"}], "answer": "B", "explanation": "B adalah kalimat deklaratif dengan nilai kebenaran yang pasti."},
            {"id": "step-3", "type": "material", "badge": "Operator Logika", "title": "Menggabungkan Proposisi", "content_blocks": [
                {"type": "paragraph", "text": "Operator logika membentuk proposisi majemuk dari proposisi sederhana. Nilai kebenaran hasilnya ditentukan oleh operator dan nilai setiap proposisi."},
                {"type": "image", "is_note": True, "src": "/static/learning/notes/proposisi-operator.svg", "alt": "Catatan materi tentang operator logika."},
                {"type": "callout", "title": "Ingat arti operator", "items": ["<code>p OR q</code> bersifat inklusif: benar jika p, q, atau keduanya benar.", "<code>p -> q</code> hanya salah saat p benar dan q salah; p disebut syarat cukup dan q syarat perlu.", "<code>p <-> q</code> benar ketika kedua proposisi memiliki nilai yang sama."]},
            ]},
            {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Jika p = True dan q = False, nilai p AND (NOT q)?", "choices": [{"id": "A", "text": "True"}, {"id": "B", "text": "False"}, {"id": "C", "text": "Tidak dapat ditentukan"}, {"id": "D", "text": "Sama dengan q"}], "answer": "A", "explanation": "NOT q bernilai True, sehingga True AND True menghasilkan True."},
            {"id": "step-5", "type": "material", "badge": "Tabel Kebenaran", "title": "Menyusun Tabel Kebenaran", "content_blocks": [
                {"type": "paragraph", "text": "Tabel kebenaran memuat hasil ekspresi untuk semua kombinasi nilai proposisi. Jika ada n proposisi berbeda, jumlah barisnya <code>2 pangkat n</code>: dua proposisi menghasilkan 4 baris dan tiga proposisi menghasilkan 8 baris."},
                {"type": "image", "is_note": True, "src": "/static/learning/notes/proposisi-truth-table.svg", "alt": "Catatan materi tentang tabel kebenaran."},
                {"type": "callout", "title": "Langkah mengerjakan", "items": ["Tuliskan semua kombinasi nilai variabel, lalu buat kolom untuk subekspresi.", "Kerjakan sesuai tanda kurung dan presedensi: NOT, AND, OR, implikasi, lalu biimplikasi. Tanda kurung didahulukan.", "Tentukan hasil operator utama (operator paling luar) dari kolom-kolom sebelumnya.", "Ekspresi yang selalu benar disebut tautologi; yang selalu salah disebut kontradiksi."]},
            ]},
            {"id": "step-6", "type": "quiz", "badge": "Latihan 3", "question": "Jika p = False dan q = False, nilai p implies q?", "choices": [{"id": "A", "text": "False"}, {"id": "B", "text": "True"}, {"id": "C", "text": "Tidak terdefinisi"}, {"id": "D", "text": "Bergantung pada p"}], "answer": "B", "explanation": "Implikasi hanya salah ketika p benar dan q salah."},
        ],
    },
    "matdis-predikat": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Konsep Dasar", "title": "Kapan Dua Pernyataan Ekuivalen?", "content_blocks": [
            {"type": "paragraph", "text": "Dua proposisi majemuk disebut <strong>ekuivalen secara logika</strong> jika keduanya memiliki nilai kebenaran yang sama untuk setiap kemungkinan nilai proposisi penyusunnya. Notasinya <code>p equiv q</code>; tabel kebenarannya setara dengan pernyataan <code>p iff q</code> yang selalu benar."},
            {"type": "code", "code": "p      q      p -> q    NOT p OR q\nB      B      B         B\nB      S      S         S\nS      B      B         B\nS      S      B         B\n\nKolom p -> q dan NOT p OR q sama di semua baris."},
            {"type": "callout", "title": "Cara membuktikan ekuivalensi", "items": ["Buat tabel kebenaran untuk kedua bentuk dan bandingkan seluruh baris hasilnya.", "Jika setiap baris sama, kedua bentuk ekuivalen. Satu baris yang berbeda sudah cukup untuk menunjukkan bahwa keduanya tidak ekuivalen.", "Ekuivalensi juga dapat dibuktikan dengan mengubah satu bentuk memakai hukum logika yang berlaku."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Manakah bentuk yang ekuivalen dengan p -> q?", "choices": [{"id": "A", "text": "p AND q"}, {"id": "B", "text": "NOT p OR q"}, {"id": "C", "text": "p OR NOT q"}, {"id": "D", "text": "NOT p AND q"}], "answer": "B", "explanation": "Implikasi p -> q ekuivalen dengan NOT p OR q; keduanya hanya salah saat p benar dan q salah."},
        {"id": "step-3", "type": "material", "badge": "Hukum Logika", "title": "Hukum-Hukum Ekuivalensi", "content_blocks": [
            {"type": "paragraph", "text": "Hukum ekuivalensi dapat dipakai untuk menyederhanakan ekspresi atau mengganti satu bagian ekspresi dengan bentuk lain yang setara. T = benar dan F = salah."},
            {"type": "code", "code": "Identitas:       p AND T equiv p       p OR F equiv p\nDominasi:        p OR T equiv T        p AND F equiv F\nIdempoten:       p OR p equiv p        p AND p equiv p\nKomplemen:       p OR NOT p equiv T    p AND NOT p equiv F\nNegasi ganda:    NOT (NOT p) equiv p\nKomutatif:       p OR q equiv q OR p    p AND q equiv q AND p\nAsosiatif:       (p OR q) OR r equiv p OR (q OR r)\nDistributif:     p AND (q OR r) equiv (p AND q) OR (p AND r)\nAbsorpsi:        p OR (p AND q) equiv p"},
            {"type": "callout", "title": "Perhatikan tanda kurung", "items": ["Hukum asosiatif mengubah pengelompokan, sedangkan hukum distributif mengubah bentuk gabungan operasi.", "Hukum-hukum ini berlaku untuk AND dan OR; pertahankan makna serta tanda kurung saat mengganti bentuk."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Menurut hukum idempoten, bentuk p OR p dapat disederhanakan menjadi...", "choices": [{"id": "A", "text": "T"}, {"id": "B", "text": "F"}, {"id": "C", "text": "p"}, {"id": "D", "text": "NOT p"}], "answer": "C", "explanation": "Hukum idempoten menyatakan p OR p ekuivalen dengan p."},
        {"id": "step-5", "type": "material", "badge": "Hukum De Morgan", "title": "Mendistribusikan Negasi", "content_blocks": [
            {"type": "paragraph", "text": "Hukum De Morgan menjelaskan cara menegasikan ekspresi yang memakai AND atau OR. Saat negasi masuk ke dalam tanda kurung, operator AND dan OR saling bertukar, lalu setiap proposisi ikut dinegasikan."},
            {"type": "code", "code": "NOT (p AND q) equiv (NOT p) OR (NOT q)\nNOT (p OR q)  equiv (NOT p) AND (NOT q)\n\nContoh:\nNOT (hujan AND dingin)\nequiv (NOT hujan) OR (NOT dingin)"},
            {"type": "callout", "title": "Ingat pola De Morgan", "items": ["Negasikan setiap bagian di dalam kurung.", "Tukar AND menjadi OR, atau OR menjadi AND.", "Jangan hanya menegasikan salah satu proposisi."]},
        ]},
        {"id": "step-6", "type": "quiz", "badge": "Latihan 3", "question": "Bentuk ekuivalen dari NOT (p AND q) adalah...", "choices": [{"id": "A", "text": "NOT p AND NOT q"}, {"id": "B", "text": "NOT p OR NOT q"}, {"id": "C", "text": "p OR q"}, {"id": "D", "text": "p AND NOT q"}], "answer": "B", "explanation": "Menurut hukum De Morgan, negasi dari AND menjadi OR dan kedua proposisi dinegasikan."},
        {"id": "step-7", "type": "material", "badge": "Implikasi", "title": "Ekuivalensi pada Implikasi", "content_blocks": [
            {"type": "paragraph", "text": "Implikasi dapat ditulis ulang sebagai disjungsi. Bentuk kontraposisi juga ekuivalen dengan implikasi awal, sedangkan kebalikannya (konvers) belum tentu ekuivalen."},
            {"type": "code", "code": "Implikasi:       p -> q  equiv  NOT p OR q\nKontraposisi:    p -> q  equiv  NOT q -> NOT p\nBiimplikasi:     p <-> q equiv (p -> q) AND (q -> p)\n                 p <-> q equiv (p AND q) OR (NOT p AND NOT q)"},
            {"type": "callout", "title": "Jangan tertukar", "items": ["Kontraposisi membalik urutan p dan q sekaligus menegasikan keduanya.", "Konvers p -> q adalah q -> p; pernyataan ini tidak otomatis ekuivalen dengan implikasi awal.", "Biimplikasi menyatakan kedua arah implikasi berlaku."]},
        ]},
        {"id": "step-8", "type": "quiz", "badge": "Latihan 4", "question": "Kontraposisi yang ekuivalen dengan p -> q adalah...", "choices": [{"id": "A", "text": "q -> p"}, {"id": "B", "text": "NOT p -> NOT q"}, {"id": "C", "text": "NOT q -> NOT p"}, {"id": "D", "text": "p AND q"}], "answer": "C", "explanation": "Kontraposisi diperoleh dengan menukar posisi anteseden dan konsekuen, lalu menegasikan keduanya."},
    ]},
    "matdis-kuantor": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Konsep Dasar", "title": "Kuantor Universal dan Eksistensial", "content_blocks": [
            {"type": "paragraph", "text": "Kuantor menyatakan berapa banyak anggota domain yang memenuhi suatu predikat. Kuantor universal dibaca 'untuk setiap', sedangkan kuantor eksistensial dibaca 'ada setidaknya satu'. Domain pembicaraan harus jelas."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-dasar.svg", "alt": "Catatan materi: kuantor universal dan eksistensial."},
            {"type": "callout", "title": "Periksa domainnya", "items": ["Pernyataan berkuantor dinilai berdasarkan seluruh domain yang disebutkan.", "Universal benar jika semua anggota memenuhi predikat; satu contoh penyangkal membuatnya salah.", "Eksistensial benar jika ditemukan minimal satu anggota yang memenuhi predikat."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Pada domain bilangan bulat, apa nilai kebenaran THERE EXISTS x such that x * x = 9?", "choices": [{"id": "A", "text": "True"}, {"id": "B", "text": "False"}, {"id": "C", "text": "Tidak bisa ditentukan"}, {"id": "D", "text": "Benar hanya untuk semua x"}], "answer": "A", "explanation": "Ada bilangan bulat, misalnya 3, yang kuadratnya 9; -3 juga memenuhi."},
        {"id": "step-3", "type": "material", "badge": "Negasi Kuantor", "title": "Menyangkal Pernyataan Berkuantor", "content_blocks": [
            {"type": "paragraph", "text": "Untuk menegasikan kuantor, tukar universal dengan eksistensial (atau sebaliknya), lalu negasikan predikatnya. Negasi dari 'semua memenuhi' berarti 'ada yang tidak memenuhi'."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-negasi.svg", "alt": "Catatan materi: negasi kuantor."},
            {"type": "callout", "title": "Hindari salah tafsir", "items": ["'Tidak semua' berarti ada setidaknya satu yang tidak memenuhi, bukan berarti tidak ada yang memenuhi.", "'Tidak ada yang memenuhi' berarti setiap anggota tidak memenuhi predikat.", "Kuantor dan negasi predikat sama-sama berubah saat negasi dipindahkan ke dalam kalimat."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Negasi dari 'semua mahasiswa hadir' adalah...", "choices": [{"id": "A", "text": "Tidak ada mahasiswa yang hadir"}, {"id": "B", "text": "Ada mahasiswa yang tidak hadir"}, {"id": "C", "text": "Semua mahasiswa tidak hadir"}, {"id": "D", "text": "Ada mahasiswa yang hadir"}], "answer": "B", "explanation": "Negasi kuantor universal menjadi eksistensial dan predikatnya dinegasikan: ada mahasiswa yang tidak hadir."},
        {"id": "step-5", "type": "material", "badge": "Translasi", "title": "Mengubah Kalimat Menjadi Notasi", "content_blocks": [
            {"type": "paragraph", "text": "Saat menerjemahkan kalimat, tentukan domain dan predikat terlebih dahulu. Untuk kalimat tentang kelompok tertentu, gunakan implikasi pada bentuk universal dan konjungsi pada bentuk eksistensial."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-translasi.svg", "alt": "Catatan materi: translasi kalimat ke notasi kuantor."},
            {"type": "callout", "title": "Pola translasi", "items": ["'Semua A adalah B': FOR ALL x, A(x) -> B(x).", "'Ada A yang B': THERE EXISTS x, A(x) AND B(x).", "'Ada A yang bukan B': THERE EXISTS x, A(x) AND NOT B(x).", "Perhatikan kata 'semua', 'ada', dan 'tidak' karena menentukan kuantor serta operatornya."]},
        ]},
        {"id": "step-6", "type": "quiz", "badge": "Latihan 3", "question": "Notasi untuk 'ada bilangan bulat yang lebih kecil dari nol' adalah...", "choices": [{"id": "A", "text": "FOR ALL x in Z, x < 0"}, {"id": "B", "text": "THERE EXISTS x in Z, x < 0"}, {"id": "C", "text": "THERE EXISTS x in Z, x >= 0"}, {"id": "D", "text": "FOR ALL x in Z, x >= 0"}], "answer": "B", "explanation": "Kata 'ada' memakai kuantor eksistensial; domainnya bilangan bulat dan predikatnya x < 0."},
    ]},
    "matdis-kuantor-bersarang": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Kuantor Ganda", "title": "Membaca Kuantor Bersarang", "content_blocks": [
            {"type": "paragraph", "text": "Kuantor bersarang adalah pernyataan yang memakai lebih dari satu kuantor. Bacalah dari kiri ke kanan dan perhatikan cakupan masing-masing kuantor serta domain variabelnya."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-bersarang-dasar.svg", "alt": "Catatan materi: membaca kuantor bersarang."},
            {"type": "callout", "title": "Urutan kuantor itu penting", "items": ["FOR ALL x THERE EXISTS y tidak selalu setara dengan THERE EXISTS y FOR ALL x.", "Pada bentuk pertama, nilai y dapat bergantung pada x.", "Pada bentuk kedua, satu nilai y harus memenuhi semua nilai x."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Pada bilangan bulat, mana yang benar: 'untuk setiap x ada y sehingga y > x'?", "choices": [{"id": "A", "text": "FOR ALL x THERE EXISTS y, y > x"}, {"id": "B", "text": "THERE EXISTS y FOR ALL x, y > x"}, {"id": "C", "text": "FOR ALL y THERE EXISTS x, y > x"}, {"id": "D", "text": "THERE EXISTS x FOR ALL y, y > x"}], "answer": "A", "explanation": "Untuk setiap bilangan bulat x, pilih y = x + 1. Nilai y boleh berbeda mengikuti x."},
        {"id": "step-3", "type": "material", "badge": "Contoh dan Urutan", "title": "Membandingkan Dua Urutan", "content_blocks": [
            {"type": "paragraph", "text": "Gunakan contoh konkret untuk menguji apakah urutan kuantor benar-benar menyatakan hal yang sama. Pada domain bilangan bulat, setiap bilangan punya bilangan yang lebih besar, tetapi tidak ada satu bilangan bulat yang lebih besar dari semua bilangan bulat."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-bersarang-urutan.svg", "alt": "Catatan materi: perbedaan urutan kuantor."},
            {"type": "callout", "title": "Strategi memeriksa kebenaran", "items": ["Untuk membuktikan universal, periksa setiap anggota domain atau gunakan argumen umum.", "Untuk membuktikan eksistensial, berikan satu contoh yang memenuhi.", "Untuk menyangkal universal, berikan contoh penyangkal; untuk menyangkal eksistensial, tunjukkan tidak ada contoh yang memenuhi."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Apa makna THERE EXISTS y FOR ALL x, P(x, y)?", "choices": [{"id": "A", "text": "Untuk setiap x, boleh memilih y yang berbeda"}, {"id": "B", "text": "Ada satu y yang memenuhi P untuk setiap x"}, {"id": "C", "text": "Tidak ada x yang memenuhi P"}, {"id": "D", "text": "Untuk setiap y ada x yang memenuhi P"}], "answer": "B", "explanation": "Kuantor eksistensial berada di luar, jadi satu nilai y harus berlaku untuk semua x."},
        {"id": "step-5", "type": "material", "badge": "Negasi Bersarang", "title": "Menegasikan Beberapa Kuantor", "content_blocks": [
            {"type": "paragraph", "text": "Negasikan kuantor satu per satu dari luar ke dalam: setiap FOR ALL berubah menjadi THERE EXISTS, setiap THERE EXISTS berubah menjadi FOR ALL, dan predikat akhirnya dinegasikan."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/kuantor-bersarang-negasi.svg", "alt": "Catatan materi: negasi kuantor bersarang."},
            {"type": "callout", "title": "Cek hasil negasi", "items": ["Tukar semua kuantor di dalam pernyataan.", "Jangan mengubah urutan kuantor saat menegasikan.", "Negasikan predikat setelah seluruh kuantor ditukar."]},
        ]},
        {"id": "step-6", "type": "quiz", "badge": "Latihan 3", "question": "Negasi dari FOR ALL x THERE EXISTS y, P(x, y) adalah...", "choices": [{"id": "A", "text": "FOR ALL x FOR ALL y, NOT P(x, y)"}, {"id": "B", "text": "THERE EXISTS x FOR ALL y, NOT P(x, y)"}, {"id": "C", "text": "THERE EXISTS x THERE EXISTS y, NOT P(x, y)"}, {"id": "D", "text": "FOR ALL x THERE EXISTS y, NOT P(x, y)"}], "answer": "B", "explanation": "Kuantor universal pertama menjadi eksistensial, kuantor eksistensial kedua menjadi universal, lalu P dinegasikan."},
    ]},
    "matdis-relasi": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Aturan Dasar", "title": "Aturan Inferensi Proposisional", "content_blocks": [
            {"type": "paragraph", "text": "Argumen terdiri dari premis dan kesimpulan. Aturan inferensi adalah pola valid yang menunjukkan bahwa kesimpulan mengikuti premis."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/inferensi-proposisi.svg", "alt": "Catatan aturan inferensi logika proposisi."},
            {"type": "callout", "title": "Ingat", "items": ["Modus Ponens dan Modus Tollens adalah pola dasar untuk implikasi.", "Cocokkan susunan premis dengan aturan sebelum menarik kesimpulan.", "Argumen valid jika premis-premisnya mengimplikasikan kesimpulan."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Dari p implies q dan p, kesimpulan apa yang sah?", "choices": [{"id": "A", "text": "NOT p"}, {"id": "B", "text": "NOT q"}, {"id": "C", "text": "q"}, {"id": "D", "text": "p AND NOT q"}], "answer": "C", "explanation": "Ini bentuk Modus Ponens: p implies q, p, maka q."},
        {"id": "step-3", "type": "material", "badge": "Validitas Argumen", "title": "Kenali Kekeliruan Penalaran", "content_blocks": [
            {"type": "paragraph", "text": "Tidak semua kesimpulan yang terasa masuk akal mengikuti premis secara logis. Dua pola berikut sering tertukar dengan aturan yang valid."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/inferensi-kekeliruan.svg", "alt": "Catatan tentang validitas argumen dan kekeliruan inferensi."},
            {"type": "callout", "title": "Uji argumen", "items": ["Ubah kalimat menjadi bentuk simbolik.", "Cek apakah bentuknya cocok dengan aturan valid.", "Jika perlu, gunakan tabel kebenaran untuk memastikan bentuk argumen selalu benar."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Dari p implies q dan q, bolehkah kita menyimpulkan p?", "choices": [{"id": "A", "text": "Ya, dengan Modus Ponens"}, {"id": "B", "text": "Ya, dengan Modus Tollens"}, {"id": "C", "text": "Tidak, ini kekeliruan mengiyakan konsekuen"}, {"id": "D", "text": "Tidak, karena p dan q selalu salah"}], "answer": "C", "explanation": "Kesimpulan itu tidak valid: q mungkin benar karena alasan lain, meskipun p salah."},
    ]},
    "matdis-fungsi": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Aturan Kuantor", "title": "Aturan Inferensi Logika Predikat", "content_blocks": [
            {"type": "paragraph", "text": "Aturan inferensi predikat memakai kuantor untuk menarik kesimpulan tentang anggota domain. Empat aturan berikut menghubungkan pernyataan umum atau keberadaan dengan individu tertentu."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/inferensi-predikat.svg", "alt": "Catatan aturan instansiasi dan generalisasi kuantor."},
            {"type": "callout", "title": "Gunakan konstanta dengan hati-hati", "items": ["Instansiasi universal berlaku untuk anggota domain tertentu mana pun.", "Generalisasi universal hanya sah jika contoh yang dipakai benar-benar sembarang.", "Instansiasi eksistensial memperkenalkan saksi baru, bukan nama individu yang sudah ditentukan."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Dari FOR ALL x P(x), kesimpulan mana yang sah untuk anggota domain a?", "choices": [{"id": "A", "text": "P(a)"}, {"id": "B", "text": "NOT P(a)"}, {"id": "C", "text": "THERE EXISTS x NOT P(x)"}, {"id": "D", "text": "P(x) hanya untuk satu x"}], "answer": "A", "explanation": "Instansiasi universal membolehkan kita menerapkan P pada setiap anggota tertentu a dalam domain."},
        {"id": "step-3", "type": "material", "badge": "Aturan Gabungan", "title": "Modus Ponens Universal", "content_blocks": [
            {"type": "paragraph", "text": "Modus Ponens Universal menggabungkan instansiasi universal dan Modus Ponens: terapkan aturan umum pada individu tertentu, lalu gunakan premis tentang individu itu."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/inferensi-modus-ponens-universal.svg", "alt": "Catatan Modus Ponens Universal dengan contoh."},
            {"type": "callout", "title": "Urutan langkah", "items": ["Dari FOR ALL x (P(x) implies Q(x)), ambil P(a) implies Q(a).", "Gabungkan dengan P(a) menggunakan Modus Ponens.", "Kesimpulannya Q(a)."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Semua mahasiswa yang lulus sudah mengerjakan tugas. Ani lulus. Kesimpulan apa yang mengikuti?", "choices": [{"id": "A", "text": "Ani tidak mengerjakan tugas"}, {"id": "B", "text": "Ani mengerjakan tugas"}, {"id": "C", "text": "Semua orang bernama Ani lulus"}, {"id": "D", "text": "Tidak ada mahasiswa yang mengerjakan tugas"}], "answer": "B", "explanation": "Terapkan premis universal pada Ani, lalu gunakan Modus Ponens bersama premis bahwa Ani lulus."},
    ]},
    "matdis-direct-proof": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Metode Langsung", "title": "Menyusun Direct Proof", "content_blocks": [
            {"type": "paragraph", "text": "Dalam bukti langsung, mulai dari asumsi pada teorema dan turunkan kesimpulan menggunakan definisi, aksioma, aturan inferensi, atau hasil yang telah dibuktikan."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/direct-proof.svg", "alt": "Catatan langkah Direct Proof dan contoh bilangan ganjil."},
            {"type": "callout", "title": "Untuk teorema universal", "items": ["Ambil satu anggota domain sembarang.", "Asumsikan bagian jika (hipotesis) benar, lalu tunjukkan maka (kesimpulan) benar.", "Jelaskan alasan tiap langkah sampai kesimpulan terbukti."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Untuk membuktikan 'jika n ganjil maka n kuadrat ganjil' secara langsung, asumsi awal yang tepat adalah...", "choices": [{"id": "A", "text": "Misalkan n = 2k untuk bilangan bulat k"}, {"id": "B", "text": "Misalkan n = 2k + 1 untuk bilangan bulat k"}, {"id": "C", "text": "Misalkan n kuadrat ganjil"}, {"id": "D", "text": "Misalkan n bilangan prima"}], "answer": "B", "explanation": "Definisi bilangan ganjil menyatakan n = 2k + 1 untuk suatu bilangan bulat k. Dari bentuk ini kita turunkan bahwa n kuadrat ganjil."},
        {"id": "step-3", "type": "material", "badge": "Kasus Khusus", "title": "Bukti Trivial dan Vacuous", "content_blocks": [
            {"type": "paragraph", "text": "Kadang sebuah implikasi dapat dibuktikan langsung karena kesimpulannya sudah benar, atau karena hipotesisnya salah. Keduanya adalah kasus khusus pembuktian pernyataan berkondisi."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/direct-proof-special.svg", "alt": "Catatan bukti trivial, vacuous, dan istilah teorema."},
            {"type": "callout", "title": "Istilah dalam bukti", "items": ["Teorema adalah pernyataan yang dibuktikan; lemma adalah hasil bantu.", "Corollary mengikuti langsung dari teorema.", "Conjecture adalah dugaan yang belum memiliki bukti atau sanggahan."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Jika hipotesis P pada pernyataan P implies Q diketahui salah, jenis bukti khusus apa yang menunjukkan implikasi itu benar?", "choices": [{"id": "A", "text": "Bukti vacuous"}, {"id": "B", "text": "Bukti trivial"}, {"id": "C", "text": "Kontradiksi"}, {"id": "D", "text": "Kontraposisi"}], "answer": "A", "explanation": "Implikasi dengan hipotesis salah selalu benar; ini disebut bukti vacuous."},
    ]},
    "matdis-indirect-proof": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Kontraposisi", "title": "Proof by Contraposition", "content_blocks": [
            {"type": "paragraph", "text": "Untuk membuktikan pernyataan jika P maka Q, kita boleh membuktikan kontraposisinya: jika bukan Q maka bukan P. Keduanya ekuivalen secara logika."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/indirect-contraposition.svg", "alt": "Catatan metode kontraposisi dengan contoh bilangan ganjil."},
            {"type": "callout", "title": "Pilih kontraposisi saat lebih mudah", "items": ["Tulis NOT Q implies NOT P dengan urutan dan negasi yang tepat.", "Asumsikan NOT Q, lalu gunakan bukti langsung untuk memperoleh NOT P.", "Bukti ini tetap membuktikan pernyataan awal karena kontraposisi ekuivalen dengannya."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Kontraposisi dari 'jika 3n + 2 ganjil, maka n ganjil' adalah...", "choices": [{"id": "A", "text": "Jika n ganjil, maka 3n + 2 ganjil"}, {"id": "B", "text": "Jika n genap, maka 3n + 2 genap"}, {"id": "C", "text": "Jika 3n + 2 genap, maka n ganjil"}, {"id": "D", "text": "Jika n genap, maka 3n + 2 ganjil"}], "answer": "B", "explanation": "Negasikan kesimpulan dan hipotesis, lalu tukar urutannya: jika n genap, maka 3n + 2 genap."},
        {"id": "step-3", "type": "material", "badge": "Kontradiksi", "title": "Proof by Contradiction", "content_blocks": [
            {"type": "paragraph", "text": "Untuk membuktikan P dengan kontradiksi, andaikan kebalikan NOT P benar. Jika asumsi itu menghasilkan dua pernyataan yang saling bertentangan, asumsi awal tidak mungkin benar sehingga P terbukti."},
            {"type": "image", "is_note": True, "src": "/static/learning/notes/indirect-contradiction.svg", "alt": "Catatan proof by contradiction dengan contoh akar dua irasional."},
            {"type": "callout", "title": "Tunjukkan pertentangannya", "items": ["Mulai dari negasi pernyataan yang ingin dibuktikan.", "Turunkan kontradiksi yang jelas, misalnya suatu bilangan sekaligus genap dan ganjil.", "Jelaskan mengapa kontradiksi itu menolak asumsi awal."]},
        ]},
        {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Langkah pertama proof by contradiction untuk membuktikan P adalah...", "choices": [{"id": "A", "text": "Mengasumsikan P salah (NOT P)"}, {"id": "B", "text": "Mengasumsikan P benar"}, {"id": "C", "text": "Membuktikan Q tanpa premis"}, {"id": "D", "text": "Mengganti P dengan Q"}], "answer": "A", "explanation": "Metode kontradiksi dimulai dengan mengasumsikan negasi dari pernyataan yang hendak dibuktikan, lalu menunjukkan asumsi itu menimbulkan kontradiksi."},
    ]},

}


def _build_matdis1_course():
    """Bangun objek Course, Topic, Lesson, dan Step dari data deklaratif."""
    topics = []
    for raw_topic in RAW_TOPICS:
        lessons = []
        for raw_lesson in raw_topic["lessons"]:
            details = RAW_LESSONS.get(raw_lesson["id"], {})
            steps = [
                Step(
                    id=raw_step["id"],
                    type=raw_step["type"],
                    badge=raw_step.get("badge", ""),
                    title=raw_step.get("title"),
                    content_blocks=raw_step.get("content_blocks"),
                    question=raw_step.get("question"),
                    choices=raw_step.get("choices"),
                    answer=raw_step.get("answer"),
                    explanation=raw_step.get("explanation"),
                )
                for raw_step in details.get("steps", [])
            ]
            lessons.append(Lesson(
                id=raw_lesson["id"],
                title=raw_lesson["title"],
                duration=raw_lesson["duration"],
                summary=raw_lesson["summary"],
                xp_reward=details.get("xp_reward", 50),
                is_locked=raw_lesson.get("is_locked", True),
                steps=steps,
                topic_id=raw_topic["id"],
                topic_title=raw_topic["title"],
                course_id="matdis1",
            ))
        topics.append(Topic(
            id=raw_topic["id"],
            title=raw_topic["title"],
            description=raw_topic["description"],
            badge=raw_topic["badge"],
            lessons=lessons,
        ))

    return Course(
        id="matdis1",
        name="Matematika Diskrit 1",
        code="CSGE601010",
        icon="📐",
        description="Pelajari logika proposisi, logika predikat, aturan inferensi, dan metode pembuktian.",
        topics=topics,
    )


course_matdis1 = _build_matdis1_course()
