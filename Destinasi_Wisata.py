import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu

import modul_wisata as mw


# NAVIGASI KIRI
st.sidebar.title("Explore The World")
st.sidebar.caption("Discover the Beauty of the World")

with st.sidebar:
    opsi = option_menu("Menu",['🏠Home','🌎Destinasi Wisata','🏛️Budaya & Kuliner','ℹ️Tentang Kami'],
        menu_icon="display",default_index=0)

# KONTEN HALAMAN
if opsi == "🏠Home":
    st.set_page_config(
        page_title="Explore The world",
        page_icon="🌍",
        layout="wide",
        menu_items={
            "About": "Jelajahi Dunia Yang Penuh Keindahan"
        }
    )
    data_destinasi = [
        {
            "nama": "Colosseum",
            "rating": 4.8,
            "gambar": "gambar/Colosseum.jpg",
            "kategori": "History"
        },
        {
            "nama": "Gret Wall / Tembok Besar China",
            "rating": 4.8,
            "gambar": "gambar/Gret Wall.jpg",
            "kategori": "History"
        },
        {
            "nama": "gambar/Menara Eiffel",
            "rating": 4.8,
            "gambar": "gambar/Eiffel.jpg",
            "kategori": "History, Others"
        },
        {
            "nama": "Istanbull",
            "rating": 4.8,
            "gambar": "gambar/Istanbul.jpg",
            "kategori": "City"
        },
        {
            "nama": "Sagrada Familia",
            "rating": 4.8,
            "gambar": "gambar/Sagrada.jpg",
            "kategori": "History, Others"
        },
        {
            "nama":"Brandenburg Gate",
            "rating": 4.7,
            "gambar": "gambar/Brandenburg Gate.jpg",
            "kategori": "History"
        }
    ]
    with st.container(border=True):
        col1, col2, col3= st.columns([1, 3, 1])

        with col2:
            st.title("EXPLORE THE WORLD", text_alignment="center")
            st.header("Menjelajahi dunia, pengalaman yang tak terlupakan", text_alignment="center")

            cari = st.text_input(
                label="Pencarian",
                placeholder="🔍︎ Cari tempat wisata...",
                label_visibility="collapsed"
            )

            if cari:
                hasil_pencarian = [
                    item for item in data_destinasi 
                    if cari.lower() in item["nama"].lower()
                ]

                if hasil_pencarian:
                    st.write("Hasil Pencarian:")
                    for tempat in hasil_pencarian:
                        st.image(tempat["gambar"], caption=f"{tempat["nama"]} | {tempat["rating"]}")
                else:
                    st.warning("Tempat wisata tidak ditemukan.")

    st.image("gambar/homeimage.jpg", use_container_width=True)
    st.header("Kategori",text_alignment="center")
    col4, col5, col6, col7 = st.columns(4)
    kategori_dipilih = None
    with col4:
        if st.button("△ Mountain", use_container_width=True):
            kategori_dipilih = "Mountain"
    with col5:
        if st.button("🏛︎ History",use_container_width=True):
            kategori_dipilih = "History"
    with col6:
        if st.button("🏙︎ City", use_container_width=True):
            kategori_dipilih = "City"
    with col7:
        if st.button("❀ Nature", use_container_width=True):
            kategori_dipilih = "Nature"
            
    if kategori_dipilih:
        st.subheader(f"kategori_dipilih")
        hasil_kategori = [
            item for item in data_destinasi 
            if kategori_dipilih.lower() in item["kategori"].lower()
        ]
        if hasil_kategori:
            for tempat in hasil_kategori:
                st.image(tempat["gambar"], caption=f"{tempat["nama"]} | {tempat["rating"]}",width=250)
        else:
            st.info(f"Belum ada data wisata untuk kategori {kategori_dipilih}.")

        st.subheader("Paling Populer")
    pop1, pop2, pop3 = st.columns(3)

    with pop1:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.8")
            st.image("gambar/Colosseum.jpg", use_container_width=True)
            st.markdown("**Colosseum**")
            st.caption("Mulai dari Rp 20.000.000++")
    with pop2:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.8")
            st.image("gambar/Gret Wall.jpg", use_container_width=True)
            st.markdown("**Gret Wall/ Tembok Besar China**")
            st.caption("Mulai dari Rp 25.000.000++")
    with pop3:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.7")
            st.image("gambar/Eiffel.jpg", use_container_width=True)
            st.markdown("**Menara Eiffel**")
            st.caption("Mulai dari Rp 20.000.000++")
    klik_lihat = st.button("Lihat Lainnya", use_container_width=True)
    if klik_lihat:
        pop4, pop5, pop6= st.columns(3)

        with pop4:
            with st.container(border=True, height=400):
                st.caption("⭐ 4.8")
                st.image("gambar/Istanbul.jpg", use_container_width=True)
                st.markdown("**Istanbull**")
                st.caption("Mulai dari Rp 23.000.000++")
        with pop5:
            with st.container(border=True, height=400):
                st.caption("⭐ 4.8")
                st.image("gambar/Sagrada.jpg", use_container_width=True)
                st.markdown("**Sagrada Familia**")
                st.caption("Mulai dari Rp 20.000.000++")
        with pop6:
            with st.container(border=True, height=400):
                st.caption("⭐ 4.7")
                st.image("gambar/Brandenburg Gate.jpg", use_container_width=True)
                st.markdown("**Brandenburg Gate**")
                st.caption("Mulai dari Rp 20.000.000++")

    with st.container(border=True):
        kol1, kol2, kol3= st.columns([1, 3, 1])

        with kol2:
            st.write("© 2026 Explore The World | Dikembangkan oleh Kelompok 10 — Project Dasar-Dasar Pemrograman")
elif opsi == "🌎Destinasi Wisata":
    st.title("🌎Destinasi Wisata",text_alignment="center")
    st.subheader("Temukan destinasi wisata luar negeri.",icon="✈️")

    list_wisata = (st.selectbox("",["", "Perancis", "Spanyol", "Amerika Serikat", "Italia", "Turki",
                    "Meksiko", "Cina", "Inggris Raya", "Jerman", "Jepang"]))

    if list_wisata == "Perancis":
        st.title("FRANCE",text_alignment="center")
        st.subheader("Eiffel Tower", text_alignment="left",icon="🗼")

        perancis = pd.DataFrame(
            {"lat":[48.8584],
             "lon":[2.2945]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(perancis,height=400)
        with info:
            st.image("gambar/eiffel1.jpg",width=224)

        if st.button("Baca Deskripsi"):
                teks = '''menara Eiffel adalah menara besi yang terletak di Champ de Mars, Paris, Prancis. Menara ini dibangun pada tahun 1889 sebagai pintu masuk untuk 
                Pameran Dunia (Exposition Universelle) dan dinamai sesuai dengan insinyur Gustave Eiffel, yang perusahaannya merancang dan membangunnya. Menara ini memiliki 
                ketinggian sekitar 330 meter dan menjadi salah satu ikon paling terkenal di dunia serta simbol kota Paris.'''
                st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/eiffel2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/eiffel4.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/eiffel3.jpg",caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!😍")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :",icon="💰",placeholder="Masukkan Disini")
        match kategori_budget:
            case "Murah" | "murah":
                data_biaya={
                    "Total Estimasi":["Rp26-27 Juta"],
                    "Tranportasi":["Pesawat PP Rp10-14 Juta"],
                    "Penginapan":["500Rb-1Jt/Malam (Auberge De Jeunesse Le D'artagnan)"],
                    "Makan":["Rp4-6 Juta (Boulangerie Bistrot Baguette)"]
                }
                st.table(data_biaya)
            case "Menengah" | "menengah":
                data_biaya={
                    "Total Estimasi":["Rp35-55 Juta"],
                    "Transportasi": ["Pesawat Full Service PP Rp16-23 Juta"],
                    "Penginapan": ["Hotel Bintang 3-4 (Bistrot Richelieu, Le Procope)"],
                    "Makan": ["Bistrot Café de Paris"],
                }
                st.table(data_biaya)
            case "Mahal" | "mahal":
                data_biaya={
                    "Total Estimasi": ["Rp90-200+ Juta"],
                    "Transportsi": ["Pesawat Business Class PP + TGV Kelas 1"],
                    "Penginapan": ["Hôtel Plaza Athénée"],
                    "Makan": ["Restaurant Guy Savoy, Aldehyde"],
                }
                st.table(data_biaya)
     
    if list_wisata == "Spanyol":
        st.title("SPAIN",text_alignment="center")
        st.subheader("Sagrada Familia", text_alignment="left",icon="⛪")
        spanyol = pd.DataFrame(
            {"lat":[41.4036],
             "lon":[2.1744]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(spanyol,height=400)
        with info:
            st.image("gambar/spanyol1.jpg",width=315)
        if st.button("Baca Deskripsi"):
            teks = '''Sagrada Família adalah basilika Katolik Roma yang dirancang oleh arsitek ternama asal Spanyol, Antoni Gaudí, 
            dan terletak di kota Barcelona, Spanyol. Pembangunan gereja ikonik ini dimulai pada tahun 1882 dengan gaya arsitektur yang 
            memadukan elemen Gothic dan Art Nouveau (Modernisme Catalan). Hingga kini Sagrada Família terkenal dengan menara-menaranya 
            yang menjulang tinggi, fasad penuh detail simbolis, serta interior menyerupai hutan batu yang diterangi cahaya warna-warni dari kaca patri,
            menjadikannya salah satu landmark paling terkenal di dunia.'''
            st.write_stream(mw.stream_per_huruf(teks))
        gam1, gam2, gam3 = st.columns(3)
        with gam1:
            st.image("gambar/spanyol2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/spanyol3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/spanyol4.jpg",caption="Malam Hari")
        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!😍")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :",icon="💰",placeholder="Masukkan Disini")
        match kategori_budget:
            case "Murah" | "murah":
                data_biaya={
                    "Total Estimasi":["Rp22-26 Juta"],
                    "Transportasi":["Pesawat PP Rp10-14 Juta + Metro Barcelona (Kartu T-Casual)"],
                    "Penginapan":["450Rb-900Rb/Malam (Generator Barcelona, Sant Jordi Hostels Sagrada Familia)"],
                    "Makan":["Rp3-5 Juta (Bar Jai-Ca, Bodega Biarritz 1881, Pasar La Boqueria)"]
                }
                st.table(data_biaya)
            case "Menengah" | "menengah":
                data_biaya={
                    "Total Estimasi":["Rp35-55 Juta"],
                    "Transportasi": ["Pesawat Full Service PP Rp16-23 Juta + Kereta Cepat Renfe AVE"],
                    "Penginapan": ["Hotel Bintang 3-4 (Ayre Hotel Rosellón, Hotel Sagrada Familia)"],
                    "Makan": ["Cervecería Catalana, El Nacional Barcelona"],
                }
                st.table(data_biaya)
            case "Mahal" | "mahal":
                data_biaya={
                    "Total Estimasi": ["Rp85-190+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur / Taksi Eksekutif"],
                    "Penginapan": ["Hotel Arts Barcelona, Mandarin Oriental Barcelona"],
                    "Makan": ["Disfrutar, Lasarte (Restoran Bintang Michelin)"],
                }   
                st.table(data_biaya)

    if list_wisata == "Amerika Serikat":
        st.title("UNITED STATES",text_alignment="center")
        st.subheader("Grand Canyon", text_alignment="left",icon="🏞️")
        amerika = pd.DataFrame(
            {"lat":[36.1069],
             "lon":[-112.1129]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(amerika,height=400)
        with info:
            st.image("gambar/grand canyon1.jpg",width=220)
        if st.button("Baca Deskripsi"):
            teks = '''Grand Canyon adalah ngarai tebing terjal yang terletak di negara bagian Arizona, Amerika Serikat, yang terbentuk oleh
            aliran Sungai Colorado selama jutaan tahun. Ngarai ini memiliki panjang sekitar 446 kilometer dan kedalaman lebih dari 1.800 meter,
            menjadikannya salah satu keajaiban alam paling menakjubkan dan Situs Warisan Dunia UNESCO.'''
            st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1 :
            st.image("gambar/grand canyon2.jpg",caption="Siang Hari")
        with gam2 :
            st.image("gambar/grand canyon3.jpg",caption="Sore Hari")
        with gam3 :
            st.image("gambar/grand canyon4.jpg",caption="Malam Hari")
        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")
        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp25-32 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Las Vegas + Bus Shuttle/Sewa Mobil Ekonomis"],
                    "Penginapan": ["Rp800Rb-1,5Jt/Malam (Motel di Flagstaff atau Williams)"],
                    "Makan": ["Rp4-6 Juta (Fast Food, Diner Lokal, & Belanja Supermarket)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp40-65 Juta"],
                    "Transportasi": ["Pesawat Full Service PP ke Phoenix/Las Vegas + Sewa SUV Standar"],
                    "Penginapan": ["Hotel Bintang 3-4 di Tusayan (Yavapai Lodge / Squire Resort)"],
                    "Makan": ["Big E Steakhouse & Arizona Steakhouse"]
            }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp100-250+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private SUV & Tur Helikopter"],
                    "Penginapan": ["El Tovar Hotel (Tepi Tebing) / Amangiri Resort"],
                    "Makan": ["El Tovar Dining Room (Fine Dining)"]
            }
                st.table(data_biaya)

    if list_wisata == "Italia":
        st.title("ITALY",text_alignment="center")
        st.subheader("Colosseum", text_alignment="left",icon="🏟️")
        italia = pd.DataFrame(
            {"lat":[41.8902],
             "lon":[12.4922]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(italia,height=400)
        with info:
            st.image("gambar/colloseum1.jpg",width=220)
        if st.button("Baca Deskripsi"):
          teks = '''Colosseum adalah amfiteater kuno terbesar yang terletak di pusat kota Roma, Italia, yang dibangun 
          pada abad ke-1 Masehi di bawah pemerintahan Kaisar Vespasianus dan Titus. Bangunan ikonik dari batu dan beton ini dulunya 
          digunakan sebagai arena pertunjukan gladiator serta acara publik besar, dan kini menjadi salah satu simbol Kekaisaran Romawi serta Situs 
          Warisan Dunia UNESCO.'''
          st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/colloseum2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/colloseum3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/colloseum4.jpg",caption="Malam Hari")
        import streamlit as st

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")
        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp20-26 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Roma PP + Metro/Bus Umum"],
                    "Penginapan": ["Rp500Rb-1Jt/Malam (Hostel The RomeHello / Area Termini)"],
                    "Makan": ["Rp3-5 Juta (Pizza al Taglio, Panini, & Trattoria Lokal)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp35-50 Juta"],
                    "Transportasi": ["Pesawat Full Service PP + Kereta Cepat Frecciarossa & Taksi"],
                    "Penginapan": ["Hotel Bintang 3-4 (Hotel Artemide / Area Monti)"],
                    "Makan": ["Osteria da Fortunata & Roscioli Salumeria"]
            }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                    data_biaya = {
                    "Total Estimasi": ["Rp90-200+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur & Tur VIP"],
                    "Penginapan": ["Hotel Palazzo Manfredi (Pemandangan Langsung Colosseum)"],
                    "Makan": ["Aroma Restaurant (Michelin Star) & La Pergola"]
            }
                    st.table(data_biaya)

    if list_wisata == "Turki":
        st.title("TURKEY",text_alignment="center")
        st.subheader("Istanbul", text_alignment="left",icon="🕌")
        Turki = pd.DataFrame(
            {"lat":[41.0082],
             "lon":[28.9784]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(Turki,height=400)
        with info:
            st.image("gambar/istanbul1.jpg",width=265)
        if st.button("Baca Deskripsi"):
            teks = '''Istanbul adalah kota terbesar dan pusat budaya di Turki yang unik karena membentang di dua benua sekaligus, 
            yaitu Eropa dan Asia, yang dipisahkan oleh Selat Bosporus. Kota bersejarah yang dulunya dikenal sebagai Bizantium dan Konstantinopel ini 
            terkenal dengan warisan arsitektur megah seperti Hagia Sophia, Masjid Biru, serta bazar tradisional yang menjadi salah satu destinasi wisata paling populer di dunia.'''
            st.write_stream(mw.stream_per_huruf(teks))    
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/istanbul2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/istanbul3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/istanbul4.jpg",caption="Malam Hari")
        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp14-18 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Istanbul PP + Istanbulkart (Tram/Metro/Feri)"],
                    "Penginapan": ["Rp300Rb-700Rb/Malam (Cheers Hostel / Hotel Budget Area Sultanahmet)"],
                    "Makan": ["Rp2-3,5 Juta (Kebab Kaki Lima, Simit, Pide, & Lokanta Lokal)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp25-38 Juta"],
                    "Transportasi": ["Pesawat Direct/Full Service PP + Taksi & Tur Bosphorus Cruise"],
                    "Penginapan": ["Hotel Bintang 3-4 (Sura Design Hotel / Area Karaköy & Taksim)"],
                    "Makan": ["Hafiz Mustafa 1864 & Hamdi Restaurant"]
                }
                st.table(data_biaya)

            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp75-180+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Yacht Bosphorus & Chauffeur"],
                    "Penginapan": ["Çırağan Palace Kempinski / Four Seasons Hotel Bosphorus"],
                    "Makan": ["TURK Fatih Tutak (Michelin Star) & Nusr-Et Steakhouse"]
                }
                st.table(data_biaya)
        

    if list_wisata == "Meksiko":
        st.title("MEXICO",text_alignment="center")
        st.subheader("Chichen Itza", text_alignment="left",icon="🔺")
        italia = pd.DataFrame(
            {"lat":[20.6843],
             "lon":[-88.5678]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(italia,height=400)
        with info:
            st.image("gambar/Chichen Itza1.jpg",width=220)

        if st.button("Baca Deskripsi"):
            teks = '''Chichen Itza adalah situs arkeologi bersejarah peradaban Maya kuno yang terletak di Semenanjung Yucatán,
            Meksiko. Kompleks ini terkenal dengan Piramida El Castillo (Kuil Kukulcán) yang megah, lapangan bola kuno, serta observatorium 
            astronomi yang mencerminkan kemajuan ilmu pengetahuan dan arsitektur bangsa Maya, dan kini ditetapkan sebagai Situs Warisan Dunia UNESCO 
            serta salah satu Tujuh Keajaiban Dunia Baru.'''
            st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/Chichen Itza2.jpg")
        with gam2:
            st.image("gambar/Chichen Itza3.jpg")
        with gam3:
            st.image("gambar/Chichen Itza4.jpg")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp24-30 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Cancun PP + Bus ADO ke Chichen Itza"],
                    "Penginapan": ["Rp400Rb-800Rb/Malam (Mayan Monkey Hostel Cancun / Valladolid)"],
                    "Makan": ["Rp3-5 Juta (Tacos Kaki Lima, Tamales, & Mercado Lokal)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp40-60 Juta"],
                    "Transportasi": ["Pesawat Full Service PP + Kereta Tren Maya / Sewa Mobil"],
                    "Penginapan": ["Hotel Bintang 3-4 (Mayaland Hotel & Bungalows / Area Valladolid)"],
                    "Makan": ["El Mesón del Marqués & Restoran Khas Yucatan"]
                }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp95-220+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur & Tur Helikopter"],
                    "Penginapan": ["The Lodge at Chichen Itza / Chablé Yucatán (Luxury Resort)"],
                    "Makan": ["Ixi'im Restaurant & Fine Dining Riviera Maya"]
                }
                st.table(data_biaya)
    if list_wisata == "Cina":
        st.title("CHINA",text_alignment="center")
        st.subheader("Great Wall of China", text_alignment="left",icon="🧱")
        Cina = pd.DataFrame(
            {"lat":[40.4319],
             "lon":[116.5704]}
            )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(Cina,height=400)
        with info:
            st.image("gambar/cina1.jpg",width=220)
        if st.button("Baca Deskripsi"):
            teks = '''Tembok Besar Cina (The Great Wall of China) adalah serangkaian benteng pertahanan bersejarah yang 
            membentang di sepanjang perbatasan utara Tiongkok. Struktur raksasa ini mulai dibangun sejak abad ke-7 SM dan 
            terus disambung serta diperkuat oleh berbagai dinasti, terutama Dinasti Ming, untuk melindungi wilayah kekaisaran dari 
            serangan musuh. Tembok ini memiliki panjang lebih dari 21.000 kilometer dan menjadi salah satu keajaiban arsitektur terbesar di dunia serta Situs Warisan Dunia UNESCO.'''
            st.write_stream(mw.stream_per_huruf(teks))

        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/cina2.jpg",width=220,caption="Siang Hari")
        with gam2:
            st.image("gambar/cina3.jpg",width=220,caption="Sore Hari")
        with gam3:
            st.image("gambar/cina4.jpg",width=220,caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp12-16 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Beijing PP + Kereta Cepat/Bus ke Badaling"],
                    "Penginapan": ["Rp300Rb-600Rb/Malam (Peking Station Hostel / Area Dongcheng)"],
                    "Makan": ["Rp2-3 Juta (Jianbing, Mie Tarik Lanzhou, & Street Food Wangfujing)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp22-35 Juta"],
                    "Transportasi": ["Pesawat Full Service PP + Sewa Mobil/Tur Privat ke Mutianyu"],
                    "Penginapan": ["Hotel Bintang 3-4 (Novotel Beijing Peace / Sunworld Hotel)"],
                    "Makan": ["Siji Minfu Roast Duck & Haidilao Hotpot"]
                }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp70-160+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur & Tur Helikopter"],
                    "Penginapan": ["Brickyard Retreat at Mutianyu / Aman Summer Palace"],
                    "Makan": ["King's Joy (Michelin 3-Star) & Da Dong Roast Duck"]
                }
                st.table(data_biaya)
        
    
    if list_wisata == "Inggris Raya":
        st.title("UNITED KINGDOM",text_alignment="center")
        st.subheader("Tower of London", text_alignment="left",icon="🏰")
        inggris_raya = pd.DataFrame(
            {"lat":[51.5081],
             "lon":[-0.0759]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(inggris_raya,height=400)
        with info:
            st.image("gambar/london1.jpg",width=220)
        if st.button("Baca Deskripsi"):
             teks = '''Tower of London adalah kompleks kastil dan benteng bersejarah yang terletak di tepi 
             utara Sungai Thames, London, Inggris. Dibangun sejak tahun 1066 oleh William Sang Penakluk, tempat ini pernah 
             berfungsi sebagai istana kerajaan, penjara, gudang senjata, hingga tempat penyimpanan Perhiasan Mahkota (Crown Jewels), 
             kini menjadi salah satu landmark paling ikonik di Inggris serta Situs Warisan Dunia UNESCO.'''
             st.write_stream(mw.stream_per_huruf(teks))
    
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/london2.jpg",width=220,caption="Siang Hari")
        with gam2:
            st.image("gambar/london3.jpg",width=220,caption="Sore Hari")
        with gam3:
            st.image("gambar/london4.jpg",width=220,caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp24-30 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Cancun PP + Bus ADO ke Chichen Itza"],
                    "Penginapan": ["Rp400Rb-800Rb/Malam (Mayan Monkey Hostel Cancun / Valladolid)"],
                    "Makan": ["Rp3-5 Juta (Tacos Kaki Lima, Tamales, & Mercado Lokal)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp40-60 Juta"],
                    "Transportasi": ["Pesawat Full Service PP + Kereta Tren Maya / Sewa Mobil"],
                    "Penginapan": ["Hotel Bintang 3-4 (Mayaland Hotel & Bungalows / Area Valladolid)"],
                    "Makan": ["El Mesón del Marqués & Restoran Khas Yucatan"]
                }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp95-220+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur & Tur Helikopter"],
                    "Penginapan": ["The Lodge at Chichen Itza / Chablé Yucatán (Luxury Resort)"],
                    "Makan": ["Ixi'im Restaurant & Fine Dining Riviera Maya"]
                }
                st.table(data_biaya)
        

    if list_wisata == "Jepang":
        st.title("JAPAN",text_alignment="center")
        st.subheader("Fuji", text_alignment="left",icon="🗻")
        jepang = pd.DataFrame(
            {"lat":[35.3606],
             "lon":[138.9347]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(jepang,height=400)
        with info:
            st.image("gambar/jepang1.jpg",width=220)
        if st.button("Baca Deskripsi"):
            teks = '''Gunung Fuji (Mount Fuji) adalah gunung berapi kerucut tertinggi di Jepang yang terletak di perbatasan Prefektur Shizuoka dan Yamanashi, tak jauh dari Tokyo. Dengan ketinggian sekitar 3.776 meter dan bentuknya yang simetris hampir sempurna, gunung ini menjadi ikon alam Jepang yang sangat dihormati dalam budaya, seni, serta pendakian, dan kini ditetapkan sebagai Situs Warisan Dunia UNESCO.'''
            st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/jepang2.jpg",width=220,caption="Siang Hari")
        with gam2:
            st.image("gambar/jepang3.jpg",width=220,caption="Sore Hari  ")
        with gam3:
            st.image("gambar/jepang4.jpg",width=220,caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp12-16 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Tokyo PP + Highway Bus ke Kawaguchiko"],
                    "Penginapan": ["Rp350Rb-700Rb/Malam (K's House Mt. Fuji / Hostel Area Kawaguchiko)"],
                    "Makan": ["Rp2-3 Juta (Ramen Lokal, Gyudon, & Konbini Lawson/7-Eleven)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp22-35 Juta"],
                    "Transportasi": ["Pesawat Direct/Full Service PP + Kereta Ekspres Fuji Excursion"],
                    "Penginapan": ["Hotel Bintang 3-4 (Fuji View Hotel / Onsen Ryokan Standar)"],
                    "Makan": ["Houtou Fudou (Mie Khas Fuji) & Restoran Izakaya"]
                }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp65-150+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur Alphard & Tur Helikopter"],
                    "Penginapan": ["Hoshinoya Fuji / Fuji Speedway Hotel (Pemandangan Gunung Fuji)"],
                    "Makan": ["Kaiseki Fine Dining & Wagyu A5 Teppanyaki"]
                }
                st.table(data_biaya)
        

    if list_wisata == "Jerman":
        st.title("GERMANY",text_alignment="center")
        st.subheader("Brandenburg Gate", text_alignment="left",icon="🏛️")
        jerman = pd.DataFrame(
            {"lat":[52.5163],
             "lon":[13.3777]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(jerman,height=400)
        with info:
            st.image("gambar/jerman1.jpg",width=220)
        if st.button("Baca Deskripsi"):
            teks = '''Brandenburg Gate (Gerbang Brandenburg) adalah monumen neoklasik ikonik abad ke-18 yang terletak 
            di pusat kota Berlin, Jerman. Dibangun pada tahun 1791 atas perintah Raja Prusia Friedrich Wilhelm II sebagai simbol
            perdamaian, gerbang megah berhias patung kereta kuda Quadriga ini pernah menjadi lambang perpecahan selama Perang Dingin 
            sebelum akhirnya menjadi simbol utama persatuan Jerman dan Eropa.'''
            st.write_stream(mw.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/jerman2.jpg",width=220,caption="Siang Hari")
        with gam2:
            st.image("gambar/jerman3.jpg",width=220,caption="Sore Hari")
        with gam3:
            st.image("gambar/jerman4.jpg",width=220,caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!🤩")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :", icon="💰", placeholder="Masukkan Disini")

        match kategori_budget:
            case "Murah" | "murah":
                data_biaya = {
                    "Total Estimasi": ["Rp20-26 Juta"],
                    "Transportasi": ["Pesawat Ekonomi Transit ke Berlin PP + Tiket Terusan BVG (U-Bahn/S-Bahn)"],
                    "Penginapan": ["Rp500Rb-1Jt/Malam (MEININGER Hotel / Hostel Area Mitte)"],
                    "Makan": ["Rp3-5 Juta (Currywurst, Döner Kebab, & Roti Pretzel Lokal)"]
                }
                st.table(data_biaya)
        
            case "Menengah" | "menengah":
                data_biaya = {
                    "Total Estimasi": ["Rp35-50 Juta"],
                    "Transportasi": ["Pesawat Full Service PP + Kereta Cepat ICE & Taksi"],
                    "Penginapan": ["Hotel Bintang 3-4 (NH Collection Berlin Mitte / Area Unter den Linden)"],
                    "Makan": ["Hofbräu Wirtshaus Berlin & Zur Letzten Instanz"]
                }
                st.table(data_biaya)
        
            case "Mahal" | "mahal":
                data_biaya = {
                    "Total Estimasi": ["Rp90-200+ Juta"],
                    "Transportasi": ["Pesawat Business Class PP + Private Chauffeur Mercedes-Benz"],
                    "Penginapan": ["Hotel Adlon Kempinski Berlin (Persis di Samping Brandenburg Gate)"],
                    "Makan": ["Lorenz Adlon Esszimmer (Michelin 2-Star) & Tim Raue"]
                }
                st.table(data_biaya)
        

    elif list_wisata == "":
        st.info("disclaimer: Aplikasi ini masih dalam tahap pengembangan. Beberapa destinasi wisata mungkin belum tersedia. Mohon bersabar dan nantikan pembaruan selanjutnya."
                ,icon="😊")

elif opsi == "🏛️Budaya & Kuliner":
    st.title("🏛️Budaya & Kuliner")
    st.write("Kenali budaya dan makanan khas dunia.")
    DATA_NEGARA = {
        "Perancis": {
            "bendera": "🇫🇷",
            "mata_uang": "EUR",
            "budaya": [
                "Seni dan museum, misalnya Museum Louvre di Paris",
                "Pusat mode dunia, dengan Paris Fashion Week",
                "Hari Bastille (14 Juli) sebagai hari nasional",
            ],
            "kuliner": {
                "Croissant": (
                    "Roti berlapis yang renyah dan bermentega.",
                    1.5,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/2018_01_Croissant_IMG_0685.JPG/640px-2018_01_Croissant_IMG_0685.JPG",
                ),
                "Ratatouille": (
                    "Tumisan sayur khas Provence.",
                    15,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Ratatouille%2C_dish_from_Nice.jpg/640px-Ratatouille%2C_dish_from_Nice.jpg",
                ),
                "Crème brûlée": (
                    "Puding krim dengan lapisan gula karamel.",
                    8,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/8/87/Creme_brulee_01.jpg/640px-Creme_brulee_01.jpg",
                ),
            },
        },
        "Spanyol": {
            "bendera": "🇪🇸",
            "mata_uang": "EUR",
            "budaya": [
                "Tari dan musik flamenco dari Andalusia",
                "Siesta, tradisi istirahat siang",
                "Festival La Tomatina di Buñol",
            ],
            "kuliner": {
                "Paella": (
                    "Nasi berbumbu saffron khas Valencia.",
                    18,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ed/Paella_valenciana_MF.jpg/640px-Paella_valenciana_MF.jpg",
                ),
                "Gazpacho": (
                    "Sup tomat dingin.",
                    7,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/1/13/Gazpacho_andaluz.jpg/640px-Gazpacho_andaluz.jpg",
                ),
                "Churros": (
                    "Adonan goreng yang dicelup cokelat kental.",
                    5,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Churros_con_chocolate.jpg/640px-Churros_con_chocolate.jpg",
                ),
            },
        },
        "Amerika Serikat": {
            "bendera": "🇺🇸",
            "mata_uang": "USD",
            "budaya": [
                "Masyarakat multikultural dari berbagai bangsa",
                "Perayaan Thanksgiving",
                "Tempat lahirnya musik jazz dan blues",
            ],
            "kuliner": {
                "Hamburger": (
                    "Roti isi daging panggang.",
                    12,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/Hamburger_%28black_bg%29.jpg/640px-Hamburger_%28black_bg%29.jpg",
                ),
                "Barbecue": (
                    "Daging yang diasap perlahan.",
                    22,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/Texas_barbecue.jpg/640px-Texas_barbecue.jpg",
                ),
                "Apple pie": (
                    "Pai apel dengan kayu manis.",
                    6,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/Apple_pie.jpg/640px-Apple_pie.jpg",
                ),
            },
        },
        "Italia": {
            "bendera": "🇮🇹",
            "mata_uang": "EUR",
            "budaya": [
                "Pusat lahirnya Renaisans",
                "Seni opera",
                "Karnaval Venesia dengan topeng khasnya",
            ],
            "kuliner": {
                "Pizza Napoli": (
                    "Pizza tipis dari Napoli.",
                    9,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/Pizza_Margherita_stu_spivack.jpg/640px-Pizza_Margherita_stu_spivack.jpg",
                ),
                "Pasta carbonara": (
                    "Pasta dengan telur, keju, dan guanciale (babi).",
                    14,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/3/33/Espaguetis_carbonara.jpg/640px-Espaguetis_carbonara.jpg",
                ),
                "Gelato": (
                    "Es krim khas Italia yang lembut.",
                    3.5,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2c/Gelato_in_Italy.jpg/640px-Gelato_in_Italy.jpg",
                ),
            },
        },
        "Turki": {
            "bendera": "🇹🇷",
            "mata_uang": "TRY",
            "budaya": [
                "Tarian sufi (Whirling Dervishes)",
                "Hammam, pemandian uap tradisional",
                "Tradisi minum teh dan kopi Turki",
            ],
            "kuliner": {
                "Kebab": (
                    "Daging panggang berbumbu.",
                    350,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Adana_kebap.jpg/640px-Adana_kebap.jpg",
                ),
                "Baklava": (
                    "Kue lapis berisi kacang dan sirup.",
                    250,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c7/Baklava_-_Turkish_specialties.jpg/640px-Baklava_-_Turkish_specialties.jpg",
                ),
                "Pide": (
                    "Roti pipih berbentuk perahu dengan aneka isian.",
                    300,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/Turkish_pide.jpg/640px-Turkish_pide.jpg",
                ),
            },
        },
        "Meksiko": {
            "bendera": "🇲🇽",
            "mata_uang": "MXN",
            "budaya": [
                "Día de los Muertos (Hari Orang Mati)",
                "Musik mariachi",
                "Warisan peradaban Maya dan Aztec",
            ],
            "kuliner": {
                "Taco": (
                    "Tortilla berisi daging, sayur, dan salsa.",
                    25,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/001_Tacos_de_carnitas%2C_carne_asada_y_al_pastor.jpg/640px-001_Tacos_de_carnitas%2C_carne_asada_y_al_pastor.jpg",
                ),
                "Guacamole": (
                    "Saus alpukat.",
                    120,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/8/88/Guacamole_and_chips.jpg/640px-Guacamole_and_chips.jpg",
                ),
                "Mole": (
                    "Saus kental dari cabai dan rempah, sering memakai cokelat.",
                    180,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/1/12/Mole_poblano.jpg/640px-Mole_poblano.jpg",
                ),
            },
        },
        "Cina": {
            "bendera": "🇨🇳",
            "mata_uang": "CNY",
            "budaya": [
                "Perayaan Tahun Baru Imlek",
                "Seni kaligrafi",
                "Tradisi minum teh",
            ],
            "kuliner": {
                "Bebek Peking": (
                    "Bebek panggang berkulit renyah.",
                    200,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f2/Peking_duck_in_Beijing.jpg/640px-Peking_duck_in_Beijing.jpg",
                ),
                "Dim sum": (
                    "Aneka hidangan kecil, banyak yang dikukus.",
                    60,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/Dim_sum_in_Hong_Kong.jpg/640px-Dim_sum_in_Hong_Kong.jpg",
                ),
                "Mapo tofu": (
                    "Tahu pedas khas Sichuan.",
                    35,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/5/57/Mapo_doufu_01.jpg/640px-Mapo_doufu_01.jpg",
                ),
            },
        },
        "Inggris Raya": {
            "bendera": "🇬🇧",
            "mata_uang": "GBP",
            "budaya": [
                "Tradisi kerajaan (monarki)",
                "Afternoon tea",
                "Karya sastra William Shakespeare",
            ],
            "kuliner": {
                "Fish and chips": (
                    "Ikan goreng tepung dengan kentang goreng.",
                    12,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/f/ff/Fish_and_chips_blackpool.jpg/640px-Fish_and_chips_blackpool.jpg",
                ),
                "Sunday roast": (
                    "Daging panggang yang disantap di hari Minggu.",
                    18,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Sunday_roast.jpg/640px-Sunday_roast.jpg",
                ),
                "Scone": (
                    "Kue kecil dengan krim dan selai.",
                    4,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Scones_with_clotted_cream_and_jam.jpg/640px-Scones_with_clotted_cream_and_jam.jpg",
                ),
            },
        },
        "Jerman": {
            "bendera": "🇩🇪",
            "mata_uang": "EUR",
            "budaya": [
                "Oktoberfest di München",
                "Pasar Natal (Weihnachtsmarkt)",
                "Musik klasik, seperti karya Bach dan Beethoven",
            ],
            "kuliner": {
                "Bratwurst": (
                    "Sosis panggang, umumnya dari babi.",
                    4.5,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c1/Nuremberg_bratwurst.jpg/640px-Nuremberg_bratwurst.jpg",
                ),
                "Pretzel": (
                    "Roti berbentuk simpul dengan taburan garam.",
                    1.5,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/5/55/Pretzel_01.jpg/640px-Pretzel_01.jpg",
                ),
                "Sauerkraut": (
                    "Kubis fermentasi yang asam.",
                    4,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Sauerkraut.jpg/640px-Sauerkraut.jpg",
                ),
            },
        },
        "Jepang": {
            "bendera": "🇯🇵",
            "mata_uang": "JPY",
            "budaya": [
                "Upacara minum teh (chanoyu)",
                "Hanami, menikmati bunga sakura",
                "Pakaian tradisional kimono",
            ],
            "kuliner": {
                "Sushi": (
                    "Nasi bercuka dengan ikan atau isian lain.",
                    2000,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/6/60/Sushi_platter.jpg/640px-Sushi_platter.jpg",
                ),
                "Ramen": (
                    "Mi berkuah kaldu.",
                    1000,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Shoyu_ramen%2C_Tokyo%2C_2023-11-10.jpg/640px-Shoyu_ramen%2C_Tokyo%2C_2023-11-10.jpg",
                ),
                "Tempura": (
                    "Makanan laut atau sayur goreng tepung.",
                    1500,
                    "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a1/Tempura_01.jpg/640px-Tempura_01.jpg",
                ),
            },
        },
    }

    # Nilai 1 unit mata uang dalam rupiah (x-rates.com, 3 Desember 2026)
    KURS_IDR = {
        "EUR": 19955,
        "USD": 18402,
        "TRY": 362,
        "MXN": 941,
        "CNY": 2762,
        "GBP": 23955,
        "JPY": 114.6,
    }

    SIMBOL = {
        "EUR": "€",
        "USD": "US$",
        "TRY": "₺",
        "MXN": "MX$",
        "CNY": "CN¥",
        "GBP": "£",
        "JPY": "JP¥",
    }

    def format_angka(nilai):
        """Format angka gaya Indonesia: 18.402 atau 1,50"""
        desimal = 0 if nilai == int(nilai) else 2
        teks = f"{nilai:,.{desimal}f}"
        return teks.translate(str.maketrans(",.", ".,"))

    def tampilkan_gambar_online(url, caption):
        try:
            st.image(url, caption=caption, use_container_width=True)
        except Exception:
            st.info(f"Gambar {caption} belum dapat dimuat dari internet.")

    list_wisata = st.selectbox(
        "Pilih negara",
        options=[""] + list(DATA_NEGARA.keys()),
        format_func=lambda x: "-- Pilih negara --" if x == "" else f"{DATA_NEGARA[x]['bendera']} {x}",
    )

    if list_wisata:
        info = DATA_NEGARA[list_wisata]
        st.header(f"{info['bendera']} {list_wisata}")

        tab_budaya, tab_kuliner = st.tabs(["🎭 Budaya", "🍽️ Kuliner"])

        with tab_budaya:
            with st.container(border=True):
                st.subheader("Ciri & Tradisi Budaya")
                for item in info["budaya"]:
                    st.write(f"• {item}")

        with tab_kuliner:
            kode = info["mata_uang"]
            kurs = KURS_IDR[kode]
            daftar_kuliner = list(info["kuliner"].items())

            for i in range(0, len(daftar_kuliner), 2):
                cols = st.columns(2)
                for j, (nama, (deskripsi, harga, url_gambar)) in enumerate(daftar_kuliner[i : i + 2]):
                    with cols[j]:
                        with st.container(border=True):
                            tampilkan_gambar_online(url_gambar, nama)
                            st.subheader(nama)
                            st.write(deskripsi)
                            rupiah = round(harga * kurs)
                            st.write(
                                f"Harga: {SIMBOL[kode]} {format_angka(harga)} "
                                f"≈ Rp {format_angka(rupiah)}"
                            )

            st.caption(
                f"Harga adalah perkiraan per porsi. "
                f"Kurs: 1 {kode} = Rp {format_angka(kurs)} (3 Desember 2026)."
            )
    else:
        st.info("Silakan pilih negara untuk melihat budaya dan kulinernya.")

elif opsi == "ℹ️Tentang Kami":
    
    # --- HEADER SECTION ---
    st.title("🧭 Tentang Kelompok Kami")
    st.subheader("Mengenal lebih tentang wisata dunia terbaik berbagai negara.")
    st.divider()

    # --- 1. LATAR BELAKANG & VISI ---
    col_visi_text, col_visi_card = st.columns([2, 1], gap="large")

    with col_visi_text:
        st.header("Latar Belakang & Visi")
        st.write(
            """
            Website ini lahir dari kecintaan kami terhadap kekayaan alam dan wisata globalisasi budaya
            yang sering kali luput dari sorotan peta wisata arus utama. Banyak destinasi 
            tersembunyi memiliki pesona luar biasa, namun minim informasi akses dan panduan 
            yang jelas bagi wisatawan yang ingin mengunjungi.
            """
        )
        st.write(
            """
            **Visi kami** adalah menjadi jembatan informasi yang memudahkan siapa saja untuk 
            merencanakan perjalanan secara lebih terarah, bermakna, dan tetap menghargai 
            kelestarian lingkungan maupun kearifan masyarakat setempat.
            """
        )

    with col_visi_card:
        with st.container(border=True):
            st.markdown("Fokus Utama")
            st.metric(label="Destinasi Terkurasi", value="10 Lokasi")
            st.caption("Data diperbarui secara berkala berdasarkan ulasan langsung.")

    st.write("")  # Spasi vertikal

    # --- 2. MISI UTAMA ---
    st.header("Misi Utama Kami")
    m1, m2, m3 = st.columns(3, gap="medium")

    with m1:
        with st.container(border=True):
            st.markdown("#### 📝 Informasi Jujur & Akurat")
            st.write(
                "Menyajikan panduan rute, estimasi biaya, dan kondisi lapangan apa adanya "
                "tanpa dilebih-lebihkan agar wisatawan siap sebelum berangkat."
            )

    with m2:    
        with st.container(border=True):
            st.markdown("#### 🎯 Kurasi Tempat Berkualitas")
            st.write(
                "Memilih destinasi, kuliner lokal, dan penginapan yang benar-benar layak "
                "dikunjungi berdasarkan pengalaman nyata dan keunikan budaya."
            )

    with m3:
        with st.container(border=True):
            st.markdown("🌱 Pariwisata Berkelanjutan")
            st.write(
                "Mendorong wisatawan untuk menjaga kebersihan, mengurangi jejak sampah, "
                "serta mendukung pelaku UMKM dan pemandu lokal."
            )

    st.divider()

    # --- 3. SIAPA DI BALIK LAYAR ---
    st.header("Siapa di Balik Layar?")
    st.write(
    "Proyek ini dikembangkan sebagai bagian dari eksplorasi pengembangan web dan "
    "kurasi konten digital untuk menghadirkan direktori wisata yang ringan dan mudah diakses."
    )

    tim1, tim2, tim3, tim4 = st.columns(4, gap="medium")

    with tim1:
        with st.container(border=True):
            st.markdown("👨‍💻 Fika")
            st.caption("Home")
            st.write(
                "Mengumpulkan catatan perjalanan, memverifikasi rute transportasi, "
                "dan mendokumentasikan cerita dari warga lokal di setiap destinasi."
            )

    with tim2:
        with st.container(border=True):
            st.markdown("👨‍💻 Muhammad Nazmi Abdallah")
            st.caption("Mengerjakan Tentang Destinasi & Wisata")
            st.write(
                "Yang saya kerjkan ialah ada berbagai isi tentang misi kami salah satu contohnya "
                "misi kami terhadap website wisata dunia"
            )

    with tim3:
        with st.container(border=True):
            st.markdown("👨‍💻 Darma Taruna Heriadi")
            st.caption("Mengerjakan Tentang budaya & Kuliner")
            st.write(
                "Mengumpulkan catatan perjalanan, memverifikasi rute transportasi, "
                "dan mendokumentasikan cerita dari warga lokal di setiap destinasi."
            )

    with tim4:
        with st.container(border=True):
            st.markdown("👨‍💻 Farel Muhammad Hafish")
            st.caption("Mengerjakan bagian Tentang Kami")
            st.write(
                "Yang saya kerjkan ialah ada berbagai isi tentang kami salah satu contohnya " \
                "visi kami terhadap website wisata dunia")

    ""

    # --- BAGIAN KIRIM SARAN DI TENGAH ---
    col_tengah = st.columns([1, 2, 1])

    with col_tengah[1]:
        st.subheader("Kirim Saran Destinasi/Pesan")

        with st.container():
            with st.form("form_kolaborasi", clear_on_submit=True):
                nama = st.text_input("Nama Lengkap", placeholder="Masukkan nama kamu")
                email = st.text_input("Alamat Email", placeholder="nama@email.com")
                topik = st.selectbox(
                    "Tujuan Pesan",
                    [
                        "Rekomendasi Tempat Wisata",
                        "Kolaborasi & Kerja Sama",
                        "Koreksi Informasi Destinasi",
                        "Lainnya",
                    ],
                )
                pesan = st.text_area(
                    "Detail Pesan atau Rekomendasi",
                    placeholder="Ceritakan nama tempat, lokasi, dan daya tariknya...",
                    height=120,
                )

                submitted = st.form_submit_button(
                    "Kirim Pesan", type="primary", use_container_width=True
                )

                if submitted:
                    if nama.strip() and pesan.strip():
                        st.success(f"Terima kasih, {nama}! Pesan atau rekomendasi kamu sudah kami terima.")
                    else:
                        st.warning("Mohon isi minimal Nama Lengkap dan Detail Pesan terlebih dahulu.")
