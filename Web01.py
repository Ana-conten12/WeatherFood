import streamlit as st
import requests
from urllib.parse import quote_plus

# ==========================================
# 1. KONFIGURASI WEBSITE
# ==========================================

st.set_page_config(
    page_title="WeatherFood",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. DESAIN WEBSITE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F0F7FC;
}

.main-title {
    text-align: center;
    color: #247BA0;
    font-size: 42px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #607D91;
    font-size: 16px;
}

.weather-card {
    background: linear-gradient(135deg, #D9F0FF, #B9DDF4);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    color: #24516B;
}

.food-card {
    background-color: white;
    padding: 13px;
    border-radius: 16px;
    border: 1px solid #D9EAF4;
    min-height: 145px;
}

.food-name {
    color: #247BA0;
    font-size: 20px;
    font-weight: bold;
}

.price {
    color: #16836B;
    font-weight: bold;
    font-size: 17px;
}

.section-title {
    color: #247BA0;
    font-weight: bold;
}

div.stButton > button {
    background-color: #247BA0;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 45px;
}

div.stButton > button:hover {
    background-color: #165B7A;
    color: white;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. JUDUL WEBSITE
# ==========================================

st.markdown(
    '<div class="main-title">🌤️ WeatherFood 🍜</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Temukan makanan dan minuman yang cocok '
    'berdasarkan kondisi cuaca di daerahmu!'
    '</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# ==========================================
# 4. DATA REKOMENDASI MAKANAN DAN MINUMAN
# ==========================================

rekomendasi = {

    "Panas": {
        "emoji": "☀️",
        "deskripsi": "Cuaca panas cocok dengan makanan "
                     "segar dan minuman dingin.",

        "makanan": [
            {
                "nama": "Salad Buah",
                "harga": "Rp15.000 - Rp25.000",
                "deskripsi": "Buah segar dengan saus yang lezat.",
                "gambar": "https://images.unsplash.com/photo-1512621776951-a57141f2eeda?w=600"
            },
            {
                "nama": "Es Buah",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Campuran buah segar dan es.",
                "gambar": "https://images.unsplash.com/photo-1490474418585-ba9bad8fd0ea?w=600"
            },
            {
                "nama": "Gado-Gado",
                "harga": "Rp12.000 - Rp20.000",
                "deskripsi": "Sayuran dengan bumbu kacang.",
                "gambar": "https://images.unsplash.com/photo-1512621776951-a57141f2eeda?w=600"
            }
        ],

        "minuman": [
            {
                "nama": "Jus Jeruk",
                "harga": "Rp8.000 - Rp15.000",
                "deskripsi": "Minuman segar rasa jeruk.",
                "gambar": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600"
            },
            {
                "nama": "Es Teh",
                "harga": "Rp5.000 - Rp10.000",
                "deskripsi": "Teh dingin yang menyegarkan.",
                "gambar": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600"
            },
            {
                "nama": "Jus Alpukat",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Jus alpukat yang lembut dan nikmat.",
                "gambar": "https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=600"
            }
        ]
    },

    "Hujan": {
        "emoji": "🌧️",
        "deskripsi": "Cuaca hujan cocok dengan makanan "
                     "berkuah dan minuman hangat.",

        "makanan": [
            {
                "nama": "Bakso",
                "harga": "Rp12.000 - Rp20.000",
                "deskripsi": "Bakso dengan kuah hangat.",
                "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600"
            },
            {
                "nama": "Seblak",
                "harga": "Rp12.000 - Rp20.000",
                "deskripsi": "Makanan pedas dengan kuah gurih.",
                "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600"
            },
            {
                "nama": "Mi Kuah",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Mi hangat yang cocok saat hujan.",
                "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600"
            }
        ],

        "minuman": [
            {
                "nama": "Wedang Jahe",
                "harga": "Rp8.000 - Rp12.000",
                "deskripsi": "Minuman jahe yang hangat.",
                "gambar": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"
            },
            {
                "nama": "Kopi Hangat",
                "harga": "Rp8.000 - Rp15.000",
                "deskripsi": "Kopi hangat untuk menemani hujan.",
                "gambar": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600"
            },
            {
                "nama": "Teh Hangat",
                "harga": "Rp5.000 - Rp10.000",
                "deskripsi": "Teh hangat yang sederhana.",
                "gambar": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"
            }
        ]
    },

    "Dingin": {
        "emoji": "❄️",
        "deskripsi": "Cuaca dingin cocok dengan makanan "
                     "berkuah dan minuman hangat.",

        "makanan": [
            {
                "nama": "Soto Ayam",
                "harga": "Rp12.000 - Rp20.000",
                "deskripsi": "Soto ayam dengan kuah gurih.",
                "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600"
            },
            {
                "nama": "Sup Ayam",
                "harga": "Rp15.000 - Rp25.000",
                "deskripsi": "Sup ayam hangat dan bergizi.",
                "gambar": "https://images.unsplash.com/photo-1547592180-85f173990554?w=600"
            },
            {
                "nama": "Mi Rebus",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Mi rebus yang mengenyangkan.",
                "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600"
            }
        ],

        "minuman": [
            {
                "nama": "Cokelat Panas",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Cokelat hangat dengan rasa manis.",
                "gambar": "https://images.unsplash.com/photo-1542990253-0b8be9f1e9f8?w=600"
            },
            {
                "nama": "Teh Jahe",
                "harga": "Rp8.000 - Rp12.000",
                "deskripsi": "Teh dengan tambahan jahe.",
                "gambar": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"
            },
            {
                "nama": "Kopi Susu Hangat",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Kopi susu yang nikmat diminum hangat.",
                "gambar": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600"
            }
        ]
    },

    "Berawan": {
        "emoji": "☁️",
        "deskripsi": "Cuaca berawan cocok dengan makanan "
                     "dan minuman sehari-hari.",

        "makanan": [
            {
                "nama": "Nasi Goreng",
                "harga": "Rp12.000 - Rp20.000",
                "deskripsi": "Nasi goreng dengan rasa gurih.",
                "gambar": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600"
            },
            {
                "nama": "Roti Bakar",
                "harga": "Rp8.000 - Rp15.000",
                "deskripsi": "Roti bakar dengan aneka topping.",
                "gambar": "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=600"
            },
            {
                "nama": "Ayam Geprek",
                "harga": "Rp15.000 - Rp22.000",
                "deskripsi": "Ayam dengan sambal pedas.",
                "gambar": "https://images.unsplash.com/photo-1532550907401-a500c9a57435?w=600"
            }
        ],

        "minuman": [
            {
                "nama": "Kopi Susu",
                "harga": "Rp10.000 - Rp18.000",
                "deskripsi": "Kopi dengan campuran susu.",
                "gambar": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=600"
            },
            {
                "nama": "Teh Manis",
                "harga": "Rp5.000 - Rp10.000",
                "deskripsi": "Teh manis yang menyegarkan.",
                "gambar": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600"
            },
            {
                "nama": "Susu Cokelat",
                "harga": "Rp8.000 - Rp15.000",
                "deskripsi": "Susu dengan rasa cokelat.",
                "gambar": "https://images.unsplash.com/photo-1542990253-0b8be9f1e9f8?w=600"
            }
        ]
    }
}

# ==========================================
# 5. MENGAMBIL DATA CUACA
# ==========================================

@st.cache_data(ttl=600)
def ambil_cuaca(kota):

    try:
        url_geo = "https://geocoding-api.open-meteo.com/v1/search"

        geo = requests.get(
            url_geo,
            params={
                "name": kota,
                "count": 1,
                "language": "id",
                "format": "json"
            },
            timeout=15
        )

        geo.raise_for_status()
        hasil_geo = geo.json()

        if not hasil_geo.get("results"):
            return None

        lokasi = hasil_geo["results"][0]

        url_weather = "https://api.open-meteo.com/v1/forecast"

        cuaca = requests.get(
            url_weather,
            params={
                "latitude": lokasi["latitude"],
                "longitude": lokasi["longitude"],
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "precipitation,"
                    "weather_code"
                ),
                "timezone": "auto"
            },
            timeout=15
        )

        cuaca.raise_for_status()
        data = cuaca.json()["current"]

        return {
            "kota": lokasi["name"],
            "negara": lokasi.get("country", ""),
            "suhu": data["temperature_2m"],
            "kelembapan": data["relative_humidity_2m"],
            "hujan": data["precipitation"],
            "kode": data["weather_code"]
        }

    except (requests.RequestException, KeyError, ValueError):
        return None


# ==========================================
# 6. MENENTUKAN KONDISI CUACA
# ==========================================

def tentukan_cuaca(data):

    suhu = data["suhu"]
    kode = data["kode"]
    hujan = data["hujan"]

    if kode in [95, 96, 99] or hujan > 0:
        return "Hujan", "🌩️"

    elif kode in [51, 53, 55, 56, 57,
                  61, 63, 65, 66, 67,
                  80, 81, 82]:
        return "Hujan", "🌧️"

    elif kode in [71, 73, 75, 77, 85, 86]:
        return "Dingin", "❄️"

    elif suhu >= 30:
        return "Panas", "☀️"

    elif suhu <= 20:
        return "Dingin", "❄️"

    else:
        return "Berawan", "☁️"


# ==========================================
# 7. MENAMPILKAN KARTU REKOMENDASI
# ==========================================

def tampilkan_produk(data_produk, kota):

    kolom = st.columns(3)

    for i, produk in enumerate(data_produk):

        with kolom[i]:

            st.image(
                produk["gambar"],
                use_container_width=True
            )

            st.markdown(
                f"""
                <div class="food-card">
                    <div class="food-name">
                        {produk['nama']}
                    </div>
                    <p>{produk['deskripsi']}</p>
                    <div class="price">
                        {produk['harga']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            pencarian = quote_plus(
                produk["nama"] + " di " + kota
            )

            link = (
                "https://www.google.com/maps/search/"
                "?api=1&query=" + pencarian
            )

            st.link_button(
                "📍 Cari Alamat Pembelian",
                link,
                use_container_width=True
            )


# ==========================================
# 8. INPUT PENCARIAN KOTA
# ==========================================

st.subheader("📍 Cari Cuaca Daerahmu")

with st.form("form_cuaca"):

    kota = st.text_input(
        "Masukkan nama kota",
        placeholder="Contoh: Medan, Pematangsiantar, Kisaran"
    )

    cari = st.form_submit_button(
        "🔍 Cari Cuaca dan Rekomendasi",
        use_container_width=True
    )

# ==========================================
# 9. MENAMPILKAN HASIL
# ==========================================

if cari:

    if not kota.strip():

        st.warning("Silakan masukkan nama kota terlebih dahulu.")

    else:

        with st.spinner("Sedang mengambil informasi cuaca..."):

            data = ambil_cuaca(kota.strip())

        if data is None:

            st.error(
                "Kota tidak ditemukan atau koneksi internet bermasalah."
            )

        else:

            jenis, emoji = tentukan_cuaca(data)
            hasil = rekomendasi[jenis]

            st.success("Informasi cuaca berhasil ditemukan!")

            st.markdown("## 🌤️ Informasi Cuaca")

            st.markdown(
                f"""
                <div class="weather-card">
                    <h1>{emoji} {jenis}</h1>
                    <h3>{data['kota']}, {data['negara']}</h3>
                    <h1 style="font-size:50px;">
                        {data['suhu']} °C
                    </h1>
                    <p>{hasil['deskripsi']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            # INFORMASI CUACA

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "🌡️ Suhu",
                f"{data['suhu']} °C"
            )

            c2.metric(
                "💧 Kelembapan",
                f"{data['kelembapan']}%"
            )

            c3.metric(
                "🌧️ Curah Hujan",
                f"{data['hujan']} mm"
            )

            st.divider()

            # REKOMENDASI MAKANAN

            st.markdown(
                '<h2 class="section-title">'
                '🍽️ Rekomendasi Makanan'
                '</h2>',
                unsafe_allow_html=True
            )

            st.write(
                "Berikut makanan yang cocok dengan kondisi cuaca saat ini."
            )

            tampilkan_produk(
                hasil["makanan"],
                data["kota"]
            )

            st.divider()

            # REKOMENDASI MINUMAN

            st.markdown(
                '<h2 class="section-title">'
                '🥤 Rekomendasi Minuman'
                '</h2>',
                unsafe_allow_html=True
            )

            st.write(
                "Berikut minuman yang bisa kamu pilih."
            )

            tampilkan_produk(
                hasil["minuman"],
                data["kota"]
            )

            st.divider()

            # CATATAN

            st.info(
                "💡 Tips: Pilih makanan dan minuman sesuai "
                "selera serta kebutuhan tubuhmu. Pastikan "
                "membandingkan harga dan lokasi penjual sebelum membeli."
            )

            st.caption(
                "Sumber data cuaca: Open-Meteo API. "
                "Pencarian alamat: Google Maps. "
                "Harga merupakan perkiraan dan dapat berbeda "
                "di setiap daerah."
            )


# ==========================================
# 10. FOOTER
# ==========================================

st.write("")
st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#607D91;">
        <h3>🌤️ WeatherFood 🍜</h3>
        <p>Rekomendasi Makanan dan Minuman Berdasarkan Cuaca</p>
        <p>Created with Python and Streamlit</p>
        <small>© 2026 WeatherFood</small>
    </div>
    """,
    unsafe_allow_html=True
)