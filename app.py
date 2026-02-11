import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- Sayfa Ayarları ---
st.set_page_config(
    page_title="İki Kare Farkı Görselleştirici",
    page_icon="📐",
    layout="centered"
)

# --- Başlık ve Açıklama ---
st.title("📐 Geometrik İspat: İki Kare Farkı")
st.markdown("""
Bu uygulama ile **a² - b² = (a - b) · (a + b)** özdeşliğini geometrik olarak ispatlayacağız.
Adımları takip ederek şeklin nasıl dönüştüğünü incele.
""")

# --- Kenar Çubuğu (Ayarlar) ---
st.sidebar.header("⚙️ Ayarlar")
st.sidebar.write("Karelerin kenar uzunluklarını belirle:")

a = st.sidebar.slider("Büyük Kare Kenarı (a)", min_value=5, max_value=20, value=12, step=1)
b = st.sidebar.slider("Küçük Kare Kenarı (b)", min_value=1, max_value=a-1, value=4, step=1)

# Güvenlik kontrolü (b, a'dan büyük olamaz)
if b >= a:
    st.sidebar.error("Hata: Küçük kare (b), büyük kareden (a) küçük olmalı!")
    st.stop()

# --- Durum Yönetimi (Session State) ---
# Uygulamanın hangi adımda olduğunu hatırlar.
if 'adim' not in st.session_state:
    st.session_state.adim = 1

# --- Çizim Fonksiyonu (Matplotlib ile) ---
def sahne_ciz(adim, a, b):
    fig, ax = plt.subplots(figsize=(6, 6))
    
    # Eksenleri gizle ve sınırları belirle
    ax.set_xlim(-1, a + 5)
    ax.set_ylim(-1, a + 5)
    ax.axis('off')

    # Renkler
    renk_ana = '#3498db' # Mavi
    renk_kesilen = '#e74c3c' # Kırmızı
    renk_parca2 = '#f1c40f' # Sarı (Taşınan parça)

    if adim == 1:
        # ADIM 1: Başlangıç Hali
        # Büyük kare (a*a)
        rect_a = patches.Rectangle((0, 0), a, a, linewidth=2, edgecolor='black', facecolor=renk_ana, alpha=0.7)
        ax.add_patch(rect_a)
        # Küçük kare (b*b) - Kesilecek yer
        rect_b = patches.Rectangle((a-b, 0), b, b, linewidth=2, edgecolor='black', facecolor='white', hatch='//', alpha=0.9)
        ax.add_patch(rect_b)
        
        # Etiketler
        ax.text(a/2, a+0.5, f'a = {a}', ha='center', fontsize=12)
        ax.text(-0.5, a/2, f'a = {a}', va='center', rotation=90, fontsize=12)
        ax.text(a-b/2, -0.5, f'b={b}', ha='center', fontsize=10, color='red')
        ax.text(a/2, a/2, "a²", ha='center', va='center', fontsize=20, color='white', fontweight='bold')

    elif adim == 2:
        # ADIM 2: Kesilmiş "L" Şekli
        # L şeklini iki dikdörtgen olarak çizelim
        # Üstteki büyük dikdörtgen: (a) x (a-b)
        rect_top = patches.Rectangle((0, b), a, a-b, linewidth=2, edgecolor='black', facecolor=renk_ana, alpha=0.8)
        ax.add_patch(rect_top)
        # Soldaki dikey dikdörtgen: (a-b) x (b)
        rect_left = patches.Rectangle((0, 0), a-b, b, linewidth=2, edgecolor='black', facecolor=renk_parca2, alpha=0.8)
        ax.add_patch(rect_left)
        
        # Etiketler
        ax.text(a/2, a+0.5, f'a', ha='center')
        ax.text(-0.5, b + (a-b)/2, f'a-b', va='center', rotation=90)
        ax.text((a-b)/2, b/2, "Parça 2", ha='center', va='center', fontsize=10)
        ax.text(a/2, b + (a-b)/2, "Parça 1 (a² - b²)", ha='center', va='center', fontsize=12, color='white')

    elif adim == 3:
        # ADIM 3: Dikdörtgen Hali
        # Parça 1 (Üstteki Mavi) olduğu yerde kalır
        rect_top = patches.Rectangle((0, b), a, a-b, linewidth=2, edgecolor='black', facecolor=renk_ana, alpha=0.8)
        ax.add_patch(rect_top)
        
        # Parça 2 (Sarı) sağ tarafa taşınır
        # Yeni konumu: x=a, y=b
        # Boyutları: b (genişlik) x (a-b) (yükseklik) -- DİKKAT: Döndürüldü!
        rect_moved = patches.Rectangle((a, b), b, a-b, linewidth=2, edgecolor='black', facecolor=renk_parca2, alpha=0.8)
        ax.add_patch(rect_moved)
        
        # Yeni dikdörtgenin toplam kenar etiketleri
        # Üst kenar (a + b)
        ax.annotate(f'Toplam Uzun Kenar: a + b = {a+b}', xy=(0, a+0.2), xytext=((a+b)/2, a+2),
            arrowprops=dict(arrowstyle='<->', color='black'), ha='center', fontsize=12, fontweight='bold')
        
        # Yan kenar (a - b)
        ax.text(a+b+0.5, b + (a-b)/2, f'Kısa Kenar: a-b = {a-b}', va='center', rotation=270, fontsize=12, fontweight='bold')

    return fig

# --- Arayüz Düzeni ---

col1, col2 = st.columns([3, 2])

with col1:
    # Grafiği çiz ve göster
    st.pyplot(sahne_ciz(st.session_state.adim, a, b))

with col2:
    st.subheader("Adım Kontrolü")
    
    # Adıma göre açıklamalar ve butonlar
    if st.session_state.adim == 1:
        st.info("Başlangıç: Elimizde a kenarlı mavi bir kare var. Köşesinden b kenarlı beyaz alanı kesip atacağız.")
        st.latex(f"Alan = a^2 = {a}^2 = {a*a}")
        if st.button("✂️ KAREYİ KES (b² çıkar)"):
            st.session_state.adim = 2
            st.rerun()

    elif st.session_state.adim == 2:
        st.info("Şu an elimizde 'L' şeklinde bir parça kaldı. Bu alan a² - b²'dir.")
        st.latex(f"Kalan Alan = a^2 - b^2 = {a*a} - {b*b} = {a*a - b*b}")
        st.write("Şimdi alttaki sarı parçayı (Parça 2) alıp, mavi parçanın yanına taşıyacağız.")
        if st.button("➡️ PARÇAYI TAŞI VE BİRLEŞTİR"):
            st.session_state.adim = 3
            st.rerun()
            
    elif st.session_state.adim == 3:
        st.success("TEBRİKLER! Parçaları birleştirerek bir dikdörtgen elde ettin.")
        st.write("Oluşan yeni dikdörtgenin alanına bakalım:")
        st.latex(r"Alan = (\text{Uzun Kenar}) \cdot (\text{Kısa Kenar})")
        st.latex(f"Alan = (a+b) \cdot (a-b)")
        st.latex(f"Alan = ({a}+{b}) \cdot ({a}-{b}) = {a+b} \cdot {a-b} = {(a+b)*(a-b)}")
        
        st.balloons()
        
        if st.button("🔄 BAŞA DÖN"):
            st.session_state.adim = 1
            st.rerun()

# --- Alt Bilgi ---
st.markdown("---")
st.caption("Bu uygulama, matematiksel özdeşliklerin görsel ispatı için hazırlanmıştır.")
