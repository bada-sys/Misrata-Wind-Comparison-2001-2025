from pathlib import Path
import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------
# Misrata Wind Comparison (2001-2025)
# Reads the repository's published tables, figures, wind roses and reports.
# It does not modify source data or recalculate scientific results.
# ---------------------------------------------------------------------

APP_DIR = Path(__file__).resolve().parent
TABLES_DIR = APP_DIR / "Tables"
FIGURES_DIR = APP_DIR / "Figures"
ROSES_DIR = APP_DIR / "Wind_Roses"
REPORT_DIR = APP_DIR / "Report"
ASSETS_DIR = APP_DIR / "assets"
LOGO_PATH = ASSETS_DIR / "Geo_Badr_G_Logo.png"

REPO_URL = "https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025"

st.set_page_config(
    page_title="Misrata Wind Comparison | 2001–2025",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    html, body, [class*="css"] { font-family: Arial, sans-serif; }
    .block-container { padding-top: 1.4rem; padding-bottom: 2rem; }
    [data-testid="stSidebar"] { direction: rtl; text-align: right; }
    [data-testid="stMarkdownContainer"] { direction: rtl; text-align: right; }
    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.07);
        border: 1px solid rgba(128,128,128,0.18);
        padding: 12px 14px;
        border-radius: 10px;
    }
    .app-subtitle { color: #64748b; font-size: 0.96rem; }
    .small-note { color: #64748b; font-size: 0.88rem; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def load_csv(filename: str) -> pd.DataFrame:
    path = TABLES_DIR / filename
    if not path.is_file():
        return pd.DataFrame()
    for encoding in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            return pd.read_csv(path, encoding=encoding)
        except UnicodeDecodeError:
            continue
    return pd.read_csv(path)


def require_columns(frame: pd.DataFrame, columns: list[str], filename: str) -> bool:
    missing = [column for column in columns if column not in frame.columns]
    if missing:
        st.error(
            f"تعذر عرض جزء من البيانات لأن الملف **{filename}** يفتقد الأعمدة: "
            + ", ".join(missing)
        )
        return False
    return True


def download_file(path: Path, label: str, mime: str | None = None):
    if path.is_file():
        file_mime = mime or "application/octet-stream"
        st.download_button(
            label=label,
            data=path.read_bytes(),
            file_name=path.name,
            mime=file_mime,
            key=f"download_{path.name}",
            use_container_width=True,
        )
    else:
        st.caption(f"الملف غير متوفر في نسخة المستودع: {path.name}")


def circular_bias_display(value):
    """Wrap circular bias to [-180, 180); raw CSV remains unchanged."""
    if pd.isna(value):
        return value
    return (float(value) + 180.0) % 360.0 - 180.0


def display_table(frame: pd.DataFrame, digits: int = 3):
    if frame.empty:
        st.info("لا توجد بيانات متاحة لهذا الجدول.")
        return
    formatted = frame.copy()
    numeric = formatted.select_dtypes(include="number").columns
    formatted[numeric] = formatted[numeric].round(digits)
    st.dataframe(formatted, use_container_width=True, hide_index=True)


# Load published summary tables.
annual = load_csv("Annual_Wind_Summary.csv")
monthly = load_csv("Monthly_Wind_Climatology.csv")
seasonal = load_csv("Seasonal_Wind_Climatology.csv")
speed_metrics = load_csv("Pairwise_Wind_Speed_Metrics.csv")
direction_metrics = load_csv("Pairwise_Wind_Direction_Metrics.csv")
descriptive = load_csv("Wind_Descriptive_Statistics.csv")
direction_stats = load_csv("Wind_Direction_Circular_Statistics.csv")

# Header / project identity.
header_left, header_right = st.columns([1, 5])
with header_left:
    if LOGO_PATH.is_file():
        st.image(str(LOGO_PATH), use_container_width=True)
with header_right:
    st.title("مقارنة بيانات الرياح في مطار مصراتة")
    st.markdown(
        '<div class="app-subtitle">Misrata Airport Wind Data Comparison | 2001–2025</div>',
        unsafe_allow_html=True,
    )
    st.write(
        "مقارنة إحصائية ومناخية لبيانات سرعة الرياح واتجاهها وهبّاتها "
        "من أربعة مصادر بيانات."
    )

st.divider()

# Derive headline descriptors from the published annual table.
year_min = year_max = None
if not annual.empty and "Year" in annual.columns:
    years = pd.to_numeric(annual["Year"], errors="coerce").dropna()
    if not years.empty:
        year_min, year_max = int(years.min()), int(years.max())

n_platforms = 4
n_aligned = None
if not speed_metrics.empty and "N" in speed_metrics.columns:
    n_values = pd.to_numeric(speed_metrics["N"], errors="coerce").dropna()
    if not n_values.empty:
        n_aligned = int(n_values.min())

m1, m2, m3, m4 = st.columns(4)
m1.metric("الفترة الزمنية", f"{year_min}–{year_max}" if year_min else "2001–2025")
m2.metric("مصادر البيانات", str(n_platforms))
m3.metric("المشاهدات الساعية المتقابلة", f"{n_aligned:,}" if n_aligned else "—")
m4.metric("المتغيرات الرئيسة", "السرعة والاتجاه والهبات")

with st.sidebar:
    st.header("التنقل | Navigation")
    st.markdown(
        """
        - نظرة عامة
        - مقارنة سرعة الرياح
        - مقارنة اتجاه الرياح
        - التغيرات المناخية
        - وردات الرياح
        - جودة البيانات والتحميل
        """
    )
    st.divider()
    st.markdown("**نطاق الدراسة**")
    st.write("مطار مصراتة الدولي – ليبيا")
    st.write("2001–2025")
    st.write("أربع منصات بيانات")
    st.divider()
    st.caption("تعرض الواجهة الجداول والرسوم المنشورة في المستودع دون تعديلها.")

tab_overview, tab_speed, tab_direction, tab_climate, tab_roses, tab_downloads = st.tabs(
    [
        "نظرة عامة",
        "سرعة الرياح",
        "اتجاه الرياح",
        "التغيرات المناخية",
        "وردات الرياح",
        "جودة البيانات والتحميل",
    ]
)

with tab_overview:
    st.subheader("نظرة عامة على الدراسة")
    st.write(
        "تهدف الدراسة إلى مقارنة خصائص الرياح الساعية والمناخية في مطار مصراتة "
        "باستخدام أربع منصات بيانات. وتُعرض المؤشرات بوصفها مقارنة بين مصادر "
        "بيانات، وليست تحققًا من الدقة المطلقة في غياب مرجع رصد أرضي مستقل."
    )

    st.markdown("**مصادر البيانات | Data platforms**")
    st.write("ERA5-Land · NASA POWER · Open-Meteo · Visual Crossing")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**مؤشرات سرعة الرياح**")
        if not speed_metrics.empty:
            display_table(speed_metrics)
        else:
            st.info("جدول مقارنة السرعة غير متوفر.")
    with col_b:
        st.markdown("**مؤشرات اتجاه الرياح**")
        if not direction_metrics.empty:
            overview_dir = direction_metrics.copy()
            if "Circular_bias_A_minus_B_deg" in overview_dir.columns:
                overview_dir["Circular_bias_wrapped_deg"] = overview_dir[
                    "Circular_bias_A_minus_B_deg"
                ].apply(circular_bias_display)
            display_table(overview_dir)
        else:
            st.info("جدول مقارنة الاتجاه غير متوفر.")

    st.info(
        "ملاحظة منهجية: الارتباط المرتفع بين مصدرين لا يعني تطابق القيم أو "
        "انعدام الانحياز؛ لذلك تُعرض مؤشرات الارتباط إلى جانب MAE وRMSE والانحياز."
    )

with tab_speed:
    st.subheader("مقارنة سرعة الرياح | Wind-speed comparison")
    st.markdown(
        "الانحياز محسوب وفق تعريف الملف المنشور: **Platform A − Platform B**. "
        "القيم بوحدة متر/ثانية."
    )
    if not speed_metrics.empty:
        if require_columns(
            speed_metrics,
            ["Platform_A", "Platform_B", "N", "Bias_A_minus_B_ms", "MAE_ms", "RMSE_ms", "Pearson_r"],
            "Pairwise_Wind_Speed_Metrics.csv",
        ):
            display_table(speed_metrics)
            if {"Platform_A", "Platform_B", "MAE_ms"}.issubset(speed_metrics.columns):
                chart_data = speed_metrics.copy()
                chart_data["Comparison"] = (
                    chart_data["Platform_A"].astype(str)
                    + " – "
                    + chart_data["Platform_B"].astype(str)
                )
                chart_data = chart_data.set_index("Comparison")[["MAE_ms", "RMSE_ms"]]
                st.markdown("**أخطاء المقارنة بين أزواج المصادر (m/s)**")
                st.bar_chart(chart_data)
    else:
        st.warning("جدول مقارنة سرعة الرياح غير متوفر.")

    st.markdown("**الإحصاءات الوصفية**")
    if not descriptive.empty:
        speed_rows = descriptive[
            descriptive.get("Variable", pd.Series(dtype=str))
            .astype(str)
            .str.contains("speed", case=False, na=False)
        ]
        display_table(speed_rows if not speed_rows.empty else descriptive)
    else:
        st.info("جدول الإحصاءات الوصفية غير متوفر.")

    st.caption(
        "بيانات الهبّات متاحة في هذا المشروع لمصدري Open-Meteo وVisual Crossing "
        "فقط؛ ولا ينبغي تفسيرها على أنها متغير متاح للمصادر الأربعة."
    )

with tab_direction:
    st.subheader("مقارنة اتجاه الرياح | Wind-direction comparison")
    st.write(
        "اتجاه الرياح متغير دائري؛ لذلك يجب تفسير الفروق عبر أقصر مسافة زاوية. "
        "تُحوّل قيمة الانحياز للعرض إلى المجال من ‎−180° إلى أقل من ‎+180°، "
        "بينما تبقى القيم الأصلية في ملفات CSV دون تغيير."
    )
    if not direction_metrics.empty:
        direction_display = direction_metrics.copy()
        if "Circular_bias_A_minus_B_deg" in direction_display.columns:
            direction_display["Circular_bias_wrapped_deg"] = direction_display[
                "Circular_bias_A_minus_B_deg"
            ].apply(circular_bias_display)
        display_table(direction_display)
    else:
        st.warning("جدول مقارنة اتجاه الرياح غير متوفر.")

    st.markdown("**الإحصاءات الدائرية لكل مصدر**")
    if not direction_stats.empty:
        display_table(direction_stats)
    else:
        st.info("جدول الإحصاءات الدائرية غير متوفر.")

    st.caption("الزاويتان 0° و360° تمثلان الاتجاه نفسه.")

with tab_climate:
    st.subheader("التغيرات الزمنية والمناخية | Temporal climatology")
    if not annual.empty and "Year" in annual.columns:
        st.markdown("**المتوسط السنوي لسرعة الرياح**")
        annual_plot = annual.copy()
        annual_plot["Year"] = pd.to_numeric(annual_plot["Year"], errors="coerce")
        annual_plot = annual_plot.dropna(subset=["Year"]).set_index("Year")
        annual_speed_cols = [
            c for c in annual_plot.columns
            if c.endswith("_mean_ms") and "gust" not in c.lower()
        ]
        if annual_speed_cols:
            st.line_chart(annual_plot[annual_speed_cols], use_container_width=True)
        else:
            st.info("لم يتم العثور على أعمدة المتوسط السنوي في الجدول.")
    else:
        st.info("الجدول السنوي غير متوفر.")

    left, right = st.columns(2)
    with left:
        st.markdown("**المناخ الشهري**")
        if not monthly.empty and {"Month", "Platform", "Mean_speed_ms"}.issubset(monthly.columns):
            monthly_pivot = monthly.pivot_table(
                index="Month", columns="Platform", values="Mean_speed_ms", aggfunc="first"
            )
            st.line_chart(monthly_pivot, use_container_width=True)
        else:
            st.info("جدول المناخ الشهري غير متوفر أو تنقصه أعمدة لازمة.")
    with right:
        st.markdown("**المناخ الفصلي**")
        if not seasonal.empty and {"Season", "Platform", "Mean_speed_ms"}.issubset(seasonal.columns):
            season_order = ["Winter", "Spring", "Summer", "Autumn"]
            seasonal_plot = seasonal.copy()
            seasonal_plot["Season"] = pd.Categorical(
                seasonal_plot["Season"], categories=season_order, ordered=True
            )
            seasonal_pivot = seasonal_plot.pivot_table(
                index="Season", columns="Platform", values="Mean_speed_ms",
                aggfunc="first", observed=False
            )
            st.bar_chart(seasonal_pivot, use_container_width=True)
        else:
            st.info("جدول المناخ الفصلي غير متوفر أو تنقصه أعمدة لازمة.")

    with st.expander("عرض الجداول المناخية كاملة"):
        st.markdown("**الجدول الشهري**")
        display_table(monthly)
        st.markdown("**الجدول الفصلي**")
        display_table(seasonal)
        st.markdown("**الملخص السنوي**")
        display_table(annual)

with tab_roses:
    st.subheader("وردات الرياح | Wind roses")
    st.write(
        "تتضمن مخرجات المشروع وردات سنوية للفترة الكاملة ووردات فصلية "
        "لكل منصة من منصات البيانات الأربع."
    )
    rose_files = sorted(ROSES_DIR.glob("*.png")) if ROSES_DIR.is_dir() else []
    if not rose_files:
        st.warning("لم يتم العثور على صور وردات الرياح داخل مجلد Wind_Roses.")
    else:
        platform_filter = st.selectbox(
            "اختر مصدر البيانات",
            ["جميع المصادر", "ERA5Land", "NASAPOWER", "OpenMeteo", "VisualCrossing"],
        )
        season_filter = st.selectbox(
            "اختر نوع الوردة",
            ["جميع الفترات", "Annual_Full_Period", "Winter", "Spring", "Summer", "Autumn"],
        )
        selected = []
        for path in rose_files:
            if platform_filter != "جميع المصادر" and not path.name.startswith(platform_filter):
                continue
            if season_filter != "جميع الفترات" and season_filter not in path.name:
                continue
            selected.append(path)

        st.caption(f"عدد الصور المعروضة: {len(selected)} من أصل {len(rose_files)}")
        if selected:
            for start in range(0, len(selected), 2):
                cols = st.columns(2)
                for col, path in zip(cols, selected[start:start + 2]):
                    with col:
                        st.image(str(path), caption=path.stem, use_container_width=True)
        else:
            st.info("لا توجد صور تطابق خيارات التصفية.")

with tab_downloads:
    st.subheader("جودة البيانات والملفات | Data quality & downloads")
    st.markdown("**فحص التغطية والإحصاءات الوصفية**")
    if not descriptive.empty:
        display_table(descriptive)
    else:
        st.info("ملف الإحصاءات الوصفية غير متوفر.")

    st.markdown("**الجداول بصيغة CSV**")
    csv_files = sorted(TABLES_DIR.glob("*.csv")) if TABLES_DIR.is_dir() else []
    if csv_files:
        for path in csv_files:
            download_file(path, f"تنزيل {path.name}", "text/csv")
    else:
        st.warning("لم يتم العثور على ملفات CSV.")

    st.markdown("**الرسوم التحليلية**")
    figure_files = sorted(FIGURES_DIR.glob("*.png")) if FIGURES_DIR.is_dir() else []
    if figure_files:
        for path in figure_files:
            download_file(path, f"تنزيل {path.name}", "image/png")

    st.markdown("**التقارير النهائية**")
    for filename, label, mime in [
        ("Misrata_Wind_Comparison_2001_2025_COMPLETE.pdf", "تنزيل التقرير PDF", "application/pdf"),
        ("Misrata_Wind_Comparison_2001_2025_COMPLETE.docx", "تنزيل التقرير Word", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
    ]:
        download_file(REPORT_DIR / filename, label, mime)

    st.markdown("**ملاحظة حول جودة البيانات والتفسير**")
    st.write(
        "تعرض هذه الواجهة الإحصاءات المنشورة في ملفات المشروع. اكتمال السجلات "
        "المتقابلة في الجداول لا يثبت وحده دقة أي مصدر؛ كما أن اختلاف دقة "
        "المصادر ومناهجها ومخرجاتها يجب أخذه في الاعتبار عند تفسير النتائج."
    )

st.divider()
st.markdown(
    f"""
    <div style="text-align:center; direction:rtl; line-height:1.8;">
      <div><b>إعداد وتطوير Geo Badr</b></div>
      <div>The Power of Spatial Sciences | قوة العلوم المكانية</div>
      <div><a href="{REPO_URL}" target="_blank">مستودع المشروع على GitHub</a></div>
      <div class="small-note">
        هذا المستودع مخصص للبحث والتقييم العلمي وقابلية إعادة الإنتاج.
        وتظل منتجات البيانات خاضعة لشروط وأحكام الجهات الأصلية الموفرة لها.
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)
