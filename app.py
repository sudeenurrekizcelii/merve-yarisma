# Grup Üyeleri: [Üye 1 Adı Soyadı], [Üye 2 Adı Soyadı], [Üye 3 Adı Soyadı]
# Konu: Merve'yi Ne Kadar Tanıyorsun?
# Ders: YBS3123275 Veri Görselleştirme

import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="Merve'yi Ne Kadar Tanıyorsun?",
    page_icon="🎀",
    layout="wide"
)

# Hareketli arka plan (kurdeleler + kalpler + parıltılar) ve toz pembe kutu stilleri
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 15% 20%, #ffe3ee 0%, transparent 45%),
                radial-gradient(circle at 85% 15%, #ffd1e3 0%, transparent 40%),
                linear-gradient(135deg, #fff4f8 0%, #ffe0ec 55%, #ffc7dc 100%);
    overflow-x: hidden;
}

.bg-fx {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}

.fx-item {
    position: absolute;
    bottom: -60px;
    animation: riseSpin linear infinite;
    filter: drop-shadow(0 4px 8px rgba(190, 80, 120, 0.2));
}

@keyframes riseSpin {
    0% {
        transform: translateY(0) translateX(0) rotate(0deg) scale(0.8);
        opacity: 0;
    }
    12% { opacity: 0.85; }
    50% { transform: translateY(-55vh) translateX(28px) rotate(180deg) scale(1.12); }
    88% { opacity: 0.85; }
    100% {
        transform: translateY(-115vh) translateX(-22px) rotate(360deg) scale(0.95);
        opacity: 0;
    }
}

.fx1  { left: 4%;  font-size: 30px; animation-duration: 8.5s; animation-delay: 0s; }
.fx2  { left: 12%; font-size: 22px; animation-duration: 10.5s; animation-delay: 1.4s; }
.fx3  { left: 21%; font-size: 34px; animation-duration: 9.2s; animation-delay: 2.8s; }
.fx4  { left: 31%; font-size: 24px; animation-duration: 11.2s; animation-delay: 0.7s; }
.fx5  { left: 41%; font-size: 32px; animation-duration: 8.8s; animation-delay: 3.5s; }
.fx6  { left: 52%; font-size: 26px; animation-duration: 10.0s; animation-delay: 1.9s; }
.fx7  { left: 63%; font-size: 36px; animation-duration: 9.6s; animation-delay: 4.1s; }
.fx8  { left: 73%; font-size: 24px; animation-duration: 11.5s; animation-delay: 0.9s; }
.fx9  { left: 83%; font-size: 32px; animation-duration: 8.7s; animation-delay: 2.2s; }
.fx10 { left: 92%; font-size: 28px; animation-duration: 10.4s; animation-delay: 3.9s; }
.fx11 { left: 17%; font-size: 20px; animation-duration: 7.8s; animation-delay: 5.0s; }
.fx12 { left: 78%; font-size: 22px; animation-duration: 8.2s; animation-delay: 4.7s; }

.hero-box {
    position: relative;
    z-index: 1;
    background: linear-gradient(125deg, #f8d4de, #efb7c8, #f7d4de);
    background-size: 200% 200%;
    animation: shimmerBg 6s ease infinite;
    border: 2px solid #dc94a8;
    border-radius: 24px;
    padding: 22px 26px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 10px 24px rgba(185, 92, 126, 0.22);
}

@keyframes shimmerBg {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.hero-box h1 {
    color: #541c30;
    margin: 0 0 6px 0;
}

.hero-box p {
    color: #742c46;
    margin: 0;
    font-size: 15px;
}

.question-card {
    position: relative;
    z-index: 1;
    background: linear-gradient(145deg, #f6d5de, #ecc0cd);
    border: 2px solid #df9cb0;
    border-radius: 22px;
    padding: 26px 28px;
    margin: 12px 0 16px 0;
    box-shadow: 0 10px 24px rgba(176, 86, 118, 0.2);
    animation: popIn 0.35s ease-out;
}

@keyframes popIn {
    from { transform: translateY(12px) scale(0.98); opacity: 0; }
    to { transform: translateY(0) scale(1); opacity: 1; }
}

.question-meta {
    color: #8b3c58;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.4px;
    margin-bottom: 6px;
}

.question-title {
    color: #4f1a2d;
    font-size: 23px;
    font-weight: 800;
    margin: 0;
}

div[role="radiogroup"] {
    position: relative;
    z-index: 1;
    background-color: rgba(255, 244, 248, 0.92);
    padding: 14px 18px;
    border-radius: 16px;
    border: 2px solid #e7b5c4;
    margin-bottom: 14px;
}
</style>

<div class="bg-fx">
    <div class="fx-item fx1">🎀</div>
    <div class="fx-item fx2">✨</div>
    <div class="fx-item fx3">💖</div>
    <div class="fx-item fx4">🎀</div>
    <div class="fx-item fx5">🌸</div>
    <div class="fx-item fx6">🎀</div>
    <div class="fx-item fx7">✨</div>
    <div class="fx-item fx8">💕</div>
    <div class="fx-item fx9">🎀</div>
    <div class="fx-item fx10">🌸</div>
    <div class="fx-item fx11">⭐</div>
    <div class="fx-item fx12">🎀</div>
</div>
""", unsafe_allow_html=True)


def konfeti_patlat():
    components.html("""
    <canvas id="confetti-canvas" style="position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9999;"></canvas>
    <script>
    const canvas = document.getElementById('confetti-canvas');
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    const colors = ['#ff4d8d', '#ff9ebb', '#ffd166', '#c77dff', '#ff758f', '#ffffff', '#f72585'];
    const pieces = Array.from({ length: 180 }, () => ({
        x: canvas.width / 2 + (Math.random() - 0.5) * 180,
        y: canvas.height * 0.45 + (Math.random() - 0.5) * 80,
        vx: (Math.random() - 0.5) * 18,
        vy: -Math.random() * 14 - 4,
        size: Math.random() * 10 + 5,
        color: colors[Math.floor(Math.random() * colors.length)],
        rot: Math.random() * Math.PI * 2,
        vRot: (Math.random() - 0.5) * 0.25,
        gravity: 0.28 + Math.random() * 0.12,
        life: 1
    }));

    let frame = 0;
    function draw() {
        frame++;
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        for (const p of pieces) {
            p.x += p.vx;
            p.y += p.vy;
            p.vy += p.gravity;
            p.vx *= 0.99;
            p.rot += p.vRot;
            if (frame > 95) p.life -= 0.025;
            if (p.life <= 0) continue;

            ctx.save();
            ctx.globalAlpha = Math.max(0, p.life);
            ctx.translate(p.x, p.y);
            ctx.rotate(p.rot);
            ctx.fillStyle = p.color;
            ctx.fillRect(-p.size / 2, -p.size / 4, p.size, p.size / 2);
            ctx.restore();
        }
        if (frame < 140) requestAnimationFrame(draw);
        else ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
    draw();
    </script>
    """, height=0)


SORULAR = [
    {
        "soru": "1. Merve’nin en sevdiği renk ne?",
        "secenekler": ["Bordo", "Lila", "Siyah", "Su Yeşili"],
        "dogru": "Bordo",
        "grup": "Zevkler",
        "aciklama": "Merve'nin en sevdiği renk koyu ve şık tonuyla bordodur."
    },
    {
        "soru": "2. Merve’nin en sevdiği yemek ne?",
        "secenekler": ["Mantı", "Dolma biber", "Karnıyarık", "Lahmacun"],
        "dogru": "Dolma biber",
        "grup": "Yeme-İçme",
        "aciklama": "Merve ev yemekleri arasında en çok dolma biberi sever."
    },
    {
        "soru": "3. Merve sinirlendiğinde ne yapar?",
        "secenekler": ["Sessizce uzaklaşır", "Müzik dinler", "Ağlar", "Uyur"],
        "dogru": "Ağlar",
        "grup": "Kişilik",
        "aciklama": "Merve çok sinirlendiğinde duygularını bastıramaz ve ağlar."
    },
    {
        "soru": "4. Merve’nin doğum tarihi ne?",
        "secenekler": ["13 Mart 2004", "23 Mart 2004", "23 Şubat 2004", "12 Mart 2003"],
        "dogru": "23 Mart 2004",
        "grup": "Temel Bilgiler",
        "aciklama": "Merve, 23 Mart 2004 tarihinde dünyaya gelmiştir."
    },
    {
        "soru": "5. Merve’nin en sevdiği çiçek ne?",
        "secenekler": ["Kırmızı lale", "Papatya", "Orkide", "Beyaz gül"],
        "dogru": "Beyaz gül",
        "grup": "Zevkler",
        "aciklama": "Merve'nin çiçekler arasındaki favorisi zarif görünümüyle beyaz güldür."
    },
    {
        "soru": "6. Merve’nin en sevdiği tatlı ne?",
        "secenekler": ["Sütlaç", "Pişmaniye", "Baklava", "Tiramisu"],
        "dogru": "Pişmaniye",
        "grup": "Yeme-İçme",
        "aciklama": "Merve tatlı tercihini geleneksel ve hafif bir lezzet olan pişmaniyeden yana kullanır."
    },
    {
        "soru": "7. Merve’nin en sevdiği abur cubur ne?",
        "secenekler": ["Çikolatalı gofret", "Baharatlı cips", "Jelibon", "Patlamış mısır"],
        "dogru": "Jelibon",
        "grup": "Yeme-İçme",
        "aciklama": "Merve'nin vazgeçilmez abur cuburu renkli ve tatlı jelibonlardır."
    },
    {
        "soru": "8. Merve’nin en sevdiği arkadaşı kim?",
        "secenekler": ["Sude", "Sude", "Sude", "Sude"],
        "dogru": "Sude",
        "grup": "Yakın Çevre",
        "aciklama": "Merve'nin en yakın ve en sevdiği arkadaşı Sude'dir."
    },
    {
        "soru": "9. Merve’nin anne ve babasının ismi ne?",
        "secenekler": ["Emel ve Gökhan", "Emine ve Gökhan", "Fatma ve Ahmet", "Emine ve Murat"],
        "dogru": "Emine ve Gökhan",
        "grup": "Temel Bilgiler",
        "aciklama": "Merve'nin annesinin adı Emine, babasının adı ise Gökhan'dır."
    },
    {
        "soru": "10. Merve’nin burcu ne?",
        "secenekler": ["Boğa", "Balık", "İkizler", "Koç"],
        "dogru": "Koç",
        "grup": "Kişilik",
        "aciklama": "23 Mart doğumlu olduğu için Merve'nin burcu Koç'tur."
    },
    {
        "soru": "11. Merve’nin en sevdiği makyaj malzemesi ne?",
        "secenekler": ["Ruj", "Maskara", "Far", "Allık"],
        "dogru": "Far",
        "grup": "Zevkler",
        "aciklama": "Merve'nin makyaj çantasındaki en sevdiği ürün göz farıdır."
    }
]

# Session state başlatma
if "soru_index" not in st.session_state:
    st.session_state.soru_index = 0
if "cevaplar" not in st.session_state:
    st.session_state.cevaplar = [None] * len(SORULAR)
if "bitti" not in st.session_state:
    st.session_state.bitti = False
if "konfeti_calisti" not in st.session_state:
    st.session_state.konfeti_calisti = False

st.markdown("""
<div class="hero-box">
    <h1>🎀 Merve'yi Ne Kadar Tanıyorsun? 🎀</h1>
    <p>Sorular tek tek gelir; tüm soruları bitirdiğinde konfeti patlaması ve analiz ekranı açılır!</p>
</div>
""", unsafe_allow_html=True)

oyuncu_adi = st.text_input("Oyuncu Adı", placeholder="Adını yaz...", key="oyuncu_adi_input")

# Tek tek soru akışı
if not st.session_state.bitti:
    idx = st.session_state.soru_index
    s = SORULAR[idx]

    st.progress((idx + 1) / len(SORULAR))

    st.markdown(f"""
    <div class="question-card">
        <div class="question-meta">SORU {idx + 1} / {len(SORULAR)}</div>
        <p class="question-title">{s['soru']}</p>
    </div>
    """, unsafe_allow_html=True)

    onceki_secim = st.session_state.cevaplar[idx]
    secim = st.radio(
        label="Seçenekler",
        options=s["secenekler"],
        index=s["secenekler"].index(onceki_secim) if onceki_secim in s["secenekler"] else None,
        label_visibility="collapsed",
        key=f"radio_{idx}"
    )
    st.session_state.cevaplar[idx] = secim

    if secim is not None:
        if secim == s["dogru"]:
            st.success(f"Doğru! {s['aciklama']}")
        else:
            st.info(f"Not: {s['aciklama']}")

    col_geri, col_ileri = st.columns([1, 1])
    with col_geri:
        if st.button("⬅️ Önceki Soru", disabled=(idx == 0), use_container_width=True):
            st.session_state.soru_index -= 1
            st.rerun()

    with col_ileri:
        if idx < len(SORULAR) - 1:
            if st.button("Sonraki Soru ➡️", use_container_width=True):
                st.session_state.soru_index += 1
                st.rerun()
        else:
            if st.button("🎉 Yarışmayı Bitir ve Konfetiyi Patlat!", use_container_width=True):
                st.session_state.bitti = True
                st.session_state.konfeti_calisti = True
                st.rerun()

# Bitiş ekranı + konfeti + grafikler
else:
    if st.session_state.konfeti_calisti:
        st.balloons()
        konfeti_patlat()
        st.session_state.konfeti_calisti = False

    isim = oyuncu_adi.strip() if oyuncu_adi.strip() else "Yarışmacı"
    cevaplar = st.session_state.cevaplar

    dogru_sayisi = sum(1 for i, s in enumerate(SORULAR) if cevaplar[i] == s["dogru"])
    bos_sayisi = sum(1 for c in cevaplar if c is None)
    yanlis_sayisi = len(SORULAR) - dogru_sayisi - bos_sayisi
    puan = round((dogru_sayisi / len(SORULAR)) * 100)

    st.subheader(f"🎊 Tebrikler {isim}! Yarışma Bitti!")

    if puan == 100:
        st.success(f"Efsane performans {isim}! *{puan} puan* — Merve'yi senden iyi bilen yok! 💖")
    elif puan >= 70:
        st.success(f"Harikasın {isim}! *{puan} puan* — Merve'nin en yakınlarından birisin! 🎀")
    elif puan >= 40:
        st.info(f"Güzel deneme {isim}! *{puan} puan* — Biraz daha pratikle tam puan gelir! ✨")
    else:
        st.warning(f"Bir dahaki sefere {isim}! *{puan} puan* — Merve'yle biraz daha sohbet zamanı. 🥺")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Puan", f"{puan} / 100")
    m2.metric("Doğru", dogru_sayisi)
    m3.metric("Yanlış", yanlis_sayisi)
    m4.metric("Boş", bos_sayisi)

    grup_toplam, grup_dogru = {}, {}
    for i, s in enumerate(SORULAR):
        g = s["grup"]
        grup_toplam[g] = grup_toplam.get(g, 0) + 1
        grup_dogru.setdefault(g, 0)
        if cevaplar[i] == s["dogru"]:
            grup_dogru[g] += 1

    g1, g2 = st.columns(2)
    with g1:
        df_genel = pd.DataFrame({
            "Durum": ["Doğru", "Yanlış", "Boş"],
            "Sayı": [dogru_sayisi, yanlis_sayisi, bos_sayisi]
        })
        fig_pie = px.pie(
            df_genel, names="Durum", values="Sayı", hole=0.45,
            title=f"{isim} - Genel Dağılım",
            color="Durum",
            color_discrete_map={"Doğru": "#e06d93", "Yanlış": "#9e2a4b", "Boş": "#edd0d8"}
        )
        fig_pie.update_layout(paper_bgcolor="rgba(246,213,222,0.65)", font_color="#4f1a2d", title_x=0.5)
        st.plotly_chart(fig_pie, use_container_width=True)

    with g2:
        df_grup = pd.DataFrame({
            "Grup": list(grup_toplam.keys()),
            "Doğru": [grup_dogru[k] for k in grup_toplam.keys()]
        })
        fig_bar = px.bar(
            df_grup, x="Grup", y="Doğru", text="Doğru",
            title="Başlık Bazlı Doğru Sayısı",
            color="Grup",
            color_discrete_sequence=["#f29cb8", "#df7398", "#c8527a", "#a6385e"]
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(246,213,222,0.65)",
            plot_bgcolor="rgba(255,244,248,0.85)",
            font_color="#4f1a2d",
            title_x=0.5,
            showlegend=False,
            yaxis=dict(dtick=1)
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with st.expander("Tüm Sorular ve Açıklamalar"):
        for i, s in enumerate(SORULAR):
            c = cevaplar[i]
            if c == s["dogru"]:
                st.success(f"*{s['soru']}* → {c} | {s['aciklama']}")
            elif c is None:
                st.warning(f"*{s['soru']}* → Boş (Doğru: {s['dogru']}) | {s['aciklama']}")
            else:
                st.error(f"*{s['soru']}* → {c} (Doğru: {s['dogru']}) | {s['aciklama']}")

    c_tekrar, c_konfeti = st.columns(2)
    with c_tekrar:
        if st.button("🔄 Yeniden Başla", use_container_width=True):
            st.session_state.soru_index = 0
            st.session_state.cevaplar = [None] * len(SORULAR)
            st.session_state.bitti = False
            st.session_state.konfeti_calisti = False
            st.rerun()
    with c_konfeti:
        if st.button("🎊 Konfetiyi Tekrar Patlat", use_container_width=True):
            st.balloons()
            konfeti_patlat()
st.markdown("""
<style>
div[role="radiogroup"],
div[role="radiogroup"] label,
div[role="radiogroup"] p,
div[role="radiogroup"] span {
    color: #4f1a2d !important;
}

div[data-testid="stRadio"] > div {
    background-color: rgba(255, 244, 248, 0.96) !important;
    border-radius: 16px !important;
    padding: 12px 16px !important;
    border: 2px solid #e7b5c4 !important;
}

.stButton > button {
    background: linear-gradient(135deg, #f3a6bf, #e0769a) !important;
    color: #3d1020 !important;
    border: 2px solid #cf668b !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
}

.stButton > button:disabled {
    background: #f5dce4 !important;
    color: #8b5a6b !important;
    opacity: 1 !important;
}

input[type="text"] {
    background-color: #fff6f9 !important;
    color: #4f1a2d !important;
    border: 2px solid #e2a8ba !important;
}
</style>
""", unsafe_allow_html=True)
