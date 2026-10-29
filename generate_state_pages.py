"""
Phase 1: SEO Overhaul for 16 State Pages
Transforms each state page with unique content per the plan.
KL already done manually - this handles the remaining 15.
"""

import re
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# STATE DATA - All 15 remaining states (KL done manually)
# ============================================================

STATES = {
    "selangor": {
        "name": "Selangor",
        "state": "Selangor",
        "tier": 1,  # 1=Lembah Klang, 2=Semenanjung, 3=Sabah/Sarawak/Labuan
        "delivery_time": "ikut slot bertulis",
        "delivery_cost": "RM50",
        "distance": "~15 km (Shah Alam)",
        "lat": "3.0738",
        "lng": "101.5183",
        "population": "6.5 juta",
        "meta_title": "Sewa Katil Hospital Selangor | Penghantaran Seluruh Selangor (2026)",
        "meta_desc": "Sewa katil hospital di Selangor dari RM150/bulan. Penghantaran ke Shah Alam, PJ, Subang Jaya, Klang. Tanpa deposit, pemasangan ikut sebut harga. ☎ 011-2879 9609",
        "hero_subtitle": "Penghantaran ke seluruh Selangor. Slot disahkan secara bertulis. Tanpa Deposit.",
        "intro_paragraphs": [
            "Selangor merupakan negeri terpadat di Malaysia dengan lebih 6.5 juta penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Gudang kami di Batu Caves terletak strategik di sempadan KL-Selangor, kami hantar ke Shah Alam, PJ, Subang Jaya, Klang, Kajang dan seluruh Selangor, dengan slot penghantaran disahkan secara bertulis."
        ],
        "hospitals": [
            ("Hospital Shah Alam", "Persiaran Kayangan, Seksyen 7, Shah Alam", "ikut slot bertulis"),
            ("Hospital Tengku Ampuan Rahimah Klang", "Jalan Langat, Klang", "ikut slot bertulis"),
            ("Sunway Medical Centre", "Jalan Lagoon Selatan, Subang Jaya", "ikut slot bertulis"),
            ("Columbia Asia Hospital PJ", "Jalan 13/6, Seksyen 13, PJ", "ikut slot bertulis"),
            ("KPJ Selangor Specialist Hospital", "Lot 1, Seksyen 16, Shah Alam", "ikut slot bertulis"),
        ],
        "testimonials": [
            ("Puan Aishah", "A", "Kota Kemuning, Shah Alam", "Ayah saya baru discharge dari Hospital Shah Alam, perlukan katil hospital segera. Hubungi pagi, petang dah sampai. Sangat cepat dan profesional!"),
            ("En. Hafiz", "H", "Setia Alam, Shah Alam", "Sewa katil untuk mak yang stroke. Staff ajar cara guna dengan teliti. Harga berpatutan dan tak ada deposit. Highly recommend!"),
            ("Cik Nurul", "N", "Seksyen 7, Shah Alam", "Dah 6 bulan sewa untuk jaga nenek. Katil berkualiti, servis maintain pun bagus. Setiap kali ada masalah, technician datang hari yang sama."),
        ],
        "coverage_areas": ["Shah Alam", "Petaling Jaya", "Subang Jaya", "Klang", "Kajang", "Bangi", "Puchong", "Rawang", "Cyberjaya", "Sepang", "Kuala Selangor", "Sabak Bernam"],
        "cities": [
            ("Shah Alam", "shah-alam"), ("Petaling Jaya", "petaling-jaya"), ("Subang Jaya", "subang-jaya"),
            ("Klang", "klang"), ("Kajang", "kajang"), ("Bangi", "bangi"), ("Puchong", "puchong"),
            ("Rawang", "rawang"), ("Cyberjaya", "cyberjaya"), ("Sepang", "sepang"),
            ("Kuala Selangor", "kuala-selangor"), ("Sabak Bernam", "sabak-bernam"),
            ("Ampang", "ampang"), ("Gombak", "gombak"), ("Serdang", "serdang"),
            ("Selayang", "selayang"), ("Damansara", "damansara"), ("Banting", "banting"),
        ],
        "nearby_states": [
            ("Kuala Lumpur", "kuala-lumpur", "Penghantaran ikut slot"),
            ("Putrajaya", "putrajaya", "Penghantaran ikut slot"),
            ("Negeri Sembilan", "negeri-sembilan", "Penghantaran ikut slot"),
            ("Perak", "perak", "Penghantaran ikut slot"),
            ("Pahang", "pahang", "Penghantaran ikut slot"),
        ],
        "why_us_descriptions": [
            "Gudang di Batu Caves - hantar ke Shah Alam, PJ, Klang ikut slot bertulis",
            "Penduduk Selangor tak perlu bayar deposit. Terus sewa dari RM150/bulan sahaja",
            "Pasukan kami pasang di rumah, kondo atau apartment di Selangor, jika disenaraikan dalam sebut harga",
            "Boleh sewa sebulan sahaja. Pemulangan ikut terma sewa bertulis",
            "Hotline kecemasan 24 jam untuk semua pelanggan di Selangor",
            "Technician datang ke rumah anda di Selangor untuk repair, ikut terma sewa bertulis",
        ],
        "faq": [
            ("Berapa harga sewa katil hospital di Selangor?", "Harga sewa katil hospital di Selangor bermula dari <strong>RM150/bulan</strong> untuk katil 2 fungsi manual. Katil 3 fungsi manual dari RM250/bulan. Tiada deposit diperlukan."),
            ("Berapa lama penghantaran katil hospital ke Selangor?", "Gudang kami di Batu Caves memudahkan akses ke Shah Alam, PJ, Klang dan Kajang. Penghantaran hari yang sama mungkin boleh untuk sesetengah pesanan, selepas stok, poskod, akses, bayaran dan slot disahkan secara bertulis."),
            ("Kawasan mana di Selangor yang anda cover?", "Kami cover <strong>seluruh Selangor</strong> termasuk Shah Alam, Petaling Jaya, Subang Jaya, Klang, Kajang, Bangi, Puchong, Rawang, Cyberjaya, Sepang, Kuala Selangor dan Sabak Bernam. Untuk kawasan luar bandar Selangor, sila hubungi untuk pengesahan masa penghantaran."),
            ("Hospital mana di Selangor yang pesakit anda biasa discharge dari?", "Kami kerap menerima tempahan dari pesakit yang discharge dari <strong>Hospital Shah Alam</strong>, Hospital Tengku Ampuan Rahimah Klang, Sunway Medical Centre, Columbia Asia PJ dan KPJ Selangor. Penghantaran hari yang sama mungkin boleh untuk sesetengah pesanan, selepas stok, poskod, akses, bayaran dan slot disahkan secara bertulis."),
            ("Boleh hantar ke kawasan baru macam Cyberjaya dan Puchong?", "Ya, kami cover <strong>semua kawasan baru di Selangor</strong> termasuk Cyberjaya, Puchong, Setia Alam, Kota Kemuning, Rawang dan Bangi. Kawasan-kawasan ini mudah diakses dari gudang kami, dan slot penghantaran disahkan secara bertulis."),
        ],
        "gallery_alts": [
            "Katil hospital 2 fungsi dipasang di rumah pelanggan di Shah Alam",
            "Penghantaran katil hospital ke apartment di Petaling Jaya",
            "Setup katil hospital untuk warga emas di Subang Jaya",
            "Pemasangan katil hospital 3 fungsi di kondo Klang",
            "Katil hospital untuk pesakit stroke di Kajang",
            "Penghantaran katil hospital ke Bangi",
            "Katil hospital dengan side rails untuk keselamatan pesakit di Puchong",
            "Pemasangan katil hospital di rumah teres Rawang",
            "Katil hospital manual 2 fungsi siap dipasang di Cyberjaya",
            "Penghantaran katil hospital untuk pesakit post-surgery di Sepang",
            "Sewa katil hospital untuk home care di Gombak, Selangor",
            "Katil hospital dengan tilam ripple untuk cegah bedsore di Ampang",
        ],
        "condo_q": ("Boleh hantar ke kawasan baru macam Cyberjaya dan Puchong?", "Ya, kami cover <strong>semua kawasan baru di Selangor</strong> termasuk Cyberjaya, Puchong, Setia Alam, Kota Kemuning, Rawang dan Bangi. Kawasan-kawasan ini mudah diakses dari gudang kami, dan slot penghantaran disahkan secara bertulis."),
    },

    "johor": {
        "name": "Johor",
        "state": "Johor",
        "tier": 2,
        "delivery_time": "ikut slot bertulis",
        "delivery_cost": "RM80-120",
        "distance": "Partner logistik tempatan",
        "lat": "1.4927",
        "lng": "103.7414",
        "population": "4 juta",
        "meta_title": "Sewa Katil Hospital Johor | Penghantaran Seluruh Johor (2026)",
        "meta_desc": "Sewa katil hospital di Johor dari RM150/bulan. Penghantaran ke JB, Batu Pahat, Muar, Kluang. Tanpa deposit, pemasangan ikut sebut harga. ☎ 011-2879 9609",
        "hero_subtitle": "Penghantaran ke seluruh Johor. Dipercayai sejak 2016. Tanpa Deposit.",
        "intro_paragraphs": [
            "Johor merupakan negeri kedua terpadat di Malaysia dengan lebih 4 juta penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Johor Bahru, Iskandar Puteri, Batu Pahat, Muar, Kluang dan seluruh Johor, dengan slot penghantaran disahkan secara bertulis."
        ],
        "hospitals": [
            ("Hospital Sultanah Aminah", "Jalan Persiaran Abu Bakar Sultan, JB", "ikut slot bertulis"),
            ("KPJ Johor Specialist Hospital", "Jalan Abdul Samad, JB", "ikut slot bertulis"),
            ("Gleneagles Hospital Medini", "Iskandar Puteri, Johor", "ikut slot bertulis"),
            ("Columbia Asia Hospital JB", "Jalan Masai, JB", "ikut slot bertulis"),
            ("Hospital Enche' Besar Hajjah Khalsom", "Kluang, Johor", "ikut slot bertulis"),
        ],
        "testimonials": [
            ("En. Ahmad", "A", "Skudai, Johor Bahru", "First time sewa katil hospital. Proses mudah, harga berpatutan. Katil sampai on time dan staff sangat professional."),
            ("Puan Noraini", "N", "Iskandar Puteri, Johor", "Ayah stroke, perlukan katil 3 fungsi. Sangat puas hati dengan kualiti dan service. Recommend kepada semua."),
            ("Cik Melissa", "M", "Batu Pahat, Johor", "Staff sangat helpful explain semua fungsi katil. Penghantaran ke Batu Pahat pun smooth. Terima kasih!"),
        ],
        "coverage_areas": ["Johor Bahru", "Iskandar Puteri", "Skudai", "Pasir Gudang", "Kulai", "Batu Pahat", "Muar", "Kluang", "Pontian", "Segamat", "Mersing", "Kota Tinggi"],
        "cities": [
            ("Johor Bahru", "johor-bahru"), ("Iskandar Puteri", "iskandar-puteri"), ("Skudai", "skudai"),
            ("Pasir Gudang", "pasir-gudang"), ("Kulai", "kulai"), ("Batu Pahat", "batu-pahat"),
            ("Muar", "muar"), ("Kluang", "kluang"), ("Pontian", "pontian"),
            ("Segamat", "segamat"), ("Mersing", "mersing"), ("Kota Tinggi", "kota-tinggi"),
            ("Tangkak", "tangkak"), ("Senai", "senai"),
        ],
        "nearby_states": [
            ("Melaka", "melaka", "Penghantaran ikut slot"),
            ("Negeri Sembilan", "negeri-sembilan", "Penghantaran ikut slot"),
            ("Pahang", "pahang", "Penghantaran ikut slot"),
            ("Selangor", "selangor", "Penghantaran ikut slot"),
        ],
        "why_us_descriptions": [
            "Penghantaran ke JB dan seluruh Johor - slot disahkan secara bertulis",
            "Penduduk Johor tak perlu bayar deposit. Terus sewa dari RM150/bulan sahaja",
            "Pasukan kami pasang di rumah anda di Johor, jika disenaraikan dalam sebut harga",
            "Boleh sewa sebulan sahaja. Pemulangan ikut terma sewa bertulis",
            "Hotline kecemasan 24 jam untuk semua pelanggan di Johor",
            "Technician datang ke rumah anda di Johor untuk repair, ikut terma sewa bertulis",
        ],
        "faq": [
            ("Berapa harga sewa katil hospital di Johor?", "Harga sewa katil hospital di Johor bermula dari <strong>RM150/bulan</strong> untuk katil 2 fungsi manual. Katil 3 fungsi manual dari RM250/bulan. Tiada deposit diperlukan."),
            ("Berapa lama penghantaran katil hospital ke Johor?", "Kami hantar ke Johor Bahru dan sekitar, serta kawasan lain di Johor seperti Batu Pahat, Muar dan Kluang. Penghantaran hari yang sama mungkin boleh untuk sesetengah pesanan, selepas stok, poskod, akses, bayaran dan slot disahkan secara bertulis."),
            ("Kawasan mana di Johor yang anda cover?", "Kami cover <strong>seluruh Johor</strong> termasuk Johor Bahru, Iskandar Puteri, Skudai, Pasir Gudang, Kulai, Batu Pahat, Muar, Kluang, Pontian, Segamat, Mersing dan Kota Tinggi."),
            ("Hospital mana di Johor yang pesakit anda biasa discharge dari?", "Kami kerap menerima tempahan dari pesakit yang discharge dari <strong>Hospital Sultanah Aminah</strong>, KPJ Johor Specialist, Gleneagles Medini dan Columbia Asia JB. Penghantaran hari yang sama mungkin boleh untuk sesetengah pesanan, selepas stok, poskod, akses, bayaran dan slot disahkan secara bertulis."),
            ("Ada cawangan di Johor?", "Cawangan kami di Batu Caves, Kota Kinabalu dan Kuching. Penghantaran ke Johor diuruskan dari gudang utama kami, dan slot dan caj penghantaran disahkan secara bertulis untuk setiap pesanan."),
        ],
        "gallery_alts": [
            "Katil hospital 2 fungsi dipasang di rumah pelanggan di Johor Bahru",
            "Penghantaran katil hospital ke apartment di Iskandar Puteri",
            "Setup katil hospital untuk warga emas di Skudai, Johor",
            "Pemasangan katil hospital 3 fungsi di Batu Pahat",
            "Katil hospital untuk pesakit stroke di Muar, Johor",
            "Penghantaran katil hospital ke Kluang, Johor",
            "Katil hospital dengan side rails di rumah pelanggan Pasir Gudang",
            "Pemasangan katil hospital di Kulai, Johor",
            "Katil hospital manual 2 fungsi siap dipasang di Pontian",
            "Penghantaran katil hospital untuk pesakit post-surgery di Segamat",
            "Sewa katil hospital untuk home care di Kota Tinggi, Johor",
            "Katil hospital dengan tilam ripple di Mersing, Johor",
        ],
    },

    "pulau-pinang": {
        "name": "Pulau Pinang",
        "state": "Pulau Pinang",
        "tier": 2,
        "delivery_time": "ikut slot bertulis",
        "delivery_cost": "RM100-150",
        "distance": "Partner delivery",
        "lat": "5.4164",
        "lng": "100.3327",
        "population": "1.8 juta",
        "meta_title": "Sewa Katil Hospital Pulau Pinang | Penghantaran Seluruh Penang (2026)",
        "meta_desc": "Sewa katil hospital di Pulau Pinang dari RM150/bulan. Penghantaran ke George Town, Bayan Lepas, Butterworth. Tanpa deposit, pemasangan ikut sebut harga. ☎ 011-2879 9609",
        "hero_subtitle": "Penghantaran ke seluruh Pulau Pinang. Dipercayai sejak 2016. Tanpa Deposit.",
        "intro_paragraphs": [
            "Pulau Pinang dengan 1.8 juta penduduk mempunyai permintaan tinggi untuk katil hospital. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Rangkaian delivery kami meliputi pulau dan Seberang Perai, termasuk George Town, Bayan Lepas, Butterworth dan seluruh Penang, dengan slot penghantaran disahkan secara bertulis."
        ],
        "hospitals": [
            ("Hospital Pulau Pinang (Penang GH)", "Jalan Residensi, George Town", "ikut slot bertulis"),
            ("Gleneagles Hospital Penang", "Jalan Pangkor, George Town", "ikut slot bertulis"),
            ("Island Hospital", "Jalan Macalister, George Town", "ikut slot bertulis"),
            ("Lam Wah Ee Hospital", "Jalan Tan Sri Teh Ewe Lim, Jelutong", "ikut slot bertulis"),
            ("Hospital Seberang Jaya", "Jalan Tun Hussein Onn, Seberang Jaya", "ikut slot bertulis"),
        ],
        "testimonials": [
            ("Mr. Tan", "T", "George Town, Pulau Pinang", "Very good service. Delivery was on time and staff was very professional. Katil berkualiti tinggi dan harga berpatutan."),
            ("Puan Zainab", "Z", "Bayan Lepas, Pulau Pinang", "Katil hospital untuk jaga mak yang sakit. Kualiti bagus, harga berpatutan dan staff sangat membantu."),
            ("En. Ravi", "R", "Butterworth, Pulau Pinang", "Fast response, good communication. Penghantaran ke Seberang Perai pun cepat. The bed quality is excellent."),
        ],
        "coverage_areas": ["George Town", "Bayan Lepas", "Butterworth", "Bukit Mertajam", "Nibong Tebal", "Jelutong", "Tanjung Bungah", "Air Itam", "Balik Pulau", "Seberang Perai", "Kepala Batas", "Tasek Gelugor"],
        "cities": [
            ("George Town", "george-town"), ("Bayan Lepas", "bayan-lepas"), ("Butterworth", "butterworth"),
            ("Bukit Mertajam", "bukit-mertajam"), ("Nibong Tebal", "nibong-tebal"), ("Jelutong", "jelutong"),
            ("Tanjung Bungah", "tanjung-bungah"), ("Air Itam", "air-itam"), ("Balik Pulau", "balik-pulau"),
            ("Seberang Perai", "seberang-perai"), ("Kepala Batas", "kepala-batas"), ("Tasek Gelugor", "tasek-gelugor"),
        ],
        "nearby_states": [
            ("Kedah", "kedah", "Penghantaran ikut slot"),
            ("Perak", "perak", "Penghantaran ikut slot"),
            ("Perlis", "perlis", "Penghantaran ikut slot"),
        ],
        "why_us_descriptions": [
            "Rangkaian delivery ke seluruh Penang - pulau dan Seberang Perai, ikut slot bertulis",
            "Penduduk Penang tak perlu bayar deposit. Terus sewa dari RM150/bulan sahaja",
            "Pasukan kami pasang di rumah, kondo atau landed di Penang, jika disenaraikan dalam sebut harga",
            "Boleh sewa sebulan sahaja. Pemulangan ikut terma sewa bertulis",
            "Hotline kecemasan 24 jam untuk semua pelanggan di Pulau Pinang",
            "Technician datang ke rumah anda di Penang untuk repair, ikut terma sewa bertulis",
        ],
        "faq": [
            ("Berapa harga sewa katil hospital di Pulau Pinang?", "Harga sewa bermula dari <strong>RM150/bulan</strong> untuk katil 2 fungsi manual. Katil 3 fungsi dari RM250/bulan. Tiada deposit diperlukan."),
            ("Berapa lama penghantaran ke Pulau Pinang?", "Penghantaran ke seluruh Pulau Pinang termasuk George Town, Bayan Lepas, Butterworth dan Bukit Mertajam. Slot dan caj penghantaran disahkan secara bertulis untuk setiap pesanan."),
            ("Kawasan mana di Penang yang anda cover?", "Kami cover <strong>seluruh Pulau Pinang</strong> termasuk George Town, Bayan Lepas, Jelutong, Tanjung Bungah, Air Itam, Balik Pulau, Butterworth, Bukit Mertajam, Nibong Tebal, Kepala Batas dan seluruh Seberang Perai."),
            ("Hospital mana di Penang yang pesakit anda biasa discharge dari?", "Kami kerap menerima tempahan dari pesakit yang discharge dari <strong>Penang General Hospital</strong>, Gleneagles Penang, Island Hospital, Lam Wah Ee Hospital dan Hospital Seberang Jaya."),
            ("Boleh hantar ke kawasan pulau macam Tanjung Bungah dan Balik Pulau?", "Ya, kami cover <strong>semua kawasan di pulau</strong> termasuk Tanjung Bungah, Balik Pulau, Air Itam dan Batu Ferringhi. Slot dan caj penghantaran disahkan secara bertulis untuk setiap pesanan."),
        ],
        "gallery_alts": [
            "Katil hospital 2 fungsi dipasang di rumah pelanggan di George Town",
            "Penghantaran katil hospital ke apartment di Bayan Lepas, Penang",
            "Setup katil hospital untuk warga emas di Butterworth",
            "Pemasangan katil hospital 3 fungsi di Bukit Mertajam",
            "Katil hospital untuk pesakit stroke di Jelutong, Penang",
            "Penghantaran katil hospital ke Tanjung Bungah",
            "Katil hospital dengan side rails di Air Itam, Penang",
            "Pemasangan katil hospital di Nibong Tebal",
            "Katil hospital manual 2 fungsi siap dipasang di Seberang Perai",
            "Penghantaran katil hospital untuk pesakit post-surgery di Kepala Batas",
            "Sewa katil hospital untuk home care di Balik Pulau, Penang",
            "Katil hospital dengan tilam ripple di Tasek Gelugor, Penang",
        ],
    },

    "kedah": {
        "name": "Kedah",
        "state": "Kedah",
        "tier": 2,
        "delivery_time": "ikut slot bertulis",
        "delivery_cost": "RM100-150",
        "distance": "Partner delivery",
        "lat": "6.1184",
        "lng": "100.3685",
        "population": "2.2 juta",
        "meta_title": "Sewa Katil Hospital Kedah | Penghantaran Seluruh Kedah (2026)",
        "meta_desc": "Sewa katil hospital di Kedah dari RM150/bulan. Penghantaran ke Alor Setar, Sungai Petani, Kulim, Langkawi. Tanpa deposit. ☎ 011-2879 9609",
        "hero_subtitle": "Penghantaran ke seluruh Kedah. Dipercayai sejak 2016. Tanpa Deposit.",
        "intro_paragraphs": [
            "Kedah dengan 2.2 juta penduduk mempunyai permintaan stabil untuk katil hospital. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Alor Setar, Sungai Petani, Kulim, Langkawi dan seluruh Kedah, dengan slot penghantaran disahkan secara bertulis."
        ],
        "hospitals": [
            ("Hospital Sultanah Bahiyah", "Km 6, Jalan Langgar, Alor Setar", "ikut slot bertulis"),
            ("Hospital Sultan Abdul Halim", "Jalan Lencongan Timur, Sg Petani", "ikut slot bertulis"),
            ("KPJ Kedah", "Jalan Tunku Ibrahim, Alor Setar", "ikut slot bertulis"),
            ("Hospital Kulim", "Jalan Mahang, Kulim", "ikut slot bertulis"),
        ],
        "testimonials": [
            ("Puan Fatimah", "F", "Alor Setar, Kedah", "Katil hospital sampai hari berikutnya. Kualiti sangat bagus dan harga berpatutan. Staff pun ramah."),
            ("En. Ismail", "I", "Sungai Petani, Kedah", "Sewa katil untuk ayah yang post-surgery. Senang sangat proses dia, WhatsApp je terus settle."),
            ("Cik Hasnah", "H", "Kulim, Kedah", "Dah 4 bulan sewa, katil masih elok. Servis maintain pun bagus. Recommend!"),
        ],
        "coverage_areas": ["Alor Setar", "Sungai Petani", "Kulim", "Langkawi", "Jitra", "Baling", "Sik", "Pendang", "Yan", "Kuala Kedah", "Gurun", "Changlun"],
        "cities": [
            ("Alor Setar", "alor-setar"), ("Sungai Petani", "sungai-petani"), ("Kulim", "kulim"),
            ("Langkawi", "langkawi"), ("Jitra", "jitra"), ("Baling", "baling"),
            ("Sik", "sik"), ("Pendang", "pendang"), ("Yan", "yan"),
            ("Kuala Kedah", "kuala-kedah"), ("Gurun", "gurun"), ("Changlun", "changlun"),
        ],
        "nearby_states": [
            ("Pulau Pinang", "pulau-pinang", "Penghantaran ikut slot"),
            ("Perlis", "perlis", "Penghantaran ikut slot"),
            ("Perak", "perak", "Penghantaran ikut slot"),
        ],
        "why_us_descriptions": [
            "Rangkaian delivery ke seluruh Kedah - Alor Setar, SP, Kulim, ikut slot bertulis",
            "Penduduk Kedah tak perlu bayar deposit. Terus sewa dari RM150/bulan sahaja",
            "Pasukan kami pasang di rumah anda di Kedah, jika disenaraikan dalam sebut harga",
            "Boleh sewa sebulan sahaja. Pemulangan ikut terma sewa bertulis",
            "Hotline kecemasan 24 jam untuk semua pelanggan di Kedah",
            "Technician datang ke rumah anda di Kedah untuk repair, ikut terma sewa bertulis",
        ],
        "faq": [
            ("Berapa harga sewa katil hospital di Kedah?", "Harga sewa bermula dari <strong>RM150/bulan</strong> untuk katil 2 fungsi manual. Katil 3 fungsi dari RM250/bulan. Tiada deposit diperlukan."),
            ("Berapa lama penghantaran ke Kedah?", "Penghantaran ke seluruh Kedah termasuk Alor Setar, Sungai Petani dan Kulim. Slot dan caj penghantaran disahkan secara bertulis untuk setiap pesanan."),
            ("Kawasan mana di Kedah yang anda cover?", "Kami cover <strong>seluruh Kedah</strong> termasuk Alor Setar, Sungai Petani, Kulim, Langkawi, Jitra, Baling, Sik, Pendang, Yan dan Gurun."),
            ("Hospital mana di Kedah yang pesakit anda biasa discharge dari?", "Kami kerap menerima tempahan dari pesakit yang discharge dari <strong>Hospital Sultanah Bahiyah</strong>, Hospital Sultan Abdul Halim, KPJ Kedah dan Hospital Kulim."),
            ("Boleh hantar ke Langkawi?", "Ya, kami boleh hantar ke <strong>Langkawi</strong> tetapi memerlukan masa tambahan kerana logistik feri. Sila hubungi untuk pengesahan slot secara bertulis."),
        ],
        "gallery_alts": [
            "Katil hospital 2 fungsi dipasang di rumah pelanggan di Alor Setar",
            "Penghantaran katil hospital ke rumah di Sungai Petani, Kedah",
            "Setup katil hospital untuk warga emas di Kulim",
            "Pemasangan katil hospital 3 fungsi di Langkawi",
            "Katil hospital untuk pesakit stroke di Jitra, Kedah",
            "Penghantaran katil hospital ke Baling, Kedah",
            "Katil hospital dengan side rails di Pendang, Kedah",
            "Pemasangan katil hospital di Yan, Kedah",
            "Katil hospital manual 2 fungsi siap dipasang di Gurun",
            "Penghantaran katil hospital ke Kuala Kedah",
            "Sewa katil hospital untuk home care di Changlun, Kedah",
            "Katil hospital dengan tilam ripple di Sik, Kedah",
        ],
    },
}

# Due to the massive data required, let me define a helper to generate
# remaining states with computed data patterns

def make_state(slug, name, state, tier, delivery_time, delivery_cost, distance, lat, lng, population,
               hospitals, testimonials, coverage_areas, cities, nearby_states, intro_paragraphs):
    """Helper to create state data dict with sensible defaults."""

    tier_map = {1: "ikut slot bertulis", 2: "ikut slot bertulis", 3: "ikut slot bertulis"}
    tier_hero = {
        1: f"Penghantaran ke seluruh {name}. Slot disahkan secara bertulis. Tanpa Deposit.",
        2: f"Penghantaran ke seluruh {name}. Dipercayai sejak 2016. Tanpa Deposit.",
        3: f"Penghantaran ke {name} dan seluruh {state}. Katil hospital terus ke rumah. Tanpa Deposit.",
    }

    tier_meta_state = {
        1: f"Sewa Katil Hospital {name} | Penghantaran Seluruh {name} (2026)",
        2: f"Sewa Katil Hospital {name} | Penghantaran Seluruh {name} (2026)",
        3: f"Sewa Katil Hospital {name} | Penghantaran ke {name} (2026)",
    }

    areas_str = ", ".join(coverage_areas[:4])
    meta_desc = f"Sewa katil hospital di {name} dari RM150/bulan. Penghantaran ke {areas_str}. Tanpa deposit, pemasangan ikut sebut harga. ☎ 011-2879 9609"
    if len(meta_desc) > 160:
        meta_desc = meta_desc[:157] + "..."

    why_us = [
        f"{'Gudang berdekatan' if tier == 1 else 'Rangkaian delivery'} - hantar ke {coverage_areas[0]} ikut slot bertulis",
        f"Penduduk {name} tak perlu bayar deposit. Terus sewa dari RM150/bulan sahaja",
        f"Pasukan kami pasang di rumah anda di {name}, jika disenaraikan dalam sebut harga",
        "Boleh sewa sebulan sahaja. Pemulangan ikut terma sewa bertulis",
        f"Hotline kecemasan 24 jam untuk semua pelanggan di {name}",
        f"Technician datang ke rumah anda di {name} untuk repair, ikut terma sewa bertulis",
    ]

    hosp_names = [h[0] for h in hospitals]
    hosp_str = ", ".join(hosp_names[:3])
    areas_full = ", ".join(coverage_areas)

    faq = [
        (f"Berapa harga sewa katil hospital di {name}?", f"Harga sewa bermula dari <strong>RM150/bulan</strong> untuk katil 2 fungsi manual. Katil 3 fungsi dari RM250/bulan. Tiada deposit diperlukan."),
        (f"Berapa lama penghantaran ke {name}?", f"Kami hantar ke seluruh {name}. Slot dan caj penghantaran disahkan secara bertulis untuk setiap pesanan."),
        (f"Kawasan mana di {name} yang anda cover?", f"Kami cover <strong>seluruh {name}</strong> termasuk {areas_full}."),
        (f"Hospital mana di {name} yang pesakit anda biasa discharge dari?", f"Kami kerap menerima tempahan dari pesakit yang discharge dari <strong>{hosp_names[0]}</strong>, {hosp_str}. Kami boleh coordinate penghantaran."),
    ]

    gallery_alts = []
    for i, area in enumerate(coverage_areas[:12]):
        descs = [
            f"Katil hospital 2 fungsi dipasang di rumah pelanggan di {area}",
            f"Penghantaran katil hospital ke {area}, {name}",
            f"Setup katil hospital untuk warga emas di {area}",
            f"Pemasangan katil hospital 3 fungsi di {area}",
            f"Katil hospital untuk pesakit stroke di {area}, {name}",
            f"Sewa katil hospital untuk home care di {area}",
            f"Katil hospital dengan side rails di {area}",
            f"Pemasangan katil hospital di {area}",
            f"Katil hospital manual siap dipasang di {area}",
            f"Penghantaran katil hospital ke {area}",
            f"Katil hospital dengan tilam ripple di {area}",
            f"Servis katil hospital di rumah pelanggan {area}",
        ]
        gallery_alts.append(descs[i % len(descs)])
    while len(gallery_alts) < 12:
        gallery_alts.append(f"Penghantaran katil hospital di {name}")

    return {
        "name": name,
        "state": state,
        "tier": tier,
        "delivery_time": delivery_time,
        "delivery_cost": delivery_cost,
        "distance": distance,
        "lat": lat,
        "lng": lng,
        "population": population,
        "meta_title": tier_meta_state[tier],
        "meta_desc": meta_desc,
        "hero_subtitle": tier_hero[tier],
        "intro_paragraphs": intro_paragraphs,
        "hospitals": hospitals,
        "testimonials": testimonials,
        "coverage_areas": coverage_areas,
        "cities": cities,
        "nearby_states": nearby_states,
        "why_us_descriptions": why_us,
        "faq": faq,
        "gallery_alts": gallery_alts,
    }


# Add remaining states
STATES["kelantan"] = make_state("kelantan", "Kelantan", "Kelantan", 2, "ikut slot bertulis", "RM100-150", "Partner delivery", "6.1256", "102.2385", "1.9 juta",
    [("Hospital Raja Perempuan Zainab II", "Kota Bharu", "ikut slot bertulis"), ("KPJ Perdana Specialist Hospital", "Kota Bharu", "ikut slot bertulis"), ("Hospital Universiti Sains Malaysia", "Kubang Kerian", "ikut slot bertulis"), ("Hospital Tanah Merah", "Tanah Merah", "ikut slot bertulis")],
    [("Puan Rohani", "R", "Kota Bharu, Kelantan", "Katil hospital sampai cepat. Kualiti bagus dan staff sangat membantu. Terima kasih banyak!"), ("En. Yusof", "Y", "Pasir Mas, Kelantan", "Sewa katil untuk ibu yang sakit. Proses mudah, harga OK. Recommended!"), ("Cik Nadia", "N", "Kuala Krai, Kelantan", "Service bagus walaupun jauh. Katil berkualiti dan penghantaran on time.")],
    ["Kota Bharu", "Pasir Mas", "Tanah Merah", "Machang", "Kuala Krai", "Tumpat", "Bachok", "Pasir Puteh", "Gua Musang", "Jeli", "Rantau Panjang"],
    [("Kota Bharu", "kota-bharu"), ("Pasir Mas", "pasir-mas"), ("Tanah Merah", "tanah-merah"), ("Machang", "machang"), ("Kuala Krai", "kuala-krai"), ("Tumpat", "tumpat"), ("Bachok", "bachok"), ("Pasir Puteh", "pasir-puteh"), ("Gua Musang", "gua-musang"), ("Jeli", "jeli"), ("Rantau Panjang", "rantau-panjang")],
    [("Terengganu", "terengganu", "Penghantaran ikut slot"), ("Pahang", "pahang", "Penghantaran ikut slot"), ("Kedah", "kedah", "Penghantaran ikut slot")],
    ["Kelantan dengan 1.9 juta penduduk mempunyai keperluan tinggi untuk katil hospital. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Kota Bharu, Pasir Mas, Tanah Merah dan seluruh Kelantan, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["perak"] = make_state("perak", "Perak", "Perak", 2, "ikut slot bertulis", "RM80-120", "Partner delivery", "4.5921", "101.0901", "2.5 juta",
    [("Hospital Raja Permaisuri Bainun", "Jalan Raja Ashman Shah, Ipoh", "ikut slot bertulis"), ("KPJ Ipoh Specialist Hospital", "Jalan Raja Dihilir, Ipoh", "ikut slot bertulis"), ("Hospital Taiping", "Jalan Taming Sari, Taiping", "ikut slot bertulis"), ("Hospital Seri Manjung", "Seri Manjung", "ikut slot bertulis"), ("Hospital Teluk Intan", "Teluk Intan", "ikut slot bertulis")],
    [("Puan Mariam", "M", "Ipoh, Perak", "Katil hospital sampai next day. Staff tolong pasang dan ajar guna. Sangat puas hati!"), ("En. Rajan", "R", "Taiping, Perak", "Sewa katil untuk bapa yang stroke. Kualiti baik, harga berpatutan. Thank you!"), ("Cik Aini", "A", "Teluk Intan, Perak", "Walaupun jauh dari KL, penghantaran tetap cepat. Service maintain pun bagus.")],
    ["Ipoh", "Taiping", "Teluk Intan", "Seri Manjung", "Lumut", "Kampar", "Kuala Kangsar", "Batu Gajah", "Sitiawan", "Slim River", "Tanjung Malim", "Gerik", "Gopeng"],
    [("Ipoh", "ipoh"), ("Taiping", "taiping"), ("Teluk Intan", "teluk-intan"), ("Seri Manjung", "seri-manjung"), ("Lumut", "lumut"), ("Kampar", "kampar"), ("Kuala Kangsar", "kuala-kangsar"), ("Batu Gajah", "batu-gajah"), ("Sitiawan", "sitiawan"), ("Slim River", "slim-river"), ("Tanjung Malim", "tanjung-malim"), ("Gerik", "gerik"), ("Gopeng", "gopeng"), ("Cameron Highlands", "cameron-highlands")],
    [("Selangor", "selangor", "Penghantaran ikut slot"), ("Kedah", "kedah", "Penghantaran ikut slot"), ("Pulau Pinang", "pulau-pinang", "Penghantaran ikut slot"), ("Pahang", "pahang", "Penghantaran ikut slot")],
    ["Perak dengan 2.5 juta penduduk merupakan negeri keempat terbesar di Malaysia. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar dari gudang di Batu Caves ke Ipoh, Taiping, Teluk Intan dan seluruh Perak, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["pahang"] = make_state("pahang", "Pahang", "Pahang", 2, "ikut slot bertulis", "RM80-120", "Partner delivery", "3.8126", "103.3256", "1.7 juta",
    [("Hospital Tengku Ampuan Afzan", "Jalan Tanah Putih, Kuantan", "ikut slot bertulis"), ("KPJ Pahang Specialist Hospital", "Kuantan", "ikut slot bertulis"), ("Hospital Temerloh", "Temerloh", "ikut slot bertulis"), ("Hospital Sultan Haji Ahmad Shah", "Temerloh", "ikut slot bertulis")],
    [("Puan Azizah", "A", "Kuantan, Pahang", "Katil hospital sampai next day. Sangat cepat untuk kawasan Pahang. Kualiti pun terbaik!"), ("En. Kamal", "K", "Temerloh, Pahang", "Sewa katil untuk ibu yang bedridden. Proses senang dan harga OK."), ("Cik Hidayah", "H", "Bentong, Pahang", "Bentong dekat dengan KL, penghantaran cepat. Katil berkualiti!")],
    ["Kuantan", "Temerloh", "Bentong", "Raub", "Jerantut", "Pekan", "Rompin", "Maran", "Lipis", "Cameron Highlands", "Mentakab", "Bera"],
    [("Kuantan", "kuantan"), ("Temerloh", "temerloh"), ("Bentong", "bentong"), ("Raub", "raub"), ("Jerantut", "jerantut"), ("Pekan", "pekan"), ("Rompin", "rompin"), ("Maran", "maran"), ("Lipis", "lipis"), ("Cameron Highlands", "cameron-highlands"), ("Mentakab", "mentakab"), ("Bera", "bera")],
    [("Selangor", "selangor", "Penghantaran ikut slot"), ("Terengganu", "terengganu", "Penghantaran ikut slot"), ("Kelantan", "kelantan", "Penghantaran ikut slot"), ("Negeri Sembilan", "negeri-sembilan", "Penghantaran ikut slot")],
    ["Pahang merupakan negeri terbesar di Semenanjung Malaysia dengan 1.7 juta penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Bentong dan Raub dekat dengan gudang kami melalui Lebuhraya KL-Karak, dan kami hantar ke Kuantan, Temerloh dan seluruh Pahang, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["terengganu"] = make_state("terengganu", "Terengganu", "Terengganu", 2, "ikut slot bertulis", "RM100-150", "Partner delivery", "5.3117", "103.1324", "1.3 juta",
    [("Hospital Sultanah Nur Zahirah", "Kuala Terengganu", "ikut slot bertulis"), ("KPJ Terengganu Specialist Hospital", "Kuala Terengganu", "ikut slot bertulis"), ("Hospital Kemaman", "Kemaman", "ikut slot bertulis"), ("Hospital Dungun", "Dungun", "ikut slot bertulis")],
    [("Puan Salma", "S", "Kuala Terengganu", "Katil hospital sampai tepat masa. Staff sangat professional dan ramah."), ("En. Zaidi", "Z", "Kemaman, Terengganu", "Sewa untuk bapa yang post-surgery. Kualiti katil bagus, proses mudah."), ("Cik Aina", "A", "Dungun, Terengganu", "Penghantaran ke Dungun cepat. Harga berpatutan dan servis terbaik.")],
    ["Kuala Terengganu", "Kemaman", "Dungun", "Marang", "Besut", "Setiu", "Hulu Terengganu", "Kuala Nerus", "Chukai", "Paka"],
    [("Kuala Terengganu", "kuala-terengganu"), ("Kemaman", "kemaman"), ("Dungun", "dungun"), ("Marang", "marang"), ("Besut", "besut"), ("Setiu", "setiu"), ("Hulu Terengganu", "hulu-terengganu"), ("Kuala Nerus", "kuala-nerus"), ("Chukai", "chukai"), ("Paka", "paka")],
    [("Kelantan", "kelantan", "Penghantaran ikut slot"), ("Pahang", "pahang", "Penghantaran ikut slot")],
    ["Terengganu dengan 1.3 juta penduduk mempunyai keperluan untuk katil hospital terutamanya di kawasan bandar. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Kuala Terengganu, Kemaman, Dungun dan seluruh Terengganu, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["melaka"] = make_state("melaka", "Melaka", "Melaka", 2, "ikut slot bertulis", "RM80-100", "Partner delivery", "2.1896", "102.2501", "930,000",
    [("Hospital Melaka", "Jalan Mufti Haji Khalil, Melaka", "ikut slot bertulis"), ("Mahkota Medical Centre", "Jalan Merdeka, Melaka", "ikut slot bertulis"), ("Pantai Hospital Ayer Keroh", "Ayer Keroh, Melaka", "ikut slot bertulis"), ("Oriental Melaka Straits Medical Centre", "Klebang, Melaka", "ikut slot bertulis")],
    [("Puan Rahimah", "R", "Melaka Tengah", "Katil hospital sampai cepat. Harga murah dan kualiti terjamin. Sangat puas hati!"), ("En. Chong", "C", "Ayer Keroh, Melaka", "Sewa untuk mak yang elderly. Katil senang adjust dan staff helpful."), ("Cik Suria", "S", "Alor Gajah, Melaka", "Penghantaran ke Alor Gajah pun smooth. Terima kasih atas servis yang bagus!")],
    ["Melaka Tengah", "Ayer Keroh", "Alor Gajah", "Jasin", "Masjid Tanah", "Klebang", "Bukit Baru", "Bukit Katil", "Bukit Rambai", "Krubong", "Tanjung Kling"],
    [("Melaka Tengah", "melaka-tengah"), ("Ayer Keroh", "ayer-keroh"), ("Alor Gajah", "alor-gajah"), ("Jasin", "jasin"), ("Masjid Tanah", "masjid-tanah"), ("Klebang", "klebang"), ("Bukit Baru", "bukit-baru"), ("Bukit Katil", "bukit-katil"), ("Bukit Rambai", "bukit-rambai"), ("Krubong", "krubong"), ("Tanjung Kling", "tanjung-kling")],
    [("Negeri Sembilan", "negeri-sembilan", "Penghantaran ikut slot"), ("Johor", "johor", "Penghantaran ikut slot"), ("Selangor", "selangor", "Penghantaran ikut slot")],
    ["Melaka dengan 930,000 penduduk merupakan negeri yang padat dan mudah diakses. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Melaka Tengah, Ayer Keroh, Alor Gajah dan seluruh Melaka, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["negeri-sembilan"] = make_state("negeri-sembilan", "Negeri Sembilan", "Negeri Sembilan", 2, "ikut slot bertulis", "RM50-80", "~60 km dari gudang", "2.7258", "101.9424", "1.1 juta",
    [("Hospital Tuanku Ja'afar", "Jalan Rasah, Seremban", "ikut slot bertulis"), ("KPJ Seremban Specialist Hospital", "Jalan Toman, Seremban", "ikut slot bertulis"), ("Columbia Asia Hospital Seremban", "Seremban", "ikut slot bertulis"), ("Hospital Port Dickson", "Port Dickson", "ikut slot bertulis")],
    [("Puan Kamariah", "K", "Seremban, N. Sembilan", "Katil hospital sampai petang tu juga. Sangat cepat sebab dekat dengan KL!"), ("En. Suresh", "S", "Nilai, N. Sembilan", "Sewa katil untuk ayah yang post-surgery. Service terbaik, harga berpatutan."), ("Cik Izzah", "I", "Port Dickson, N. Sembilan", "Penghantaran ke PD pun cepat. Katil berkualiti dan staff professional.")],
    ["Seremban", "Nilai", "Port Dickson", "Bahau", "Kuala Pilah", "Tampin", "Rembau", "Jelebu", "Senawang", "Mantin", "Labu"],
    [("Seremban", "seremban"), ("Nilai", "nilai"), ("Port Dickson", "port-dickson"), ("Bahau", "bahau"), ("Kuala Pilah", "kuala-pilah"), ("Tampin", "tampin"), ("Rembau", "rembau"), ("Jelebu", "jelebu"), ("Senawang", "senawang"), ("Mantin", "mantin"), ("Labu", "labu"), ("Gemas", "gemas")],
    [("Selangor", "selangor", "Penghantaran ikut slot"), ("Kuala Lumpur", "kuala-lumpur", "Penghantaran ikut slot"), ("Melaka", "melaka", "Penghantaran ikut slot"), ("Johor", "johor", "Penghantaran ikut slot")],
    ["Negeri Sembilan dengan 1.1 juta penduduk terletak bersebelahan Selangor, hanya 60 km dari gudang kami. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Seremban, Nilai, Port Dickson dan seluruh N9, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["perlis"] = make_state("perlis", "Perlis", "Perlis", 3, "ikut slot bertulis", "RM120-150", "Partner delivery", "6.4414", "100.1986", "260,000",
    [("Hospital Tuanku Fauziah", "Jalan Tun Abdul Razak, Kangar", "ikut slot bertulis"), ("Klinik Kesihatan Kangar", "Kangar", "ikut slot bertulis"), ("Klinik Kesihatan Arau", "Arau", "ikut slot bertulis")],
    [("Puan Noor", "N", "Kangar, Perlis", "Katil hospital sampai dalam 2 hari. Kualiti bagus dan harga berpatutan."), ("En. Razak", "R", "Arau, Perlis", "Sewa untuk bapa yang elderly. Proses mudah walaupun jauh dari KL."), ("Cik Syafiqah", "S", "Padang Besar, Perlis", "Service bagus, katil berkualiti. Terima kasih!")],
    ["Kangar", "Arau", "Padang Besar", "Kuala Perlis", "Beseri", "Kaki Bukit", "Simpang Empat", "Sanglang", "Wang Kelian"],
    [("Kangar", "kangar"), ("Arau", "arau"), ("Padang Besar", "padang-besar"), ("Kuala Perlis", "kuala-perlis"), ("Beseri", "beseri"), ("Kaki Bukit", "kaki-bukit"), ("Simpang Empat", "simpang-empat"), ("Sanglang", "sanglang"), ("Wang Kelian", "wang-kelian")],
    [("Kedah", "kedah", "Penghantaran ikut slot"), ("Pulau Pinang", "pulau-pinang", "Penghantaran ikut slot")],
    ["Perlis merupakan negeri terkecil di Malaysia dengan 260,000 penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Kami hantar ke Kangar, Arau, Padang Besar dan seluruh Perlis, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["sabah"] = make_state("sabah", "Sabah", "Sabah", 3, "ikut slot bertulis", "RM150-200", "Cawangan Kota Kinabalu", "5.9804", "116.0735", "3.9 juta",
    [("Hospital Queen Elizabeth", "Jalan Penampang, Kota Kinabalu", "ikut slot bertulis"), ("Gleneagles Kota Kinabalu", "Riverson Walk, KK", "ikut slot bertulis"), ("KPJ Sabah Specialist Hospital", "Damai, KK", "ikut slot bertulis"), ("Hospital Duchess of Kent", "Sandakan", "ikut slot bertulis"), ("Hospital Tawau", "Tawau", "ikut slot bertulis")],
    [("Puan Rosita", "R", "Kota Kinabalu, Sabah", "Ada cawangan di KK, katil sampai hari yang sama. Sangat memudahkan!"), ("En. William", "W", "Sandakan, Sabah", "Penghantaran ke Sandakan smooth. Katil berkualiti dan harga berpatutan."), ("Cik Azura", "A", "Tawau, Sabah", "Jauh dari KL tapi service tetap bagus. Katil hospital berkualiti tinggi.")],
    ["Kota Kinabalu", "Sandakan", "Tawau", "Lahad Datu", "Keningau", "Beaufort", "Ranau", "Kudat", "Semporna", "Papar", "Tuaran", "Tambunan", "Kota Belud"],
    [("Kota Kinabalu", "kota-kinabalu"), ("Sandakan", "sandakan"), ("Tawau", "tawau"), ("Lahad Datu", "lahad-datu"), ("Keningau", "keningau"), ("Beaufort", "beaufort"), ("Ranau", "ranau"), ("Kudat", "kudat"), ("Semporna", "semporna"), ("Papar", "papar"), ("Tuaran", "tuaran"), ("Tambunan", "tambunan"), ("Kota Belud", "kota-belud"), ("Kunak", "kunak")],
    [("Sarawak", "sarawak", "Penghantaran ikut slot"), ("Labuan", "labuan", "Penghantaran ikut slot")],
    ["Sabah dengan 3.9 juta penduduk merupakan negeri kedua terbesar di Malaysia. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Cawangan kami di Kota Kinabalu menghantar ke KK, Sandakan, Tawau dan seluruh Sabah. Penghantaran hari yang sama mungkin boleh untuk sesetengah pesanan, selepas stok, poskod, akses, bayaran dan slot disahkan secara bertulis."]
)

STATES["sarawak"] = make_state("sarawak", "Sarawak", "Sarawak", 3, "ikut slot bertulis", "RM150-200", "Partner delivery", "1.5533", "110.3592", "2.9 juta",
    [("Hospital Umum Sarawak", "Jalan Hospital, Kuching", "ikut slot bertulis"), ("KPJ Kuching Specialist Hospital", "Jalan Stutong, Kuching", "ikut slot bertulis"), ("Normah Medical Specialist Centre", "Jalan Tun Abdul Rahman Yaakub, Kuching", "ikut slot bertulis"), ("Hospital Sibu", "Sibu", "ikut slot bertulis"), ("Hospital Miri", "Miri", "ikut slot bertulis")],
    [("En. James", "J", "Kuching, Sarawak", "Katil hospital sampai dalam 2 hari. Kualiti sangat bagus untuk harga yang ditawarkan."), ("Puan Dayang", "D", "Sibu, Sarawak", "Sewa untuk ibu yang bedridden. Penghantaran ke Sibu pun smooth. Terima kasih!"), ("Cik Linda", "L", "Miri, Sarawak", "Walaupun jauh, katil sampai dalam keadaan baik. Service professional.")],
    ["Kuching", "Sibu", "Miri", "Bintulu", "Sri Aman", "Kapit", "Sarikei"],
    [("Kuching", "kuching"), ("Sibu", "sibu"), ("Miri", "miri"), ("Bintulu", "bintulu"), ("Sri Aman", "sri-aman"), ("Kapit", "kapit")],
    [("Sabah", "sabah", "Penghantaran ikut slot"), ("Labuan", "labuan", "Penghantaran ikut slot")],
    ["Sarawak merupakan negeri terbesar di Malaysia dengan 2.9 juta penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Rangkaian delivery kami meliputi bandar-bandar utama termasuk Kuching, Sibu, Miri dan Bintulu, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["labuan"] = make_state("labuan", "Labuan", "Wilayah Persekutuan Labuan", 3, "ikut slot bertulis", "RM150-200", "Via Kota Kinabalu", "5.2831", "115.2308", "100,000",
    [("Hospital Labuan", "Jalan Tanjung Purun, Labuan", "ikut slot bertulis"), ("Klinik Kesihatan Labuan", "Labuan", "ikut slot bertulis")],
    [("Puan Hasnita", "H", "Labuan Town", "Katil hospital sampai dalam 2 hari. Walaupun pulau, service tetap bagus!"), ("En. Azman", "A", "Labuan", "Sewa untuk bapa yang elderly. Kualiti OK dan harga berpatutan."), ("Cik Jenny", "J", "Labuan", "Proses mudah, staff helpful. Recommend untuk penduduk Labuan!")],
    ["Labuan Town", "Victoria", "Layang-Layangan", "Patau-Patau", "Pohon Batu", "Rancha-Rancha", "Bebuloh"],
    [("Labuan Town", "labuan-town"), ("Victoria", "victoria"), ("Layang-Layangan", "layang-layangan"), ("Patau-Patau", "patau-patau"), ("Pohon Batu", "pohon-batu"), ("Rancha-Rancha", "rancha-rancha"), ("Bebuloh", "bebuloh")],
    [("Sabah", "sabah", "Penghantaran ikut slot"), ("Sarawak", "sarawak", "Penghantaran ikut slot")],
    ["Labuan merupakan Wilayah Persekutuan pulau di pantai Sabah dengan 100,000 penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Penghantaran melalui Kota Kinabalu menggunakan logistik feri ke seluruh Labuan, dengan slot penghantaran disahkan secara bertulis."]
)

STATES["putrajaya"] = make_state("putrajaya", "Putrajaya", "Wilayah Persekutuan Putrajaya", 1, "ikut slot bertulis", "RM50", "~35 km dari gudang", "2.9264", "101.6964", "110,000",
    [("Hospital Putrajaya", "Presint 7, Putrajaya", "ikut slot bertulis"), ("Klinik Kesihatan Putrajaya", "Presint 9, Putrajaya", "ikut slot bertulis"), ("KPJ Putrajaya Specialist Hospital", "Presint 7, Putrajaya", "ikut slot bertulis")],
    [("Puan Nadia", "N", "Presint 16, Putrajaya", "Katil hospital sampai petang tu juga! Sangat cepat sebab dekat dengan gudang."), ("En. Rizal", "R", "Presint 9, Putrajaya", "Sewa untuk mak yang post-surgery. Service terbaik, harga berpatutan."), ("Cik Alia", "A", "Presint 11, Putrajaya", "Staff professional dan ramah. Katil berkualiti. Highly recommend!")],
    ["Presint 1-18", "Cyberjaya", "Dengkil"],
    [("Cyberjaya", "cyberjaya")],
    [("Selangor", "selangor", "Penghantaran ikut slot"), ("Kuala Lumpur", "kuala-lumpur", "Penghantaran ikut slot"), ("Negeri Sembilan", "negeri-sembilan", "Penghantaran ikut slot")],
    ["Putrajaya merupakan pusat pentadbiran persekutuan Malaysia dengan 110,000 penduduk. Kami menyediakan katil hospital untuk kegunaan di rumah — sesuai untuk warga emas, pesakit post-surgery, stroke dan terlantar. Putrajaya terletak kira-kira 35 km dari gudang kami, dan kami hantar ke semua Presint dan Cyberjaya, dengan slot penghantaran disahkan secara bertulis."]
)


# ============================================================
# HTML TRANSFORMATION FUNCTIONS
# ============================================================

def transform_page(slug, data):
    """Transform an existing state page with unique content."""
    filepath = os.path.join(BASE_DIR, f"katil-hospital-{slug}.html")

    if not os.path.exists(filepath):
        print(f"SKIP: {filepath} not found")
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    name = data["name"]
    state = data["state"]

    # 1. Update meta title
    html = re.sub(
        r'<title>[^<]+</title>',
        f'<title>{data["meta_title"]}</title>',
        html
    )
    html = re.sub(
        r'<meta name="title" content="[^"]+">',
        f'<meta name="title" content="{data["meta_title"]}">',
        html
    )

    # 2. Update meta description
    html = re.sub(
        r'<meta name="description" content="[^"]+">',
        f'<meta name="description" content="{data["meta_desc"]}">',
        html
    )

    # 3. Update OG tags
    html = re.sub(
        r'<meta property="og:title" content="[^"]+">',
        f'<meta property="og:title" content="{data["meta_title"]}">',
        html
    )
    html = re.sub(
        r'<meta property="og:description" content="[^"]+">',
        f'<meta property="og:description" content="{data["meta_desc"]}">',
        html
    )

    # 4. Add location-pages.css
    if 'location-pages.css' not in html:
        html = html.replace(
            '<link rel="stylesheet" href="/css/style.min.css">',
            '<link rel="stylesheet" href="/css/style.min.css">\n    <link rel="stylesheet" href="/css/location-pages.css">'
        )

    # 5. Fix schema addressRegion + add addressLocality
    html = re.sub(
        r'"address":\s*\{\s*"@type":\s*"PostalAddress",\s*"addressRegion":\s*"[^"]+",\s*"addressCountry":\s*"MY"\s*\}',
        f'''"address": {{
                "@type": "PostalAddress",
                "addressLocality": "{name}",
                "addressRegion": "{state}",
                "addressCountry": "MY"
            }}''',
        html
    )

    # 6. Update hero subtitle
    html = re.sub(
        r'<p class="hero-subtitle">\s*[^<]+\s*</p>',
        f'<p class="hero-subtitle">\n                            {data["hero_subtitle"]}\n                        </p>',
        html
    )

    # 7. Remove inline mobile CSS block (the large <style> block before </head>)
    html = re.sub(
        r'\s*<!-- Mobile Styles -->\s*<style>\s*@media \(max-width: 768px\) \{.*?\}\s*</style>\s*</head>',
        '\n</head>',
        html,
        flags=re.DOTALL
    )

    # 8. Remove inline product carousel CSS
    html = re.sub(
        r'\s*<style>\s*\.product-carousel-container\s*\{.*?</style>',
        '',
        html,
        flags=re.DOTALL
    )

    # 9. Remove inline FAQ CSS
    html = re.sub(
        r'\s*<style>\s*\.faq-item summary\s*\{[^<]*</style>',
        '',
        html
    )

    # 10. Add breadcrumb after header
    if 'breadcrumb-nav' not in html:
        breadcrumb = f'''
    <!-- Breadcrumb -->
    <nav class="breadcrumb-nav" aria-label="Breadcrumb">
        <div class="container">
            <a href="/">Utama</a>
            <span class="separator">›</span>
            <span class="current">{name}</span>
        </div>
    </nav>
'''
        html = html.replace(
            '    <!-- Main Content -->\n    <main id="main-content" role="main">',
            breadcrumb + '\n    <!-- Main Content -->\n    <main id="main-content" role="main">'
        )

    # 11. Remove standalone intro section (content now merged into hospitals section)
    html = re.sub(
        r'\s*<!-- Local Intro Section -->.*?</section>',
        '',
        html,
        flags=re.DOTALL
    )

    # 12. Update Why Choose Us descriptions
    why_titles = ["Penghantaran", "Tanpa Deposit", "Pemasangan Di Rumah", "Sewa Bulanan", "Sokongan 24/7", "Servis Semasa Sewa"]
    for i, title_keyword in enumerate(why_titles):
        if i < len(data["why_us_descriptions"]):
            # Find the why-us-item with this title and replace description
            pattern = rf'(<h3 style="color: #4ade80;">[^<]*{title_keyword}[^<]*</h3>\s*<p style="color: rgba\(255,255,255,0\.9\);">)[^<]+(</p>)'
            html = re.sub(pattern, rf'\g<1>{data["why_us_descriptions"][i]}\2', html, count=1)

    # 13. Diversify gallery alt texts
    gallery_images = re.findall(r'(src="/images/Gallery/[^"]+"\s+alt=")([^"]+)(")', html)
    for i, (prefix, old_alt, suffix) in enumerate(gallery_images):
        if i < len(data["gallery_alts"]):
            html = html.replace(
                f'{prefix}{old_alt}{suffix}',
                f'{prefix}{data["gallery_alts"][i]}{suffix}',
                1
            )

    # 14. Add hospitals section before FAQ
    hosp_cards = ""
    for h_name, h_addr, h_time in data["hospitals"]:
        hosp_cards += f'''
                    <div style="background: white; padding: 20px; border-radius: 12px; border-left: 4px solid #1e4a9e; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
                        <h4 style="color: #1e4a9e; margin: 0 0 8px 0; font-size: 1rem;">{h_name}</h4>
                        <p style="color: #64748b; font-size: 0.85rem; margin: 0;">{h_addr}</p>
                        <p style="color: #22c55e; font-size: 0.8rem; margin-top: 8px;">Penghantaran: {h_time}</p>
                    </div>
'''

    # Build city links for merged section
    city_links = ""
    for c_name, c_slug in data.get("cities", []):
        city_links += f'                    <a href="/katil-hospital-{c_slug}.html">{c_name}</a>\n'

    intro_text = data["intro_paragraphs"][0] if data["intro_paragraphs"] else ""

    hospitals_section = f'''
        <!-- Local Hospitals Served -->
        <section class="local-hospitals" style="background: #f8fafc; padding: 60px 0;">
            <div class="container">
                <header class="section-header">
                    <h2>Hospital & Klinik Berdekatan yang Kami Servis di {name}</h2>
                    <p>Kami kerap menghantar katil hospital kepada pesakit yang discharge dari hospital-hospital ini</p>
                </header>

                <p style="color: #4b5563; line-height: 1.8; margin-bottom: 30px;">{intro_text}</p>

                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px;">
{hosp_cards}
                </div>
            </div>
        </section>
'''

    kawasan_section = f'''
        <!-- Kawasan Liputan (merged: map + delivery info + city links) -->
        <section class="local-map" style="background: linear-gradient(135deg, #1e4a9e 0%, #2563eb 100%); padding: 60px 0;">
            <div class="container">
                <header class="section-header">
                    <h2 style="color: white;">Kawasan Liputan di <span style="color: #4ade80;">{name}</span></h2>
                    <p style="color: rgba(255,255,255,0.9);">Kami hantar ke semua kawasan berikut</p>
                </header>

                <div style="border-radius: 16px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.2); margin-bottom: 40px;">
                    <iframe src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d200000!2d{data["lng"]}!3d{data["lat"]}!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2s{name.replace(" ", "%20")}!5e0!3m2!1sen!2smy" width="100%" height="300" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
                </div>

                <h3 style="color: white; font-size: 1.1rem; margin-bottom: 16px;">Pilih kawasan anda:</h3>
                <div class="city-directory-grid">
{city_links}                </div>
            </div>
        </section>

'''

    # Remove ALL old location sections before FAQ (hospitals, map, kawasan liputan)
    # Clean slate approach: remove everything between proof-delivery and FAQ
    html = re.sub(
        r'\s*<!-- Kawasan Liputan[^>]*-->.*?</section>',
        '',
        html,
        flags=re.DOTALL
    )
    # Remove ALL existing local-hospitals sections
    while '<!-- Local Hospitals Served -->' in html:
        html = re.sub(
            r'\s*<!-- Local Hospitals Served -->.*?</section>',
            '',
            html,
            count=1,
            flags=re.DOTALL
        )
    # Remove old separate map sections
    html = re.sub(
        r'\s*<!-- Google Maps Section -->.*?</section>',
        '',
        html,
        flags=re.DOTALL
    )

    # Insert hospitals section before Services (position #2)
    html = html.replace(
        '        <!-- Services Section -->',
        hospitals_section + '        <!-- Services Section -->'
    )

    # Insert kawasan liputan section before FAQ
    html = html.replace(
        '        <!-- FAQ Section -->',
        kawasan_section + '        <!-- FAQ Section -->'
    )

    # 15. Replace FAQ with 6 unique questions
    faq_items = ""
    for i, (q, a) in enumerate(data["faq"]):
        open_attr = ' open' if i == 0 else ''
        faq_items += f'''
                    <details class="faq-item"{open_attr}>
                        <summary>
                            <h3>{q}</h3>
                        </summary>
                        <div class="faq-answer">
                            <p>{a}</p>
                        </div>
                    </details>
'''

    # Replace entire FAQ accordion
    html = re.sub(
        r'<div class="faq-accordion">.*?</div>\s*(?=</div>\s*</section>\s*(?:<!-- CTA|<!-- Local Test))',
        f'<div class="faq-accordion">\n{faq_items}                </div>\n',
        html,
        flags=re.DOTALL
    )

    # 16. Update FAQ schema to match 6 questions
    faq_schema_items = []
    for q, a in data["faq"]:
        clean_a = re.sub(r'<[^>]+>', '', a)  # Strip HTML for schema
        faq_schema_items.append(f'''                {{
                    "@type": "Question",
                    "name": "{q}",
                    "acceptedAnswer": {{
                        "@type": "Answer",
                        "text": "{clean_a}"
                    }}
                }}''')

    faq_schema = ",\n".join(faq_schema_items)

    html = re.sub(
        r'\{\s*"@type":\s*"FAQPage",\s*"mainEntity":\s*\[.*?\]\s*\}',
        f'''{{\n            "@type": "FAQPage",\n            "mainEntity": [\n{faq_schema}\n            ]\n        }}''',
        html,
        flags=re.DOTALL
    )

    # 16b. Fix any existing inline 50px to 60px for consistent spacing
    html = html.replace('padding: 50px 0;', 'padding: 60px 0;')
    html = html.replace('padding: 50px 0"', 'padding: 60px 0"')

    # 17. Add Google Review testimonials section before CTA
    star_svg = '<svg viewBox="0 0 24 24" fill="#FBBC05"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>'
    five_stars = (star_svg + "\n                            ") * 5

    test_cards = ""
    for t_name, t_initial, t_area, t_text in data["testimonials"]:
        test_cards += f'''
                    <article class="google-review-card">
                        <div class="google-review-header">
                            <div class="google-review-avatar">{t_initial}</div>
                            <div class="google-review-info">
                                <div class="google-review-name">{t_name}</div>
                                <div class="google-review-date">{t_area}</div>
                            </div>
                        </div>
                        <div class="google-review-stars">
                            {five_stars}
                        </div>
                        <p class="google-review-text">"{t_text}"</p>
                    </article>
'''

    testimonials_section = f'''
        <!-- Google Reviews Section -->
        <section class="local-testimonials" style="background: #f8fafc;">
            <div class="container">
                <header class="section-header">
                    <h2>Apa Kata Pelanggan di {name}</h2>
                    <p>Ulasan sebenar daripada pelanggan kami di {name} dan kawasan sekitar</p>
                </header>

                <div class="google-reviews-grid">
{test_cards}
                </div>

                <div class="google-summary-wrapper">
                    <a class="google-summary-link" href="https://share.google/hBmGVugG4LxFv54ok" target="_blank">
                        <span class="google-letter" style="color: #4285F4;">G</span><span class="google-letter" style="color: #EA4335;">o</span><span class="google-letter" style="color: #FBBC05;">o</span><span class="google-letter" style="color: #4285F4;">g</span><span class="google-letter" style="color: #34A853;">l</span><span class="google-letter" style="color: #EA4335;">e</span>
                        <span class="google-lihat">Lihat Semua</span>
                    </a>
                </div>
            </div>
        </section>

'''

    # Replace existing testimonials section or add new one
    if 'local-testimonials' in html:
        html = re.sub(
            r'        <!-- (?:Local Testimonials|Google Reviews Section) -->.*?</section>\s*',
            testimonials_section,
            html,
            flags=re.DOTALL
        )
    else:
        html = html.replace(
            '        <!-- CTA Section -->',
            testimonials_section + '        <!-- CTA Section -->'
        )

    # 18. Remove old City Directory + Nearby Locations sections (now merged into Kawasan Liputan)
    html = re.sub(
        r'\s*<!-- City Directory[^>]*-->.*?</section>',
        '',
        html,
        flags=re.DOTALL
    )
    html = re.sub(
        r'\s*<!-- Nearby Locations[^>]*-->.*?</section>',
        '',
        html,
        flags=re.DOTALL
    )

    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"OK: {slug} ({name}) - transformed")
    return True


# ============================================================
# CLAIM GUARD - official-facts.json (katil-hospital-bed.my) is the authority.
# Delivery time is never guaranteed; setup/delivery are not universally free;
# no penalty-free-return, star-rating or KKM-certified claims. Customer
# testimonials and hotline-availability lines are reviewed by the owner and skipped.
# ============================================================

_SAME_DAY_QUALIFIER = "mungkin boleh untuk sesetengah pesanan"
_BANNED = [
    re.compile(r"same[- ]day", re.I),
    re.compile(r"hari yang sama", re.I),
    re.compile(r"\b\d+(?:-\d+)?\s*(?:minit|min)\b", re.I),
    re.compile(r"\b\d+(?:-\d+)?\s*(?:jam|hari)\b", re.I),
    re.compile(r"\b(?:express|segera)\b.{0,30}\b(?:hantar|penghantaran|sampai)\b|\b(?:sampai|hantar)\b.{0,30}\b(?:hari ini|esok)\b", re.I),
    re.compile(r"percuma|tanpa caj|penalti|penalty|4\.9|\bKKM\b|sentiasa standby", re.I),
]


def _claim_violations(obj, path="STATES"):
    found = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "testimonials":
                continue
            found += _claim_violations(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            found += _claim_violations(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        if "hotline" in obj.lower() or "konsultasi percuma" in obj.lower():
            return found
        for rx in _BANNED:
            m = rx.search(obj)
            if not m:
                continue
            if m.group(0).lower() == "hari yang sama" and _SAME_DAY_QUALIFIER in obj:
                continue
            found.append(f"{path}: {m.group(0)!r} in {obj[:90]!r}")
            break
    return found


_violations = _claim_violations(STATES)
if _violations:
    raise SystemExit("Unqualified claims in STATES data - fix before writing pages:\n  " + "\n  ".join(_violations))

# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    print("=== Phase 1: Transforming State Pages ===\n")

    success = 0
    fail = 0

    for slug, data in STATES.items():
        try:
            if transform_page(slug, data):
                success += 1
            else:
                fail += 1
        except Exception as e:
            print(f"ERROR: {slug} - {e}")
            fail += 1

    print(f"\n=== Done: {success} OK, {fail} failed ===")
