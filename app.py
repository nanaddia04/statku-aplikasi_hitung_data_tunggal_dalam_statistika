st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffd6e7 0%, #ffffff 52%, #a6daff 100%);
    }
    /* Kotak halaman start diubah menjadi warna putih */
    .hero-box {
        background-color: #ffffff;
        padding: 2.2rem;
        border-radius: 16px;
        text-align: center;
        border: 2px solid #93c5fd;
        margin-bottom: 1.5rem;
    }
    .banner-header {
        background-color: #a6daff;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        border-left: 6px solid #2563eb;
        margin-bottom: 1rem;
    }
    /* Keempat kotak panel 1, 2, 3, 4 berwarna pink */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffd6e7 !important;
        border: 1.5px solid #f472b6 !important;
        border-radius: 12px;
        padding: 0.6rem 0.9rem;
    }
    .stTextArea textarea {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1px solid #3b82f6 !important;
    }
    div[data-testid="stFileUploader"] section {
        background-color: #ffffff !important;
        border: 1px dashed #3b82f6 !important;
    }
    /* Kotak hasil perhitungan di bagian 2 berwarna putih */
    .kotak-hasil-putih {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1px solid #f472b6 !important;
        border-radius: 8px !important;
        padding: 1rem 1.1rem !important;
        font-family: "Source Code Pro", monospace !important;
        font-size: 13.5px !important;
        line-height: 1.55 !important;
        white-space: pre !important;
        overflow-x: auto !important;
    }
    div[data-testid="stDataFrame"] {
        background-color: #ffffff !important;
        border: 1px solid #93c5fd !important;
        border-radius: 8px;
    }
    .btn-hijau button {
        background-color: #16a34a !important;
        color: #ffffff !important;
        border: 1px solid #15803d !important;
    }
    .btn-hijau button:hover {
        background-color: #15803d !important;
        color: #ffffff !important;
    }
    .btn-merah button {
        background-color: #dc2626 !important;
        color: #ffffff !important;
        border: 1px solid #b91c1c !important;
    }
    .btn-merah button:hover {
        background-color: #b91c1c !important;
        color: #ffffff !important;
    }
    .btn-pink button {
        background-color: #f472b6 !important;
        color: #0f172a !important;
        border: 1px solid #ec4899 !important;
    }
    .btn-pink button:hover {
        background-color: #ec4899 !important;
        color: #ffffff !important;
    }
    .btn-biru button {
        background-color: #2563eb !important;
        color: #ffffff !important;
        border: 1px solid #1d4ed8 !important;
    }
    .btn-biru button:hover {
        background-color: #1d4ed8 !important;
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)