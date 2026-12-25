"""Peta interaktif perbandingan UMK dan biaya hidup di Indonesia (Plotly)."""
from pathlib import Path
import plotly.graph_objects as go
from ratio_calc import ranking

ROOT = Path(__file__).resolve().parents[1]


def build_map(out=ROOT / "assets/umk_interaktif.html"):
    out.parent.mkdir(exist_ok=True)
    df = ranking()
    fig = go.Figure()
    fig.add_trace(go.Scattergeo(
        lon=df["lon"], lat=df["lat"], text=df["province"],
        mode="markers+text", textposition="top center", textfont=dict(size=9),
        marker=dict(size=df["rasio"] * 26, color=df["rasio"], colorscale="RdYlGn", cmin=0.7, cmax=1.6,
                    colorbar=dict(title="UMK / biaya hidup"), line=dict(width=1, color="black"), opacity=0.85),
        customdata=df[["umk_rp", "biaya_hidup_rp", "surplus_rp", "status"]].to_numpy(),
        hovertemplate="<b>%{text}</b><br>UMK: Rp %{customdata[0]:,.0f}<br>Biaya hidup: Rp %{customdata[1]:,.0f}<br>Surplus: Rp %{customdata[2]:,.0f}<br>Status: %{customdata[3]}<extra></extra>"))
    fig.update_geos(scope="asia", center=dict(lat=-2, lon=118), projection_scale=5.5, visible=False, showcountries=True)
    fig.update_layout(title="UMK vs Biaya Hidup Bulanan per Provinsi (ukuran & warna = rasio kecukupan)", height=650, margin=dict(r=0, t=50, l=0, b=0))
    fig.write_html(out, include_plotlyjs="cdn")
    return out, df


if __name__ == "__main__":
    out, df = build_map()
    print("provinsi tidak layak:", df[df["status"] == "Tidak Cukup"]["province"].tolist())
    print("peta interaktif:", out)
