"""
app.py
======
Antarmuka utama Streamlit untuk Sistem Pakar Gastro-Usus.
"""

import streamlit as st
from engines.knowledge_base import SYMPTOMS, DISEASE_RULES, INTERMEDIATE_RULES
from engines.inference_engine import (
    calculate_scores,
    get_diagnosis,
    get_active_intermediate_summary,
)

# ── KONFIGURASI HALAMAN ──
st.set_page_config(
    page_title="GastroCare AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── IDENTITAS DEVELOPER (MAHASISWA) ──
st.markdown("""
<div style="display: flex; justify-content: space-between; align-items: center; background-color: #f0fdfa; padding: 1.2rem 2rem; border-radius: 12px; border: 1px solid #ccfbf1; margin-bottom: 2rem; box-shadow: 0 2px 4px rgba(13, 148, 136, 0.05);">
    <div style="display: flex; align-items: center; gap: 1rem;">
        <div style="background: linear-gradient(135deg, #0d9488, #0f766e); color: white; width: 45px; height: 45px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 1.2rem; box-shadow: 0 4px 10px rgba(13,148,136,0.3);">
            🎓
        </div>
        <div>
            <p style="margin: 0; font-size: 0.75rem; color: #0d9488; font-weight: 700; letter-spacing: 1px; text-transform: uppercase;">NAMA</p>
            <p style="margin: 0; font-size: 1.15rem; color: #134e4a; font-weight: 800;">Muhammad Ihsan Nadhif</p>
        </div>
    </div>
    <div style="text-align: right;">
        <p style="margin: 0; font-size: 0.75rem; color: #0d9488; font-weight: 700; letter-spacing: 1px; text-transform: uppercase;">Profil Akademik</p>
        <p style="margin: 0; font-size: 1.15rem; color: #134e4a; font-weight: 800;">NRP : 3325600019 <span style="color:#5eead4; margin: 0 0.4rem;">•</span> Kelas 1 SDT A</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ── CUSTOM SCRIPT ──
# Menghapus paksaan background-color agar Streamlit beradaptasi sempurna dengan Dark/Light Mode.
st.markdown("""
<style>
    /* Menggunakan font elegan modern 'Plus Jakarta Sans' */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    
    /* UI Pills adjustment */
    [data-testid="stPills"] [data-testid="stPill"] {
        border-radius: 8px !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        font-weight: 600;
        transition: all 0.2s ease;
    }
</style>
""", unsafe_allow_html=True)

# ── HERO BANNER ──
st.markdown("""
<div style="background: linear-gradient(135deg, #0891b2 0%, #059669 100%); 
            padding: 3rem 2rem; 
            border-radius: 1rem; 
            color: #ffffff; 
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 10px 25px -5px rgba(8, 145, 178, 0.3);">
    <h1 style="color: #ffffff; margin-bottom: 0.5rem; font-size: 3rem; font-weight: 700; padding: 0;">🌿 GastroCare AI</h1>
    <p style="font-size: 1.2rem; opacity: 0.95; margin: 0; font-weight: 400;">
        Intelligent Clinical Diagnostics System for Gastro-Intestinal Health
    </p>
</div>
""", unsafe_allow_html=True)

# ── SIDEBAR PENGATURAN ──
with st.sidebar:
    st.markdown("### ⚙️ Engine Settings")
    st.caption("Konfigurasi parameter sistem pakar")
    threshold = st.slider(
        label="Confidence Threshold (%)",
        min_value=10,
        max_value=100,
        value=80,
        step=5,
    )
    st.info(f"Penyakit dengan kepastian di bawah **{threshold}%** tidak akan dianggap positif.", icon="ℹ️")
    
    st.divider()
    
    # Tombol Reset
    if st.button("🧹 Reset Semua Gejala", use_container_width=True, type="primary"):
        for key in list(st.session_state.keys()):
            if key.startswith("pill_") or key.startswith("sym_"):
                del st.session_state[key]
        st.rerun()

    st.divider()
    with st.expander("🛡️ Penyakit dalam Database", expanded=False):
        for disease_id, rule in DISEASE_RULES.items():
            st.markdown(f"- {rule['name']}")

# ── MAIN LAYOUT ──
col_symptoms, col_space, col_result = st.columns([1.1, 0.05, 1.2])

# ── KOLOM KIRI: FORM GEJALA ──
with col_symptoms:
    st.subheader("📋 Indikasi Klinis")
    st.caption("Pilih semua gejala atau kondisi yang sedang Anda alami untuk diagnosis otomatis.")

    active_symptoms = set()

    SYMPTOM_GROUPS = {
        "Sistem Pencernaan Sentral": [1, 2, 3, 6, 7],
        "Kondisi Fisik Umum": [4, 5, 8, 9, 10, 11, 12, 13],
        "Riwayat Konsumsi Makanan": [14, 15, 16, 17, 18, 19],
    }

    for group_label, sym_ids in SYMPTOM_GROUPS.items():
        with st.container(border=True):
            options_dict = {SYMPTOMS[sid]: sid for sid in sym_ids}
            options_list = list(options_dict.keys())
            
            selected_pills = st.pills(
                label=f"*{group_label}*",
                options=options_list,
                selection_mode="multi",
                key=f"pill_{group_label}"
            )
            
            if selected_pills:
                for pill_name in selected_pills:
                    active_symptoms.add(options_dict[pill_name])

# ── KOLOM KANAN: HASIL DIAGNOSIS ──
with col_result:
    st.subheader("📊 Hasil Analisis Pakar")
    
    if len(active_symptoms) == 0:
        with st.container(border=True):
            st.markdown(
                """<div style='text-align: center; color: gray; padding: 3rem;'>
                <h1 style='font-size: 4rem; margin-bottom: 1rem;'>🩺</h1>
                <h4>Menunggu Data...</h4>
                <p>Pilih minimal satu kriteria klinis di sebelah kiri agar Engine Sistem Pakar bisa mulai menghitung hipotesis.</p>
                </div>""", unsafe_allow_html=True
            )
    else:
        # Perhitungan Real-Time Otomatis (Tanpa Perlu Tombol!)
        scores = calculate_scores(active_symptoms)
        diagnoses = get_diagnosis(scores, threshold)
        
        # Membuang skor yang murni 0 agar tidak memenuhi UI
        active_scores = {k: v for k, v in scores.items() if v["score"] > 0}
        
        if len(active_scores) == 0:
            st.info("Berdasarkan gelaja yang dipilih, belum ada korelasi yang menyentuh rule/database kami.")
        else:
            for disease_id, data in sorted(
                active_scores.items(), key=lambda x: x[1]["score"], reverse=True
            ):
                score = data["score"]
                is_diagnosed = score >= threshold
                
                with st.container(border=True):
                    c1, c2 = st.columns([3, 1])
                    with c1:
                        status_icon = "🟢" if is_diagnosed else ("🟡" if score >= 50 else "⚪")
                        st.markdown(f"#### {status_icon} {data['name']}")
                        st.caption(f"Faktor Pemicu Teridentifikasi: **{data['matched']} dari {data['total']} kriteria**")
                    with c2:
                        st.metric(label="Kepastian", value=f"{round(score, 1)}%")
                    
                    st.progress(value=score / 100)

            st.divider()

            st.subheader("🚩 Kesimpulan Tindakan")
            if diagnoses:
                for d in diagnoses:
                    st.success(f"**Indikasi Positif:** {d['name']} (Probabilitas: {d['score']}%)", icon="✅")
                    with st.expander("📖 Panduan Detil & Saran Penanganan Medis", expanded=True):
                        st.markdown(f"**Profil Penyakit:**\n{d['description']}")
                        st.markdown(f"**Rekomendasi Awal:**\n{d['saran']}")
            else:
                best_score = max(scores.values(), key=lambda x: x["score"])
                st.warning("Tidak ditemukan penyakit yang meyakinkan untuk mematahkan batas Threshold.", icon="⚠️")
                st.info(f"Gejala Anda sejauh ini memiliki bobot pola kemiripan paling tinggi terhadap penyakit **{best_score['name']}** ({best_score['score']}%), namun belum cukup absolut.")


# ── LOG INFERENSI (DECISION GRAPH TRACER) ──
st.divider()
st.subheader("🧬 Log Akar Proses Inferensi (Forward Chaining Tracer)")
with st.expander("Klik untuk melihat detail pergerakan Node (Root & Intermediate) Sistem Pakar"):
    if len(active_symptoms) > 0:
        summary = get_active_intermediate_summary(active_symptoms)
        
        col_a, col_b = st.columns(2)
        active_nodes = [s for s in summary if s["active"]]
        inactive_nodes = [s for s in summary if not s["active"]]

        with col_a:
            with st.container(border=True):
                st.markdown("🎯 **Kondisi Premis Terpenuhi**")
                if active_nodes:
                    for node in active_nodes:
                        st.markdown(f"- ✅ `{node['name']}`")
                else:
                    st.markdown("_Belum ada kondisi intermediate sistem yang valid._")

        with col_b:
            with st.container(border=True):
                st.markdown("⏳ **Kondisi Belum Memadai**")
                for node in inactive_nodes:
                    st.markdown(f"- ❌ `{node['name']}`")
    else:
        st.caption("Pilih sekurang-kurangnya 1 gejala untuk mulai memantau pergerakan cabang/rantai inferensi.")