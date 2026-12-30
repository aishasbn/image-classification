import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import streamlit as st

st.set_page_config(
    page_title="Aisha Sabina · Image Classification",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

ASSETS_DIR = Path(__file__).parent / "assets"
DATA_PATH = ASSETS_DIR / "experiments_data.json"


@st.cache_data
def load_experiment_data():
    with open(DATA_PATH, encoding="utf-8") as fp:
        return json.load(fp)


def inject_editorial_theme():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        :root {
            --bg-cream: #FAF9F6;
            --ink: #18181B;
            --muted: #52525B;
            --subtle: #71717A;
            --border: rgba(24, 24, 27, 0.09);
            --card-bg: rgba(255, 255, 255, 0.76);
            --purple: #9333EA;
            --pink: #EC4899;
        }

        /* Force transparent header & toolbar (Share, Favorite, GitHub, Deploy) */
        header[data-testid="stHeader"],
        div[data-testid="stToolbar"],
        div[data-testid="stDecoration"],
        .stAppToolbar {
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
            backdrop-filter: none !important;
        }

        header[data-testid="stHeader"] button,
        header[data-testid="stHeader"] a,
        div[data-testid="stToolbar"] button,
        div[data-testid="stToolbar"] a {
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
            color: #18181B !important;
        }

        header[data-testid="stHeader"] button:hover,
        header[data-testid="stHeader"] a:hover,
        div[data-testid="stToolbar"] button:hover,
        div[data-testid="stToolbar"] a:hover {
            background: rgba(24, 24, 27, 0.06) !important;
            border-radius: 8px;
        }

        header[data-testid="stHeader"] svg,
        div[data-testid="stToolbar"] svg {
            color: #18181B !important;
            fill: currentColor !important;
        }

        /* Main app background with warm off-white + soft ambient purple-to-pink glow + subtle grain */
        .stApp {
            background-color: var(--bg-cream);
            background-image:
                radial-gradient(ellipse 65% 50% at 88% 8%, rgba(168, 85, 247, 0.16), transparent 60%),
                radial-gradient(ellipse 55% 45% at 14% 20%, rgba(236, 72, 153, 0.13), transparent 58%),
                radial-gradient(ellipse 60% 50% at 75% 88%, rgba(217, 70, 239, 0.10), transparent 62%);
            color: var(--ink) !important;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Subtle SVG noise grain overlay */
        .stApp::before {
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;
            opacity: 0.035;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)'/%3E%3C/svg%3E");
        }

        .block-container {
            position: relative;
            z-index: 1;
            max-width: 1180px;
            padding-top: 2.2rem;
            padding-bottom: 4rem;
        }

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #FAF9F6 !important;
            border-right: 1px solid var(--border);
        }

        section[data-testid="stSidebar"] * {
            color: #18181B;
        }

        section[data-testid="stSidebar"] code {
            background: rgba(147, 51, 234, 0.10) !important;
            color: #6B21A8 !important;
            padding: 0.12rem 0.38rem;
            border-radius: 6px;
            font-size: 0.78rem;
        }

        section[data-testid="stSidebar"] .stRadio > label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #52525B !important;
            margin-bottom: 0.4rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label {
            padding: 0.58rem 0.8rem;
            border-radius: 10px;
            border: 1px solid rgba(24, 24, 27, 0.07);
            background: rgba(255, 255, 255, 0.65);
            transition: all 0.18s ease;
            margin-bottom: 0.35rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label p,
        section[data-testid="stSidebar"] div[role="radiogroup"] > label span,
        section[data-testid="stSidebar"] div[role="radiogroup"] > label div {
            color: #18181B !important;
            font-weight: 500;
            font-size: 0.9rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            background: rgba(147, 51, 234, 0.08);
            border-color: rgba(147, 51, 234, 0.25);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"],
        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
            background: linear-gradient(135deg, rgba(147, 51, 234, 0.11), rgba(236, 72, 153, 0.10)) !important;
            border-color: rgba(147, 51, 234, 0.35) !important;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {
            color: #581C87 !important;
            font-weight: 600;
        }

        /* Inline code & tabs contrast */
        code {
            background: rgba(147, 51, 234, 0.09) !important;
            color: #6B21A8 !important;
            padding: 0.1rem 0.35rem;
            border-radius: 5px;
        }

        button[data-baseweb="tab"] p {
            color: #18181B !important;
        }

        /* Editorial Typography */
        .editorial-kicker {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.74rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: var(--purple);
            margin-bottom: 0.5rem;
            display: inline-block;
        }

        .editorial-title {
            font-family: 'Instrument Serif', Georgia, serif;
            font-size: clamp(2.3rem, 4.2vw, 3.6rem);
            line-height: 1.04;
            font-weight: 400;
            color: var(--ink);
            margin: 0 0 0.75rem 0;
            letter-spacing: -0.02em;
        }

        .editorial-title em {
            font-style: italic;
            background: linear-gradient(120deg, #9333EA, #EC4899);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .editorial-subtitle {
            font-size: 1.02rem;
            line-height: 1.65;
            color: var(--muted);
            max-width: 72ch;
            margin-bottom: 1.75rem;
        }

        .section-heading {
            font-family: 'Instrument Serif', Georgia, serif;
            font-size: 1.85rem;
            font-weight: 400;
            color: var(--ink);
            margin: 1.8rem 0 0.75rem 0;
            letter-spacing: -0.01em;
        }

        /* Glassmorphic Editorial Cards */
        .ed-card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 1.25rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 24px -8px rgba(24, 24, 27, 0.05);
        }

        .ed-kpi-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.7rem;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            color: var(--subtle);
            margin-bottom: 0.35rem;
        }

        .ed-kpi-value {
            font-family: 'Instrument Serif', Georgia, serif;
            font-size: 2.25rem;
            line-height: 1.05;
            color: var(--ink);
        }

        .ed-kpi-note {
            font-size: 0.82rem;
            color: var(--muted);
            margin-top: 0.35rem;
        }

        /* Pills & Badges */
        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin: 0.5rem 0 0.25rem 0;
        }

        .pill {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            padding: 0.24rem 0.62rem;
            border-radius: 999px;
            background: rgba(24, 24, 27, 0.045);
            border: 1px solid rgba(24, 24, 27, 0.08);
            color: var(--ink);
        }

        .pill-accent {
            background: linear-gradient(135deg, rgba(147, 51, 234, 0.11), rgba(236, 72, 153, 0.11));
            border-color: rgba(147, 51, 234, 0.22);
            color: #6B21A8;
        }

        .hairline {
            height: 1px;
            background: var(--border);
            margin: 1.5rem 0;
        }

        /* Clean dataframe & image framing */
        div[data-testid="stImage"] img {
            border-radius: 12px;
            border: 1px solid var(--border);
            background: #FFFFFF;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(kicker: str, title_html: str, subtitle: str, pills: list[str] | None = None):
    pills_html = ""
    if pills:
        items = "".join(
            f'<span class="pill {"pill-accent" if i == 0 else ""}">{p}</span>'
            for i, p in enumerate(pills)
        )
        pills_html = f'<div class="pill-row">{items}</div>'

    st.markdown(
        f"""
        <div style="margin-bottom: 1.25rem;">
            <span class="editorial-kicker">{kicker}</span>
            <h1 class="editorial-title">{title_html}</h1>
            <p class="editorial-subtitle">{subtitle}</p>
            {pills_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(label: str, value: str, note: str):
    st.markdown(
        f"""
        <div class="ed-card">
            <div class="ed-kpi-label">{label}</div>
            <div class="ed-kpi-value">{value}</div>
            <div class="ed-kpi-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly(fig: go.Figure, height: int = 360) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(255,255,255,0.72)",
        plot_bgcolor="rgba(255,255,255,0.85)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#18181B", size=12),
        title_font=dict(family="Plus Jakarta Sans, sans-serif", color="#18181B", size=15),
        margin=dict(l=24, r=48, t=52, b=32),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0)",
            font=dict(color="#18181B", size=12),
        ),
        xaxis=dict(
            gridcolor="rgba(24,24,27,0.08)",
            zerolinecolor="rgba(24,24,27,0.15)",
            tickfont=dict(color="#27272A", size=11),
            title_font=dict(color="#18181B", size=12),
        ),
        yaxis=dict(
            gridcolor="rgba(24,24,27,0.08)",
            zerolinecolor="rgba(24,24,27,0.15)",
            tickfont=dict(color="#27272A", size=11),
            title_font=dict(color="#18181B", size=12),
        ),
    )
    return fig


def plot_history_charts(history: list[dict], title_prefix: str):
    df = pd.DataFrame(history)
    col1, col2 = st.columns(2)

    with col1:
        fig_acc = go.Figure()
        fig_acc.add_trace(
            go.Scatter(
                x=df["epoch"],
                y=df["accuracy"] * 100,
                mode="lines+markers",
                name="Train Accuracy",
                line=dict(color="#9333EA", width=2.5),
                marker=dict(size=6),
            )
        )
        if "val_accuracy" in df.columns:
            fig_acc.add_trace(
                go.Scatter(
                    x=df["epoch"],
                    y=df["val_accuracy"] * 100,
                    mode="lines+markers",
                    name="Val Accuracy",
                    line=dict(color="#EC4899", width=2.5, dash="dot"),
                    marker=dict(size=6),
                )
            )
        fig_acc.update_layout(title=f"{title_prefix} — Accuracy (%)", xaxis_title="Epoch", yaxis_title="Accuracy (%)")
        st.plotly_chart(style_plotly(fig_acc, 320), width="stretch")

    with col2:
        fig_loss = go.Figure()
        fig_loss.add_trace(
            go.Scatter(
                x=df["epoch"],
                y=df["loss"],
                mode="lines+markers",
                name="Train Loss",
                line=dict(color="#7C3AED", width=2.5),
                marker=dict(size=6),
            )
        )
        if "val_loss" in df.columns:
            fig_loss.add_trace(
                go.Scatter(
                    x=df["epoch"],
                    y=df["val_loss"],
                    mode="lines+markers",
                    name="Val Loss",
                    line=dict(color="#F43F5E", width=2.5, dash="dot"),
                    marker=dict(size=6),
                )
            )
        fig_loss.update_layout(title=f"{title_prefix} — Loss", xaxis_title="Epoch", yaxis_title="Loss")
        st.plotly_chart(style_plotly(fig_loss, 320), width="stretch")


def show_saved_image(rel_path: str, caption: str):
    full_path = Path(__file__).parent / rel_path
    if full_path.exists():
        img = Image.open(full_path)
        st.image(img, caption=caption, width="stretch")
    else:
        st.warning(f"Gambar tidak ditemukan: {rel_path}")


def page_overview(data: dict):
    render_hero(
        kicker="PORTOFOLIO TUGAS · AISHA SABINA (3123600058)",
        title_html="<em>Image Classification</em>",
        subtitle=(
            "Ringkasan eksperimen klasifikasi citra & deep learning dari 4 notebook praktikum — "
            "mencakup uji coba Learning Rate pada SGD, Transfer Learning VGG19 pada CIFAR-10, "
            "rancangan Simple CNN CIFAR-10, serta CNN & MLP pada MNIST & Fashion-MNIST."
        ),
        pills=[
            "TensorFlow & Keras",
            "VGG19 ImageNet",
            "CNN & MLP",
            "CIFAR-10 · MNIST · Fashion-MNIST",
            "Scikit-Learn · Pandas · Matplotlib",
        ],
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Notebook", "04", "Modul eksperimen terdokumentasi")
    with k2:
        render_kpi_card("Akurasi Tertinggi", "98.82%", "CNN pada MNIST Handwritten Digits")
    with k3:
        render_kpi_card("Fashion-MNIST CNN", "91.24%", "Mengungguli MLP (87.83%)")
    with k4:
        render_kpi_card("CIFAR-10 VGG19", "83.40%", "Transfer Learning 30 Epochs")

    st.markdown('<h2 class="section-heading">Perbandingan Performa Model Antar Eksperimen</h2>', unsafe_allow_html=True)

    summary_rows = [
        {
            "Notebook": "04 · MNIST & Fashion",
            "Eksperimen": "MNIST Digits CNN",
            "Dataset": "MNIST (28×28 Grayscale)",
            "Arsitektur": "2× Conv2D + MaxPool + Dense(64)",
            "Optimizer": "Adam",
            "Epoch": "5",
            "Test Accuracy (%)": 98.82,
            "Test Loss": 0.0368,
        },
        {
            "Notebook": "04 · MNIST & Fashion",
            "Eksperimen": "Fashion-MNIST CNN (Modul 3.3)",
            "Dataset": "Fashion-MNIST (28×28 Grayscale)",
            "Arsitektur": "2× Conv2D(64) + MaxPool + Dense(128)",
            "Optimizer": "Adam",
            "Epoch": "10",
            "Test Accuracy (%)": 91.24,
            "Test Loss": 0.3014,
        },
        {
            "Notebook": "04 · MNIST & Fashion",
            "Eksperimen": "Fashion-MNIST MLP (Modul 3.1)",
            "Dataset": "Fashion-MNIST (28×28 Grayscale)",
            "Arsitektur": "Flatten + Dense(128) + Dense(10)",
            "Optimizer": "Adam",
            "Epoch": "5",
            "Test Accuracy (%)": 87.83,
            "Test Loss": 0.3443,
        },
        {
            "Notebook": "04 · MNIST & Fashion",
            "Eksperimen": "Fashion-MNIST Callback (Modul 3.2)",
            "Dataset": "Fashion-MNIST (28×28 Grayscale)",
            "Arsitektur": "Flatten + Dense(512) + MyCallback (>60%)",
            "Optimizer": "Adam",
            "Epoch": "1 (Early Stop)",
            "Test Accuracy (%)": 83.46,
            "Test Loss": 0.4366,
        },
        {
            "Notebook": "02 · Transfer Learning",
            "Eksperimen": "CIFAR-10 VGG19 (30 Epochs)",
            "Dataset": "CIFAR-10 (32×32 RGB)",
            "Arsitektur": "VGG19 (ImageNet) + 4 Dense + Dropout(0.3)",
            "Optimizer": "SGD (lr=0.001, mom=0.9)",
            "Epoch": "30",
            "Test Accuracy (%)": 83.40,
            "Test Loss": 0.9412,
        },
        {
            "Notebook": "03 · Simple CNN",
            "Eksperimen": "CIFAR-10 Simple CNN (Step 05)",
            "Dataset": "CIFAR-10 (32×32 RGB)",
            "Arsitektur": "1× Conv2D(32) + MaxPool + Dropout(0.25)",
            "Optimizer": "RMSprop (lr=0.0001)",
            "Epoch": "5",
            "Test Accuracy (%)": 48.50,
            "Test Loss": 1.5147,
        },
        {
            "Notebook": "03 · Simple CNN",
            "Eksperimen": "Fashion-MNIST CNN (Modul 2.3)",
            "Dataset": "Fashion-MNIST (28×28 Grayscale)",
            "Arsitektur": "2× Conv2D(64) + MaxPool + Dense(128)",
            "Optimizer": "Adam",
            "Epoch": "5",
            "Test Accuracy (%)": 90.47,
            "Test Loss": None,
        },
        {
            "Notebook": "03 · Simple CNN",
            "Eksperimen": "Fashion-MNIST MLP (Modul 2.1)",
            "Dataset": "Fashion-MNIST (28×28 Grayscale)",
            "Arsitektur": "Flatten + Dense(128) + Dense(10)",
            "Optimizer": "Adam",
            "Epoch": "5",
            "Test Accuracy (%)": 86.00,
            "Test Loss": None,
        },
    ]
    df_sum = pd.DataFrame(summary_rows)

    col_chart, col_insight = st.columns([1.45, 1])
    with col_chart:
        fig = px.bar(
            df_sum.sort_values("Test Accuracy (%)", ascending=True),
            x="Test Accuracy (%)",
            y="Eksperimen",
            color="Test Accuracy (%)",
            color_continuous_scale=["#F472B6", "#C084FC", "#9333EA"],
            text="Test Accuracy (%)",
            orientation="h",
            title="Perbandingan Test Accuracy (%) pada Model Terlatih",
        )
        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            textfont=dict(color="#18181B", size=12),
            cliponaxis=False,
        )
        fig.update_layout(coloraxis_showscale=False, xaxis_range=[0, 114])
        st.plotly_chart(style_plotly(fig, 360), width="stretch")

    with col_insight:
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">Temuan Utama</div>
                <p style="margin:0.4rem 0; color:#27272A; line-height:1.6;">
                    <strong>1. CNN vs MLP pada Citra Spasial:</strong> Pada Fashion-MNIST, CNN mencapai <strong>91.24%</strong>
                    dibandingkan MLP dasar <strong>87.83%</strong> karena lapisan konvolusi mengekstrak fitur lokal (tepi, kerah, sol sepatu).
                </p>
                <p style="margin:0.6rem 0; color:#27272A; line-height:1.6;">
                    <strong>2. Transfer Learning untuk Citra RGB:</strong> CIFAR-10 memiliki kompleksitas warna 3-channel (32×32×3).
                    Pemanfaatan bobot pre-trained <strong>VGG19 ImageNet</strong> mendorong akurasi uji hingga <strong>83.40%</strong>.
                </p>
                <p style="margin:0.6rem 0 0 0; color:#27272A; line-height:1.6;">
                    <strong>3. Sensitivitas Learning Rate:</strong> Rentang optimal SGD berada pada <strong>0.01 – 0.001</strong>;
                    nilai terlalu besar (1.0) memicu osilasi, sedangkan terlalu kecil (≤1e-4) membuat bobot stagnan.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.dataframe(df_sum, width="stretch", hide_index=True)

    st.markdown('<h2 class="section-heading">Ringkasan Isi Tiap Notebook</h2>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">01 · 01_Uji_Coba_Learning_Rate (1).ipynb</div>
                <h4 style="margin:0.2rem 0 0.5rem 0;">Eksperimen Pengaruh Learning Rate</h4>
                <p style="color:#52525B; font-size:0.92rem; line-height:1.55;">
                    Membangun dataset klasifikasi 2D sintetis (<code>make_blobs</code>, 1.000 sampel, 3 kelas) dan menguji
                    8 nilai learning rate SGD dari <code>1.0</code> hingga <code>1e-7</code> selama 200 epoch.
                </p>
            </div>
            <div class="ed-card">
                <div class="ed-kpi-label">03 · 03_Simple_CNN_Model_Cifar10.ipynb</div>
                <h4 style="margin:0.2rem 0 0.5rem 0;">Simple CNN CIFAR-10 &amp; 3 Modul Fashion-MNIST</h4>
                <p style="color:#52525B; font-size:0.92rem; line-height:1.55;">
                    Simple CNN 1-blok Conv2D pada CIFAR-10 mencapai <strong>48.50%</strong> (5 epochs, 82.8K params),
                    serta 3 modul Fashion-MNIST: MLP (<strong>86.00%</strong>), Callback &gt;85% (stop Epoch 2 di 86.99%),
                    dan CNN + Feature Maps (<strong>90.47%</strong>).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">02 · 02_ransfer_Learning_Cifar10.ipynb</div>
                <h4 style="margin:0.2rem 0 0.5rem 0;">Transfer Learning VGG19 pada CIFAR-10</h4>
                <p style="color:#52525B; font-size:0.92rem; line-height:1.55;">
                    Menggunakan backbone <strong>VGG19</strong> (<code>weights='imagenet'</code>) dengan custom Dense head
                    (21.24M parameter). Dilatih 3 epoch awal lalu 30 epoch lanjutan hingga test accuracy <strong>83.40%</strong>.
                </p>
            </div>
            <div class="ed-card">
                <div class="ed-kpi-label">04 · 3123600058_AISHA_SABINA_CNN_MNIST_Fashion.ipynb</div>
                <h4 style="margin:0.2rem 0 0.5rem 0;">Workshop Visi Komputer: MNIST & Fashion-MNIST</h4>
                <p style="color:#52525B; font-size:0.92rem; line-height:1.55;">
                    4 eksperimen tereksekusi: CNN MNIST Digits (<strong>98.82%</strong>), Fashion MLP (<strong>87.83%</strong>),
                    Fashion Custom Callback (<strong>83.46%</strong>), dan Fashion CNN + Feature Maps (<strong>91.24%</strong>).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_nb01_learning_rate(data: dict):
    render_hero(
        kicker="NOTEBOOK 01 · 01_Uji_Coba_Learning_Rate (1).ipynb",
        title_html="Analisis Pengaruh <em>Learning Rate</em> pada SGD",
        subtitle=(
            "Studi terkontrol menggunakan dataset 2D sintetis untuk mengamati bagaimana pemilihan learning rate "
            "memengaruhi stabilitas dan kecepatan konvergensi jaringan saraf tiruan."
        ),
        pills=["Scikit-Learn make_blobs", "Pandas", "Keras Sequential", "SGD Optimizer", "200 Epochs"],
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Dataset", "1.000", "Sampel 2D (Feature_A & Feature_B)")
    with k2:
        render_kpi_card("Distribusi Kelas", "3 Kelas", "334 / 333 / 333 (Seimbang)")
    with k3:
        render_kpi_card("Split Data", "50 / 50", "500 Train · 500 Test")
    with k4:
        render_kpi_card("Rentang LR", "8 Nilai", "1.0 hingga 1e-7 (200 Epoch)")

    col_left, col_right = st.columns([1.15, 1])
    with col_left:
        st.markdown('<h2 class="section-heading">Eksplorasi Data (EDA)</h2>', unsafe_allow_html=True)
        show_saved_image("assets/images/nb01_lr_cell22_0.png", "Scatter Plot Sebaran Data make_blobs (cluster_std=2.0)")

    with col_right:
        st.markdown('<h2 class="section-heading">Statistik & Arsitektur</h2>', unsafe_allow_html=True)
        eda_df = pd.DataFrame(
            [
                {"Kolom": "Feature_A", "Mean": -0.573171, "Std": 2.273080, "Min": -8.246384, "Max": 7.614610},
                {"Kolom": "Feature_B", "Mean": -4.883110, "Std": 3.987100, "Min": -14.512354, "Max": 4.065736},
                {"Kolom": "Label", "Mean": 0.999000, "Std": 0.817109, "Min": 0.0, "Max": 2.0},
            ]
        )
        st.dataframe(eda_df, width="stretch", hide_index=True)
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">Konfigurasi Model</div>
                <ul style="margin:0.4rem 0 0 1.1rem; color:#27272A; line-height:1.65; font-size:0.92rem;">
                    <li><strong>Input & Hidden:</strong> <code>Dense(50, input_dim=2, activation='relu', kernel_initializer='he_uniform')</code></li>
                    <li><strong>Output Layer:</strong> <code>Dense(3, activation='softmax')</code></li>
                    <li><strong>Loss & Optimizer:</strong> <code>categorical_crossentropy</code> dengan <code>SGD(learning_rate=lrate)</code></li>
                    <li><strong>Label Encoding:</strong> One-Hot Encoding via <code>keras.utils.to_categorical</code></li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<h2 class="section-heading">Visualisasi Kurva Belajar Tiap Learning Rate</h2>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        show_saved_image("assets/images/nb01_lr_cell32_1.png", "Learning Rate = 1.0 (Osilasi Tinggi / Tidak Stabil)")
    with c2:
        show_saved_image("assets/images/nb01_lr_cell33_2.png", "Learning Rate = 0.001 (Konvergen Stabil)")
    with c3:
        show_saved_image("assets/images/nb01_lr_cell34_3.png", "Learning Rate = 0.0001 (Belajar Sangat Lambat)")

    st.markdown('<h2 class="section-heading">Perbandingan Grid 8 Learning Rate (1.0 s.d. 1e-7)</h2>', unsafe_allow_html=True)
    col_grid, col_notes = st.columns([1.3, 1])
    with col_grid:
        show_saved_image("assets/images/nb01_lr_cell35_4.png", "Grid Kurva Akurasi Train vs Test untuk 8 Nilai Learning Rate")
    with col_notes:
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">Kesimpulan Eksperimen</div>
                <p style="margin:0.4rem 0; line-height:1.6;">
                    <strong>• LR Terlalu Tinggi (1.0, 0.1):</strong> Pembaruan bobot terlalu besar sehingga kurva akurasi
                    melompat-lompat ekstrem dan gagal stabil di titik minimum.
                </p>
                <p style="margin:0.6rem 0; line-height:1.6;">
                    <strong>• LR Optimal (0.01, 0.001):</strong> Memberikan kurva belajar paling mulus dan konsisten antara
                    data latih dan data uji sepanjang 200 epoch.
                </p>
                <p style="margin:0.6rem 0 0 0; line-height:1.6;">
                    <strong>• LR Terlalu Kecil (1e-4 s.d. 1e-7):</strong> Kurva cenderung mendatar (<em>flat</em>) karena
                    gradien pembaruan bobot terlalu kecil untuk mencapai konvergensi dalam 200 epoch.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_nb02_transfer_learning(data: dict):
    render_hero(
        kicker="NOTEBOOK 02 · 02_ransfer_Learning_Cifar10.ipynb",
        title_html="Transfer Learning <em>VGG19</em> pada CIFAR-10",
        subtitle=(
            "Pemanfaatan arsitektur pre-trained VGG19 (ImageNet) dengan custom classification head untuk "
            "mengklasifikasikan 10 kelas citra RGB berukuran 32×32 piksel pada dataset CIFAR-10."
        ),
        pills=["VGG19 (ImageNet)", "CIFAR-10 (32×32 RGB)", "21.24M Parameters", "SGD (mom=0.9)", "Test Acc 83.40%"],
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Split Dataset", "35k / 15k / 10k", "Train / Validation / Test")
    with k2:
        render_kpi_card("Total Parameter", "21.24M", "20.02M VGG19 + 1.22M Dense Head")
    with k3:
        render_kpi_card("Test Accuracy", "83.40%", "Evaluasi setelah 30 Epoch lanjutan")
    with k4:
        render_kpi_card("Test Loss", "0.9412", "Categorical Crossentropy")

    st.markdown(
        """
        <div class="ed-card">
            <div class="ed-kpi-label">Arsitektur & Pipeline Pelatihan</div>
            <p style="margin:0.35rem 0; color:#27272A; line-height:1.6;">
                <strong>Base Model:</strong> <code>VGG19(include_top=False, weights='imagenet', input_shape=(32,32,3))</code><br>
                <strong>Custom Head:</strong> <code>Flatten()</code> → <code>Dense(1024, relu)</code> → <code>Dense(512, relu)</code> →
                <code>Dense(256, relu)</code> → <code>Dropout(0.3)</code> → <code>Dense(128, relu)</code> → <code>Dense(10, softmax)</code><br>
                <strong>Optimizer & Prep:</strong> Normalisasi piksel <code>/255.0</code>, One-Hot Encoding 10 kelas,
                <code>SGD(learning_rate=0.001, momentum=0.9)</code>, <code>batch_size=100</code>.
                Notebook juga mendefinisikan <code>ReduceLROnPlateau(monitor='val_accuracy', factor=0.01, patience=3, min_lr=1e-5)</code>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<h2 class="section-heading">Grafik Pelatihan Interaktif (Dari Output Notebook)</h2>', unsafe_allow_html=True)
    run_choice = st.radio(
        "Pilih sesi pelatihan yang terekam di notebook:",
        ["Sesi Lanjutan (30 Epochs · Final)", "Sesi Uji Awal (3 Epochs)"],
        horizontal=True,
    )

    if "30 Epochs" in run_choice:
        hist = data["histories"]["nb02_vgg19_30ep"]
        plot_history_charts(hist, "VGG19 CIFAR-10 (30 Epochs)")
        st.caption(
            "Catatan: Pada akhir Epoch 30, train accuracy mencapai 99.63% (loss 0.0110) dan val_accuracy 84.12% "
            "(val_loss 0.9018), yang menunjukkan gejala overfitting ringan namun tetap menghasilkan test accuracy 83.40%."
        )
    else:
        hist = data["histories"]["nb02_vgg19_3ep"]
        plot_history_charts(hist, "VGG19 CIFAR-10 (3 Epochs)")

    st.markdown('<h2 class="section-heading">Output Visualisasi Asli dari Notebook</h2>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        show_saved_image("assets/images/nb02_tl_cell30_0.png", "Output Cell 30: Model Accuracy (3 Epochs)")
    with c2:
        show_saved_image("assets/images/nb02_tl_cell30_1.png", "Output Cell 30: Model Loss (3 Epochs)")

    c3, c4 = st.columns([1, 1.4])
    with c3:
        show_saved_image(
            "assets/images/nb02_tl_cell35_2.png",
            "Output Cell 35: Contoh Prediksi Test Image #0 — Cat (84% confidence)",
        )
    with c4:
        show_saved_image(
            "assets/images/nb02_tl_cell36_3.png",
            "Output Cell 36: Grid Prediksi 45 Gambar Uji CIFAR-10 (Biru = Benar, Merah = Salah)",
        )


def page_nb03_simple_cnn(data: dict):
    render_hero(
        kicker="NOTEBOOK 03 · 03_Simple_CNN_Model_Cifar10.ipynb",
        title_html="<em>Simple CNN</em> CIFAR-10 &amp; 3 Modul Fashion-MNIST",
        subtitle=(
            "Eksperimen klasifikasi citra RGB CIFAR-10 menggunakan arsitektur Simple CNN 1-blok konvolusi (82.826 parameter) "
            "serta integrasi 3 modul Fashion-MNIST (Simple Dense, TargetAccuracyCallback >85%, dan CNN + Feature Maps)."
        ),
        pills=[
            "CIFAR-10 Simple CNN (48.50%)",
            "RMSprop (lr=1e-4)",
            "82.826 Params",
            "Fashion CNN (90.47%)",
            "Fashion MLP (86.00%)",
        ],
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("CIFAR-10 (Step 05)", "48.50%", "Loss 1.5147 · 5 Epochs · 19s")
    with k2:
        render_kpi_card("CIFAR-10 (Bagian 1)", "47.27%", "Loss 1.5270 · 5 Epochs · 82.8K params")
    with k3:
        render_kpi_card("Fashion MLP (2.1)", "86.00%", "Dense(128) · 5 Epochs · Adam")
    with k4:
        render_kpi_card("Fashion CNN (2.3)", "90.47%", "2× Conv2D(64) · 5 Epochs · Adam")

    st.markdown(
        """
        <div class="ed-card">
            <div class="ed-kpi-label">Highlight Modul 2.2 · Custom Callback (Target &gt; 85%)</div>
            <p style="margin:0.35rem 0; color:#27272A; line-height:1.6;">
                <code>TargetAccuracyCallback</code> pada arsitektur <code>Dense(512, relu)</code> otomatis menghentikan
                pelatihan pada <strong>Epoch 2/10</strong> setelah akurasi pelatihan mencapai <strong>86.99%</strong>
                (<code>loss: 0.3561</code>, melewati ambang batas target <code>&gt; 85%</code>).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<h2 class="section-heading">Kurva Pelatihan Interaktif (Hasil Eksekusi Colab)</h2>', unsafe_allow_html=True)
    t1, t2, t3, t4 = st.tabs([
        "CIFAR-10 Step 05 (48.50%)",
        "CIFAR-10 Bagian 1 (47.27%)",
        "Fashion MLP 2.1 (86.00%)",
        "Fashion CNN 2.3 (90.47%)",
    ])
    with t1:
        plot_history_charts(data["histories"]["nb03_cifar_step05"], "Simple CNN CIFAR-10 (Step 05)")
    with t2:
        plot_history_charts(data["histories"]["nb03_cifar_bagian1"], "Simple CNN CIFAR-10 (Bagian 1)")
    with t3:
        plot_history_charts(data["histories"]["nb03_fashion_m21"], "Fashion-MNIST MLP (Modul 2.1)")
    with t4:
        plot_history_charts(data["histories"]["nb03_fashion_m23"], "Fashion-MNIST CNN (Modul 2.3)")

    st.markdown('<h2 class="section-heading">Visualisasi Hasil Prediksi &amp; Feature Maps</h2>', unsafe_allow_html=True)
    col_pred, col_fm = st.columns([1, 1.15])
    with col_pred:
        show_saved_image(
            "assets/images/nb03_scnn_predictions_grid.jpg",
            "Grid Prediksi 45 Gambar Uji CIFAR-10 — Simple CNN (Biru = Benar, Merah = Salah)",
        )
    with col_fm:
        show_saved_image(
            "assets/images/nb03_scnn_feature_maps.png",
            "Modul 2.3: Visualisasi Aktivasi Filter Konvolusi (Fashion-MNIST, Layer 1–4)",
        )
        st.markdown(
            """
            <div class="ed-card" style="margin-top:0.8rem;">
                <div class="ed-kpi-label">Analisis Perbandingan</div>
                <p style="margin:0.35rem 0; color:#27272A; line-height:1.6; font-size:0.92rem;">
                    <strong>1. Keterbatasan Simple CNN pada CIFAR-10:</strong> Dengan hanya 1 blok <code>Conv2D(32)</code>,
                    akurasi uji berada di <strong>47.27% – 48.50%</strong> dalam 5 epoch karena citra RGB 3-channel lebih kompleks.
                    Bandingkan dengan <strong>Transfer Learning VGG19 (83.40%)</strong> pada Notebook 02.<br><br>
                    <strong>2. Keunggulan CNN pada Fashion-MNIST:</strong> CNN (<strong>90.47%</strong>) tetap unggul
                    dibandingkan MLP (<strong>86.00%</strong>) berkat ekstraksi fitur spasial lokal.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_nb04_mnist_fashion(data: dict):
    render_hero(
        kicker="NOTEBOOK 04 · 3123600058_AISHA_SABINA_CNN_MNIST_Fashion.ipynb",
        title_html="Workshop Visi Komputer: <em>MNIST & Fashion-MNIST</em>",
        subtitle=(
            "Implementasi lengkap 4 eksperimen klasifikasi citra grayscale 28×28 piksel: "
            "CNN Handwritten Digits (MNIST) serta 3 modul Fashion-MNIST (MLP, Custom Callback, dan CNN + Feature Maps)."
        ),
        pills=["MNIST Digits (98.82%)", "Fashion CNN (91.24%)", "Fashion MLP (87.83%)", "Callback (83.46%)"],
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("MNIST CNN", "98.82%", "Loss 0.0368 · 5 Epochs · 121.9K params")
    with k2:
        render_kpi_card("Fashion MLP (3.1)", "87.83%", "Loss 0.3443 · 5 Epochs · Dense(128)")
    with k3:
        render_kpi_card("Callback (3.2)", "83.46%", "Stop otomatis Epoch 1 (82.97% > 60%)")
    with k4:
        render_kpi_card("Fashion CNN (3.3)", "91.24%", "Loss 0.3014 · 10 Epochs · 243.8K params")

    st.markdown('<h2 class="section-heading">Kurva Pelatihan Interaktif Per Modul</h2>', unsafe_allow_html=True)
    tab_mnist, tab_f_mlp, tab_f_cnn = st.tabs(
        ["Nomor 2 · MNIST CNN (5 Ep)", "Modul 3.1 · Fashion MLP (5 Ep)", "Modul 3.3 · Fashion CNN (10 Ep)"]
    )
    with tab_mnist:
        plot_history_charts(data["histories"]["nb04_mnist_cnn"], "MNIST Digits CNN")
    with tab_f_mlp:
        plot_history_charts(data["histories"]["nb04_fashion_mlp"], "Fashion-MNIST MLP")
    with tab_f_cnn:
        plot_history_charts(data["histories"]["nb04_fashion_cnn"], "Fashion-MNIST CNN")

    st.markdown('<h2 class="section-heading">Visualisasi Output dari Notebook</h2>', unsafe_allow_html=True)
    c1, c2 = st.columns([1.4, 1])
    with c1:
        show_saved_image(
            "assets/images/nb04_mf_cell4_0.png",
            "Nomor 2: Contoh Prediksi 5 Citra Uji MNIST Digits (7, 2, 1, 0, 4)",
        )
    with c2:
        show_saved_image(
            "assets/images/nb04_mf_cell7_1.png",
            "Modul 3.1: Sampel Citra Fashion-MNIST Index 0 (Label 9 · Ankle Boot)",
        )

    st.markdown('<h2 class="section-heading">Visualisasi Feature Maps (Conv2D & MaxPooling2D)</h2>', unsafe_allow_html=True)
    col_fm, col_fm_desc = st.columns([1.45, 1])
    with col_fm:
        show_saved_image(
            "assets/images/nb04_mf_cell11_2.png",
            "Modul 3.3: Aktivasi Filter Konvolusi & Pooling pada 3 Citra Uji (Index 0, 7, 26)",
        )
    with col_fm_desc:
        st.markdown(
            """
            <div class="ed-card">
                <div class="ed-kpi-label">Interpretasi Feature Maps</div>
                <p style="margin:0.4rem 0; color:#27272A; line-height:1.6;">
                    Visualisasi di samping memperlihatkan bagaimana 4 layer awal CNN (<code>conv2d</code>,
                    <code>max_pooling2d</code>, <code>conv2d_1</code>, <code>max_pooling2d_1</code>) mengekstrak
                    pola visual dari 3 citra Fashion-MNIST (index 0, 7, dan 26) menggunakan filter #1.
                </p>
                <p style="margin:0.6rem 0 0 0; color:#27272A; line-height:1.6;">
                    Terlihat bahwa lapisan awal menangkap tepi dan kontur utama objek pakaian, lalu lapisan pooling
                    mereduksi dimensi spasial sambil mempertahankan fitur paling dominan untuk klasifikasi akhir.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def main():
    inject_editorial_theme()
    data = load_experiment_data()

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.4rem 0 1rem 0;">
                <div class="editorial-kicker" style="margin-bottom:0.2rem;">AISHA SABINA · 3123600058</div>
                <div style="font-family:'Instrument Serif', serif; font-size:1.55rem; line-height:1.15; color:#18181B;">
                    <em>Image Classification</em>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        menu = st.radio(
            "Navigasi Notebook",
            [
                "Overview & Perbandingan",
                "01 · Uji Coba Learning Rate",
                "02 · Transfer Learning CIFAR-10",
                "03 · Simple CNN CIFAR-10",
                "04 · CNN MNIST & Fashion",
            ],
        )

        st.markdown('<div class="hairline"></div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div style="font-size:0.8rem; color:#52525B; line-height:1.55;">
                <strong>Mode Static Showcase</strong><br>
                Seluruh grafik, metrik, dan gambar diekstrak langsung dari output notebook tanpa menjalankan ulang
                <code>model.fit()</code>.
            </div>
            """,
            unsafe_allow_html=True,
        )

    if menu == "Overview & Perbandingan":
        page_overview(data)
    elif menu == "01 · Uji Coba Learning Rate":
        page_nb01_learning_rate(data)
    elif menu == "02 · Transfer Learning CIFAR-10":
        page_nb02_transfer_learning(data)
    elif menu == "03 · Simple CNN CIFAR-10":
        page_nb03_simple_cnn(data)
    elif menu == "04 · CNN MNIST & Fashion":
        page_nb04_mnist_fashion(data)


if __name__ == "__main__":
    main()
