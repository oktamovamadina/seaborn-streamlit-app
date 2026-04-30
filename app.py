import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Ob-havo ma'lumotlari tahlili",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

sns.set_theme(style="whitegrid", context="notebook")

# -----------------------------
# CSS
# -----------------------------
st.markdown(
    """
    <style>
    #MainMenu, footer, header {visibility: hidden;}
    [data-testid="stToolbar"] {display: none;}
    [data-testid="stDecoration"] {display: none;}

    .block-container {
        padding-top: 0.6rem;
        padding-bottom: 2rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #eef5ff 0%, #f7fbff 100%);
        border-right: 1px solid #dbe7f3;
    }

    section[data-testid="stSidebar"] .block-container {
        padding-top: 0rem !important;
        padding-bottom: 1rem !important;
    }

    [data-testid="stSidebarUserContent"] {
        padding-top: 0rem !important;
        margin-top: -1.35rem !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stSidebarHeader"] {
        min-height: 2.2rem !important;
        height: 2.2rem !important;
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        margin-bottom: 0rem !important;
    }

    .sidebar-top-title {
        font-size: 20px;
        font-weight: 800;
        color: #183b56;
        margin-top: 0 !important;
        margin-bottom: 6px !important;
        padding-top: 0 !important;
    }

    .sidebar-top-text {
        font-size: 15px;
        color: #486581;
        line-height: 1.7;
        margin-bottom: 12px;
    }

    .sidebar-info-card {
        background: linear-gradient(135deg, #66a6ff 0%, #89f7fe 100%);
        border-radius: 20px;
        padding: 18px 16px;
        box-shadow: 0 8px 20px rgba(102, 166, 255, 0.22);
        margin-top: 10px;
        margin-bottom: 14px;
        color: white;
    }

    .sidebar-info-title {
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .sidebar-info-text {
        font-size: 14px;
        line-height: 1.8;
        color: white;
    }

    .hero-box {
        background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);
        padding: 28px 30px;
        border-radius: 26px;
        color: white;
        box-shadow: 0 12px 28px rgba(102,166,255,0.25);
        margin-bottom: 18px;
    }

    .hero-title {
        font-size: 34px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 17px;
        opacity: 0.96;
    }

    .intro-box {
        background: linear-gradient(135deg, #ffffff 0%, #f8fbff 100%);
        border: 1px solid #e6eef7;
        border-radius: 18px;
        padding: 16px 18px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.05);
        margin-bottom: 18px;
        color: #334e68;
        line-height: 1.8;
        font-size: 16px;
    }

    .nice-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fbff 100%);
        border: 1px solid #e6eef7;
        border-radius: 18px;
        padding: 18px 20px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.05);
        height: 130px;
    }

    .card-title {
        font-size: 15px;
        color: #5b7083;
        margin-bottom: 10px;
    }

    .card-value {
        font-size: 30px;
        font-weight: 700;
        color: #16324f;
    }

    .card-subtitle {
        font-size: 14px;
        color: #6d8194;
        margin-top: 8px;
    }

    .section-box {
        margin-top: 8px;
        margin-bottom: 10px;
        padding: 11px 15px;
        border-left: 5px solid #6c8cff;
        background: #f4f7ff;
        border-radius: 10px;
        font-size: 22px;
        font-weight: 700;
        color: #183b56;
    }

    .bottom-note {
        margin-top: 14px;
        font-size: 14px;
        color: #6b7785;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Data
# -----------------------------
data = {
    "Oy": [
        "Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun",
        "Iyul", "Avgust", "Sentabr", "Oktabr", "Noyabr", "Dekabr"
    ],
    "Harorat": [2, 4, 10, 16, 22, 28, 32, 30, 24, 17, 10, 4],
    "Namlik": [78, 74, 68, 62, 57, 49, 44, 46, 55, 64, 72, 80],
    "Shamol_tezligi": [12, 11, 10, 9, 8, 7, 6, 6, 8, 9, 10, 11],
    "Bosim": [1018, 1016, 1014, 1012, 1010, 1008, 1006, 1007, 1010, 1013, 1015, 1017],
    "Yogingarchilik": [42, 38, 45, 50, 35, 20, 10, 8, 18, 30, 40, 48],
}

df = pd.DataFrame(data)

# -----------------------------
# Helper functions
# -----------------------------
def nice_card(title: str, value: str, subtitle: str):
    st.markdown(
        f"""
        <div class="nice-card">
            <div class="card-title">{title}</div>
            <div class="card-value">{value}</div>
            <div class="card-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def section_title(text: str):
    st.markdown(f"""<div class="section-box">{text}</div>""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.markdown('<div class="sidebar-top-title">⚙️ Boshqaruv paneli</div>', unsafe_allow_html=True)
st.sidebar.markdown(
    '<div class="sidebar-top-text">Grafiklarni oddiy filtrlash uchun shu bo‘limdan foydalaning.</div>',
    unsafe_allow_html=True,
)

selected_months = st.sidebar.multiselect(
    "Oylarni tanlang",
    options=df["Oy"].tolist(),
    default=df["Oy"].tolist(),
)

selected_columns = st.sidebar.multiselect(
    "Heatmap uchun ustunlar",
    options=["Harorat", "Namlik", "Shamol_tezligi", "Bosim", "Yogingarchilik"],
    default=["Harorat", "Namlik", "Shamol_tezligi", "Bosim", "Yogingarchilik"],
)

st.sidebar.markdown(
    """
    <div class="sidebar-info-card">
        <div class="sidebar-info-title">📘 Dastur haqida</div>
        <div class="sidebar-info-text">
            <b>Fan:</b> Ma'lumotlarni intellektual tahlili<br>
            <b>Mavzu:</b> Ob-havo ma'lumotlarini Seaborn yordamida vizual tahlil qilish<br>
            <b>Muallif F.I.Sh.:</b> Rayimjonova Nozimaxon Ma'murjon qizi<br>
            <b>Guruh:</b> 511-24 guruh talabasi
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

filtered_df = df[df["Oy"].isin(selected_months)].reset_index(drop=True)

if filtered_df.empty:
    st.warning("Kamida bitta oy tanlang.")
    st.stop()

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">🌦️ Ob-havo ma'lumotlarini vizual tahlil qilish</div>
        <div class="hero-subtitle">
            Seaborn yordamida heatmap, boxplot, scatterplot va lineplot ko‘rinishida tahlil
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="intro-box">
        Bu dastur oylar bo‘yicha ob-havo ma’lumotlarini chiroyli va tushunarli tarzda ko‘rsatadi.
        Har bir grafik alohida ma’noga ega:
        <b>heatmap</b> — bog‘lanish,
        <b>boxplot</b> — taqsimot,
        <b>scatterplot</b> — aloqa,
        <b>lineplot</b> — vaqt bo‘yicha o‘zgarish.
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Summary cards
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    nice_card("O‘rtacha harorat", f"{filtered_df['Harorat'].mean():.1f} °C", "Tanlangan oylar bo‘yicha")
with col2:
    nice_card("O‘rtacha namlik", f"{filtered_df['Namlik'].mean():.1f} %", "Havo namligi darajasi")
with col3:
    nice_card("Maksimal bosim", f"{filtered_df['Bosim'].max()} hPa", "Tanlangan oylar ichida")
with col4:
    nice_card("Jami yog‘ingarchilik", f"{filtered_df['Yogingarchilik'].sum()} mm", "Yillik yig‘indi")

st.markdown("<br>", unsafe_allow_html=True)

# -----------------------------
# Data table
# -----------------------------
section_title("1. Ma’lumotlar jadvali")
st.dataframe(filtered_df, width="stretch", hide_index=True)

# -----------------------------
# Plots row 1
# -----------------------------
left, right = st.columns(2)

with left:
    section_title("2. Heatmap")
    if len(selected_columns) >= 2:
        fig, ax = plt.subplots(figsize=(8, 5))
        corr = filtered_df[selected_columns].corr()
        sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f", linewidths=0.5, ax=ax)
        ax.set_title("Ko‘rsatkichlar o‘rtasidagi bog‘lanish", fontsize=13)
        st.pyplot(fig, width="stretch")
        st.info("Heatmap sonli ustunlar bir-biriga qanchalik bog‘liq ekanini ko‘rsatadi.")
    else:
        st.warning("Heatmap chiqishi uchun kamida 2 ta ustun tanlang.")

with right:
    section_title("3. Boxplot")
    plot_cols = ["Harorat", "Namlik", "Shamol_tezligi", "Bosim", "Yogingarchilik"]
    long_df = filtered_df.melt(
        id_vars="Oy",
        value_vars=plot_cols,
        var_name="Ko‘rsatkich",
        value_name="Qiymat"
    )
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=long_df, x="Ko‘rsatkich", y="Qiymat", ax=ax)
    ax.set_title("Ko‘rsatkichlarning taqsimoti", fontsize=13)
    ax.tick_params(axis="x", rotation=15)
    st.pyplot(fig, width="stretch")
    st.info("Boxplot ma’lumotlarning minimum, maksimum, median va chet qiymatlarini ko‘rsatadi.")

# -----------------------------
# Plots row 2
# -----------------------------
left2, right2 = st.columns(2)

with left2:
    section_title("4. Scatterplot")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(
        data=filtered_df,
        x="Namlik",
        y="Harorat",
        hue="Bosim",
        size="Shamol_tezligi",
        sizes=(80, 280),
        palette="viridis",
        ax=ax,
    )
    for _, row in filtered_df.iterrows():
        ax.text(row["Namlik"] + 0.3, row["Harorat"], row["Oy"], fontsize=8)
    ax.set_title("Namlik va harorat orasidagi aloqa", fontsize=13)
    st.pyplot(fig, width="stretch")
    st.info("Bu grafikda bosim rang bilan, shamol tezligi esa nuqta hajmi bilan ko‘rsatilgan.")

with right2:
    section_title("5. Lineplot")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.lineplot(data=filtered_df, x="Oy", y="Harorat", marker="o", linewidth=2.5, label="Harorat", ax=ax)
    sns.lineplot(data=filtered_df, x="Oy", y="Namlik", marker="o", linewidth=2.5, label="Namlik", ax=ax)
    sns.lineplot(data=filtered_df, x="Oy", y="Yogingarchilik", marker="o", linewidth=2.5, label="Yog‘ingarchilik", ax=ax)
    ax.set_title("Oylar bo‘yicha o‘zgarish", fontsize=13)
    ax.tick_params(axis="x", rotation=25)
    st.pyplot(fig, width="stretch")
    st.info("Lineplot vaqt bo‘yicha qiymatlarning qanday o‘zgarishini ko‘rsatadi.")

# -----------------------------
# Conclusion
# -----------------------------
section_title("6. Qisqa xulosa")
st.success(
    "Ushbu dasturda ob-havo ma’lumotlari Seaborn yordamida vizual tahlil qilindi. "
    "Bunda heatmap orqali bog‘lanishlar, boxplot orqali taqsimot, scatterplot orqali o‘zaro aloqa, "
    "lineplot orqali esa oylar bo‘yicha o‘zgarishlar aniq ko‘rsatildi."
)

st.markdown(
    """<div class="bottom-note">Ob-havo ma'lumotlar tahlili - Rayimjonova Nozimaxon</div>""",
    unsafe_allow_html=True,
)