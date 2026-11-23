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
            {"id": "matdis-set-basics", "title": "Kuantor", "duration": "8 menit", "summary": "Mengenal konsep kuantor universal (semua) dan eksistensial (ada/sebagian).", "is_locked": True},
            {"id": "matdis-set-basics", "title": "Kuantor Bersarang", "duration": "8 menit", "summary": "Memahami pernyataan yang mengandung lebih dari satu kuantor (bersarang).", "is_locked": True},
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
            {"id": "matdis-pencacahan", "title": "Direct Proof", "duration": "8 menit", "summary": "Membuktikan kebenaran pernyataan secara langsung dari asumsi ke kesimpulan.", "is_locked": True},
            {"id": "matdis-pencacahan", "title": "Indirect Proof", "duration": "8 menit", "summary": "Membuktikan kebenaran pernyataan secara tidak langsung (kontraposisi/kontradiksi).", "is_locked": True},
        ],
    },
]


RAW_LESSONS = {
    "matdis-prop-logic": {
        "xp_reward": 50,
        "steps": [
            {"id": "step-1", "type": "material", "badge": "Konsep Dasar", "title": "Apa Itu Proposisi?", "content_blocks": [
                {"type": "paragraph", "text": "<strong>Proposisi</strong> adalah kalimat deklaratif yang mempunyai tepat satu nilai kebenaran: benar (True) atau salah (False). Pertanyaan, perintah, dan kalimat terbuka seperti <code>x &gt; 3</code> belum menjadi proposisi."},
                {"type": "callout", "title": "Contoh", "items": ["<code>2 + 3 = 5</code> adalah proposisi benar.", "<code>Jakarta adalah ibu kota Australia</code> adalah proposisi salah.", "<code>Jam berapa sekarang?</code> bukan proposisi karena berupa pertanyaan."]},
            ]},
            {"id": "step-2", "type": "quiz", "badge": "Latihan 1", "question": "Pernyataan manakah yang merupakan proposisi?", "choices": [{"id": "A", "text": "Tolong tutup pintu."}, {"id": "B", "text": "Bulan November memiliki 30 hari."}, {"id": "C", "text": "Berapa hasil 15 × 4?"}, {"id": "D", "text": "x − 5 > 0"}], "answer": "B", "explanation": "B adalah kalimat deklaratif dengan nilai kebenaran yang pasti."},
            {"id": "step-3", "type": "material", "badge": "Operator Logika", "title": "Operator Logika", "content_blocks": [
                {"type": "paragraph", "text": "Proposisi dapat digabungkan dengan operator logika. Negasi membalik nilai, konjungsi mensyaratkan keduanya benar, sedangkan disjungsi cukup salah satu benar."},
                {"type": "code", "code": "¬p  : NOT p\np ∧ q: p AND q\np ∨ q: p OR q\np → q: (NOT p) OR q"},
                {"type": "callout", "title": "Implikasi", "items": ["<code>p → q</code> hanya salah saat p benar dan q salah.", "Jika p salah, implikasi bernilai benar (vacuous truth)."]},
            ]},
            {"id": "step-4", "type": "quiz", "badge": "Latihan 2", "question": "Jika p = True dan q = False, nilai p AND (NOT q) adalah…", "choices": [{"id": "A", "text": "True"}, {"id": "B", "text": "False"}, {"id": "C", "text": "Tidak dapat ditentukan"}, {"id": "D", "text": "Sama dengan q"}], "answer": "A", "explanation": "NOT q bernilai True, sehingga True AND True menghasilkan True."},
            {"id": "step-5", "type": "material", "badge": "Tabel Kebenaran", "title": "Membaca Tabel Kebenaran", "content_blocks": [
                {"type": "paragraph", "text": "Tabel kebenaran mencantumkan hasil ekspresi untuk seluruh kombinasi nilai proposisi. Untuk dua proposisi terdapat <code>2² = 4</code> baris."},
                {"type": "code", "code": "p     q     p → q\nTrue  True  True\nTrue  False False\nFalse True  True\nFalse False True"},
            ]},
            {"id": "step-6", "type": "quiz", "badge": "Latihan 3", "question": "Jika p = False dan q = False, nilai p → q adalah…", "choices": [{"id": "A", "text": "False"}, {"id": "B", "text": "True"}, {"id": "C", "text": "Tidak terdefinisi"}, {"id": "D", "text": "Bergantung pada p"}], "answer": "B", "explanation": "Implikasi hanya salah ketika p benar dan q salah."},
        ],
    },
    "matdis-predikat": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Predikat", "title": "Kalimat Terbuka", "content_blocks": [
            {"type": "paragraph", "text": "<strong>Predikat</strong> adalah kalimat yang nilai kebenarannya bergantung pada variabel. Misalnya <code>P(x): x &gt; 0</code>; setelah x ditentukan, P(x) menjadi proposisi."},
            {"type": "code", "code": "P(2): 2 > 0  → True\nP(-1): -1 > 0 → False"},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan", "question": "Untuk P(x): x adalah bilangan genap, manakah nilai P(5)?", "choices": [{"id": "A", "text": "True"}, {"id": "B", "text": "False"}, {"id": "C", "text": "Keduanya"}, {"id": "D", "text": "Tidak punya nilai"}], "answer": "B", "explanation": "5 bukan bilangan genap."},
        {"id": "step-3", "type": "material", "badge": "Kuantor", "title": "Universal dan Eksistensial", "content_blocks": [
            {"type": "paragraph", "text": "Kuantor universal <code>∀</code> berarti 'untuk setiap', sedangkan kuantor eksistensial <code>∃</code> berarti 'ada setidaknya satu'. Domain pembicaraan harus ditentukan."},
            {"type": "callout", "title": "Contoh", "items": ["<code>∀x ∈ ℤ, x + 0 = x</code> benar.", "<code>∃x ∈ ℤ, x² = 2</code> salah karena tidak ada bilangan bulat yang kuadratnya 2."]},
        ]},
    ]},
    "matdis-set-basics": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Konsep Dasar", "title": "Pengertian Himpunan", "content_blocks": [
            {"type": "paragraph", "text": "<strong>Himpunan</strong> adalah kumpulan objek berbeda yang terdefinisi dengan jelas. Objeknya disebut anggota. Contoh: <code>A = {1, 2, 3}</code>."},
            {"type": "code", "code": "2 ∈ A   # 2 anggota A\n5 ∉ A   # 5 bukan anggota A\n{1, 2} ⊆ A  # subset dari A"},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan", "question": "Jika A = {1, 2, 3} dan B = {3, 4}, maka A ∩ B adalah…", "choices": [{"id": "A", "text": "{1, 2, 3, 4}"}, {"id": "B", "text": "{3}"}, {"id": "C", "text": "{1, 2}"}, {"id": "D", "text": "∅"}], "answer": "B", "explanation": "Irisan berisi anggota yang terdapat di kedua himpunan; hanya 3."},
        {"id": "step-3", "type": "material", "badge": "Operasi", "title": "Gabungan dan Komplemen", "content_blocks": [
            {"type": "paragraph", "text": "Gabungan <code>A ∪ B</code> memuat anggota A atau B. Irisan <code>A ∩ B</code> memuat anggota keduanya. Komplemen <code>Aᶜ</code> memuat anggota semesta yang bukan anggota A."},
            {"type": "callout", "title": "Hukum De Morgan", "items": ["<code>(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ</code>", "<code>(A ∩ B)ᶜ = Aᶜ ∪ Bᶜ</code>"]},
        ]},
    ]},
    "matdis-relasi": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Relasi", "title": "Pasangan Berurutan", "content_blocks": [
            {"type": "paragraph", "text": "Relasi dari A ke B adalah himpunan bagian dari <code>A × B</code>. Pasangan <code>(a, b)</code> menunjukkan bahwa a berelasi dengan b."},
            {"type": "code", "code": "A = {1, 2}\nR = {(1, 1), (2, 2), (1, 2)}"},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan", "question": "Pada himpunan A = {1, 2}, relasi R = {(1,1), (2,2)} memiliki sifat…", "choices": [{"id": "A", "text": "Refleksif pada A"}, {"id": "B", "text": "Tidak refleksif"}, {"id": "C", "text": "Tidak memiliki pasangan"}, {"id": "D", "text": "Bukan relasi"}], "answer": "A", "explanation": "Setiap anggota A berpasangan dengan dirinya sendiri."},
        {"id": "step-3", "type": "material", "badge": "Sifat Relasi", "title": "Refleksif, Simetris, Transitif", "content_blocks": [
            {"type": "callout", "title": "Tiga sifat penting", "items": ["Refleksif: setiap <code>a</code> memenuhi <code>aRa</code>.", "Simetris: jika <code>aRb</code>, maka <code>bRa</code>.", "Transitif: jika <code>aRb</code> dan <code>bRc</code>, maka <code>aRc</code>."]},
        ]},
    ]},
    "matdis-fungsi": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Fungsi", "title": "Pemetaan dari Domain", "content_blocks": [
            {"type": "paragraph", "text": "Fungsi <code>f: A → B</code> memasangkan setiap anggota domain A dengan tepat satu anggota kodomain B. Hasil pemetaan yang benar-benar muncul disebut range."},
            {"type": "callout", "title": "Jenis Fungsi", "items": ["Injektif: input berbeda menghasilkan output berbeda.", "Surjektif: setiap anggota kodomain menjadi hasil.", "Bijektif: sekaligus injektif dan surjektif."]},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan", "question": "Jika f(x) = 2x + 1, berapakah f(3)?", "choices": [{"id": "A", "text": "5"}, {"id": "B", "text": "6"}, {"id": "C", "text": "7"}, {"id": "D", "text": "8"}], "answer": "C", "explanation": "f(3) = 2(3) + 1 = 7."},
        {"id": "step-3", "type": "material", "badge": "Komposisi", "title": "Komposisi Fungsi", "content_blocks": [
            {"type": "paragraph", "text": "Komposisi <code>(g ∘ f)(x)</code> berarti memasukkan hasil f ke dalam g, yaitu <code>g(f(x))</code>. Urutan pengerjaan dimulai dari fungsi paling dalam."},
            {"type": "code", "code": "f(x) = x + 1\ng(x) = 2x\n(g ∘ f)(3) = g(4) = 8"},
        ]},
    ]},
    "matdis-pencacahan": {"steps": [
        {"id": "step-1", "type": "material", "badge": "Aturan Dasar", "title": "Aturan Penjumlahan dan Perkalian", "content_blocks": [
            {"type": "paragraph", "text": "Aturan penjumlahan dipakai untuk pilihan yang saling lepas (pilih A atau B). Aturan perkalian dipakai untuk tahapan berurutan (lakukan A lalu B)."},
            {"type": "code", "code": "3 pilihan minuman dan 2 pilihan ukuran\nBanyak kombinasi = 3 × 2 = 6"},
        ]},
        {"id": "step-2", "type": "quiz", "badge": "Latihan", "question": "Ada 4 baju dan 3 celana. Berapa pasangan pakaian yang dapat dipilih?", "choices": [{"id": "A", "text": "7"}, {"id": "B", "text": "12"}, {"id": "C", "text": "16"}, {"id": "D", "text": "24"}], "answer": "B", "explanation": "Untuk setiap baju ada 3 pilihan celana, jadi 4 × 3 = 12."},
        {"id": "step-3", "type": "material", "badge": "Permutasi dan Kombinasi", "title": "Urutan Penting atau Tidak?", "content_blocks": [
            {"type": "paragraph", "text": "Permutasi menghitung susunan saat urutan penting. Kombinasi menghitung pemilihan saat urutan tidak penting."},
            {"type": "code", "code": "Permutasi: P(n,r) = n! / (n-r)!\nKombinasi: C(n,r) = n! / (r!(n-r)!)"},
        ]},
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