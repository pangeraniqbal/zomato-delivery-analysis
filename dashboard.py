from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Dashboard Analisis Pengiriman Zomato",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent


@st.cache_data
def load_data() -> pd.DataFrame:
    clean_path = BASE_DIR / "data" / "zomato_cleaned.csv"
    return pd.read_csv(clean_path, parse_dates=["Order_Date"])


df_all = load_data()

# Sidebar Filter Sederhana
with st.sidebar:
    st.header("Filter Data")

    weather_opts = sorted(df_all["Weather_conditions"].unique().tolist())
    selected_weather = st.multiselect("Kondisi Cuaca", options=weather_opts, default=weather_opts)

    traffic_opts = ["Low", "Medium", "High", "Jam"]
    selected_traffic = st.multiselect("Kepadatan Lalu Lintas", options=traffic_opts, default=traffic_opts)

    festival_choice = st.selectbox("Status Hari Festival", options=["Semua", "No", "Yes"])

mask = pd.Series(True, index=df_all.index)
if selected_weather:
    mask &= df_all["Weather_conditions"].isin(selected_weather)
if selected_traffic:
    mask &= df_all["Road_traffic_density"].isin(selected_traffic)
if festival_choice != "Semua":
    mask &= df_all["Festival"] == festival_choice

df = df_all.loc[mask].copy()

# Judul Utama
st.title("Dashboard Analisis Pengiriman Zomato")

if df.empty:
    st.write("Data tidak tersedia untuk kombinasi filter yang dipilih.")
    st.stop()

# Metrik Ringkas
total_orders = len(df)
mean_time = df["Time_taken (min)"].mean()
delay_pct = (df["Time_taken (min)"] > 30).mean() * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total Pesanan", f"{total_orders:,}")
col2.metric("Rata-rata Waktu Pengiriman", f"{mean_time:.2f} menit")
col3.metric("Persentase Terlambat (>30 menit)", f"{delay_pct:.1f}%")

st.divider()

# Bagian 1: Pertanyaan 1 (Cuaca dan Lalu Lintas)
st.subheader("1. Pengaruh Kondisi Cuaca dan Kepadatan Lalu Lintas")

c1, c2 = st.columns(2)
with c1:
    traffic_order = [t for t in ["Low", "Medium", "High", "Jam"] if t in df["Road_traffic_density"].unique()]
    traffic_avg = (
        df.groupby("Road_traffic_density")["Time_taken (min)"]
        .mean()
        .reindex(traffic_order)
        .reset_index()
    )
    fig_traffic = px.bar(
        traffic_avg,
        x="Road_traffic_density",
        y="Time_taken (min)",
        text=traffic_avg["Time_taken (min)"].map(lambda v: f"{v:.1f}"),
        title="Rata-rata Waktu Pengiriman Berdasarkan Lalu Lintas",
        labels={"Road_traffic_density": "Kepadatan Lalu Lintas", "Time_taken (min)": "Rata-rata (menit)"},
    )
    fig_traffic.update_traces(textposition="outside")
    fig_traffic.add_hline(y=30, line_dash="dash")
    fig_traffic.update_layout(yaxis=dict(range=[0, max(38, traffic_avg["Time_taken (min)"].max() + 7)]))
    st.plotly_chart(fig_traffic, width="stretch")

with c2:
    weather_order = [w for w in ["Fog", "Cloudy", "Windy", "Sandstorms", "Stormy", "Sunny"] if w in df["Weather_conditions"].unique()]
    piv = df.pivot_table(
        index="Weather_conditions",
        columns="Road_traffic_density",
        values="Time_taken (min)",
        aggfunc="mean",
    ).reindex(index=weather_order, columns=traffic_order)
    fig_heat = px.imshow(
        piv,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale="YlOrRd",
        title="Rata-rata Waktu Pengiriman: Cuaca vs Lalu Lintas (menit)",
        labels={"x": "Kepadatan Lalu Lintas", "y": "Kondisi Cuaca", "color": "Menit"},
    )
    st.plotly_chart(fig_heat, width="stretch")

st.write(
    "Rata-rata waktu pengiriman meningkat seiring naiknya kepadatan lalu lintas, dari 21,3 menit saat lalu lintas Low "
    "hingga 31,2 menit saat Jam. Dampak kemacetan paling tinggi terjadi ketika cuaca Fog atau Cloudy bertemu lalu lintas Jam "
    "(36,7 hingga 36,8 menit), sedangkan pada cuaca Sunny waktu pengiriman tetap terjaga di sekitar 23,1 menit."
)

st.divider()

# Bagian 2: Pertanyaan 2 (Multiple Deliveries, Festival, dan Kondisi Kendaraan)
st.subheader("2. Pengaruh Multiple Deliveries, Hari Festival, dan Kondisi Kendaraan")

b1, b2, b3 = st.columns(3)


def plot_simple_bar(col_name, order, title, xlabel):
    grp = df.groupby(col_name)["Time_taken (min)"].mean()
    grp.index = grp.index.astype(str)
    valid_order = [str(x) for x in order if str(x) in grp.index]
    grp_df = grp.reindex(valid_order).reset_index()
    fig = px.bar(
        grp_df,
        x=col_name,
        y="Time_taken (min)",
        text=grp_df["Time_taken (min)"].map(lambda v: f"{v:.1f}"),
        title=title,
        labels={col_name: xlabel, "Time_taken (min)": "Rata-rata (menit)"},
    )
    fig.update_traces(textposition="outside")
    fig.add_hline(y=30, line_dash="dash")
    fig.update_layout(yaxis=dict(range=[0, max(38, grp_df["Time_taken (min)"].max() + 8)]))
    return fig


with b1:
    st.plotly_chart(
        plot_simple_bar("multiple_deliveries", [0, 1, 2, 3], "Multiple Deliveries", "Jumlah Pengantaran"),
        width="stretch",
    )
with b2:
    st.plotly_chart(
        plot_simple_bar("Festival", ["No", "Yes"], "Hari Festival", "Status Festival"),
        width="stretch",
    )
with b3:
    st.plotly_chart(
        plot_simple_bar("Vehicle_condition", [0, 1, 2], "Kondisi Kendaraan", "Kondisi (0=Buruk, 2=Baik)"),
        width="stretch",
    )

st.write(
    "Membawa 2 hingga 3 pesanan bersamaan membuat rata-rata waktu pengiriman melonjak menjadi 40,5 dan 47,8 menit. "
    "Pada hari Festival, rata-rata waktu pengiriman mencapai 45,5 menit dibandingkan 25,9 menit di hari biasa. "
    "Selain itu, kendaraan berkondisi buruk (0) mencatat rata-rata 30,1 menit atau lebih lambat sekitar 5,7 menit "
    "dibandingkan kendaraan berkondisi 1 maupun 2."
)

st.divider()

# Bagian 3: Pengelompokan Kecepatan (Binning) dan Ringkasan Insight
st.subheader("3. Distribusi Kategori Kecepatan Pengiriman (Binning)")

bin_order = [b for b in ["Cepat (<=20 mnt)", "Normal (21-30 mnt)", "Terlambat (>30 mnt)"] if b in df["Kategori_Kecepatan"].unique()]
bin_df = df["Kategori_Kecepatan"].value_counts().reindex(bin_order).reset_index()
bin_df.columns = ["Kategori_Kecepatan", "Jumlah_Pesanan"]
bin_df["Persentase"] = bin_df["Jumlah_Pesanan"] / len(df) * 100

fig_bin = px.bar(
    bin_df,
    x="Kategori_Kecepatan",
    y="Jumlah_Pesanan",
    text=bin_df.apply(lambda r: f"{int(r['Jumlah_Pesanan']):,} ({r['Persentase']:.1f}%)", axis=1),
    title="Jumlah Pesanan Berdasarkan Kategori Kecepatan",
    labels={"Kategori_Kecepatan": "Kategori Kecepatan", "Jumlah_Pesanan": "Jumlah Pesanan"},
)
fig_bin.update_traces(textposition="outside")
fig_bin.update_layout(yaxis=dict(range=[0, bin_df["Jumlah_Pesanan"].max() * 1.18]))
st.plotly_chart(fig_bin, width="stretch")

st.subheader("Ringkasan Kesimpulan dan Rekomendasi")
st.write(
    "1. Sebanyak 70,2% pesanan tiba tepat waktu dalam 30 menit (31,0% Cepat dan 39,1% Normal), sementara 29,8% pesanan "
    "mengalami keterlambatan di atas 30 menit. Hasil model klasifikasi sederhana Decision Tree di notebook juga mencapai akurasi 87,0% "
    "dan menunjukkan bahwa rating kurir 4,45 ke bawah saat jalan tidak lengang serta jumlah multiple deliveries di atas 1 merupakan pemicu utama keterlambatan."
)
st.write(
    "2. Manajemen disarankan membatasi penggabungan pesanan maksimal 1 pengantaran saat lalu lintas macet, cuaca berkabut atau berawan, "
    "dan pada hari festival, serta melakukan perawatan rutin pada armada berkondisi buruk (Vehicle_condition = 0) guna menurunkan keterlambatan pengiriman."
)
