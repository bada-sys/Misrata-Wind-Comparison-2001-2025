# Misrata Wind Comparison (2001–2025)

**Spatiotemporal Comparison of Wind Data at Misrata International Airport, Libya (2001–2025)**

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025)

---

## English

### 1. Project Overview

This project presents a comparative spatiotemporal assessment of wind data for Misrata International Airport, Libya, covering **1 January 2001 to 31 December 2025**.

It compares wind information from four global weather data platforms:

1. ERA5-Land
2. NASA POWER
3. Open-Meteo (ERA5)
4. Visual Crossing

The study examines wind speed, wind direction, wind-gust characteristics where available, temporal variability, and statistical agreement between the data platforms.

The repository also includes an interactive Streamlit application for exploring the published analytical results.

### 2. Study Details

| Item | Description |
|---|---|
| Study location | Misrata International Airport, Libya |
| Study period | 1 January 2001 – 31 December 2025 |
| Temporal resolution | Hourly |
| Main variables | Wind speed and wind direction |
| Additional variable | Wind gusts, where available |
| Data platforms | Four |
| Comparison basis | Pairwise statistical and climatological assessment |

Differences in spatial representation, data sources, temporal processing, and provider methodologies should be considered when interpreting the results.

### 3. Interactive Application

The project includes a Streamlit application that presents the published results through an interactive interface.

**Application sections:**

- **Overview:** Study information, data platforms, and principal comparison indicators.
- **Wind Speed:** Pairwise bias, MAE, RMSE, and correlation statistics.
- **Wind Direction:** Circular comparison metrics and directional statistics.
- **Temporal Climatology:** Annual, monthly, and seasonal wind-speed patterns.
- **Wind Roses:** Annual-period and seasonal wind-rose figures for the four platforms.
- **Data Quality & Downloads:** Descriptive statistics and downloadable research outputs.

The application reads the existing project tables, figures, wind roses, and reports. It does not modify the published source files.

### 4. Statistical Interpretation

The pairwise comparison tables include:

- Bias (Platform A − Platform B)
- Mean Absolute Error (MAE)
- Root Mean Square Error (RMSE)
- Pearson correlation coefficient
- Spearman rank correlation coefficient
- Circular bias and circular error metrics for wind direction

**Important methodological considerations:**

- High correlation does not necessarily indicate close agreement between two platforms.
- Wind-direction differences must be evaluated using circular statistics rather than ordinary linear differences.
- A circular direction of 0° is equivalent to 360°.
- Wind-gust comparisons are available for Open-Meteo and Visual Crossing only.
- The comparison is an inter-platform assessment, not an absolute accuracy validation against an independent ground-observation reference.

### 5. Repository Contents

| Directory / File | Contents |
|---|---|
| `app.py` | Interactive Streamlit application |
| `requirements.txt` | Python application dependencies |
| `assets/` | Application branding and logo |
| `Report/` | Complete research report in DOCX and PDF formats |
| `Wind_Roses/` | 20 annual-period and seasonal wind-rose figures |
| `Figures/` | 7 analytical figures |
| `Tables/` | 7 principal analytical tables |
| `Documentation/` | Data sources, attribution, and project documentation |
| `Scripts/` | Reserved for reproducibility scripts in a future release |
| `README.md` | Project documentation |

### 6. Analytical Outputs

The repository includes:

- **20 wind roses:** One full-period annual wind rose and four seasonal wind roses for each platform.
- **7 analytical figures:** Including wind-speed summaries, distributions, correlations, monthly climatology, and gust comparisons.
- **7 principal tables:** Annual, monthly, seasonal, descriptive, circular-direction, and pairwise comparison statistics.
- **Complete research report:** Available in PDF and Word formats.

### 7. Data Sources and Attribution

The project uses information from:

- ERA5-Land
- NASA POWER
- Open-Meteo (ERA5)
- Visual Crossing

Users should consult the original providers' documentation and terms of use before reusing data or derived products. Appropriate source attribution must be retained.

No raw hourly source datasets or API credentials are included in this repository.

### 8. Local Installation and Execution

**Requirements:**

- Python 3.12
- Git
- Internet connection for installing dependencies

Clone the repository:

```bash
git clone https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025.git
cd Misrata-Wind-Comparison-2001-2025
```

Install dependencies:

```bash
py -3.12 -m pip install -r requirements.txt
```

Run the application:

```bash
py -3.12 -m streamlit run app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

### 9. Deployment with Streamlit Community Cloud

The application can be deployed using Streamlit Community Cloud.

1. Open [Streamlit Community Cloud](https://share.streamlit.io/).
2. Sign in using the GitHub account that has access to the repository.
3. Select **Create app**.
4. Choose the repository:

   `bada-sys/Misrata-Wind-Comparison-2001-2025`

5. Select the branch:

   `main`

6. Set the main file path to:

   `app.py`

7. Deploy the application.

The deployment URL will be added to this README after successful publication.

**Application entry point:** `app.py`
**Dependencies:** `requirements.txt`

### 10. Licensing and Usage

Public availability of this repository does not mean that third-party datasets are unrestricted for redistribution.

Third-party data and derived products remain subject to the applicable provider terms and conditions.

A project-specific license will be specified only after the relevant data-use conditions have been established.

### 11. Repository

**GitHub:**
https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025


---

## العربية

### 1. نبذة عن المشروع

يقدم هذا المشروع تقييماً مقارناً مكانياً وزمانياً لبيانات الرياح في مطار مصراتة الدولي، ليبيا، خلال الفترة من **1 يناير 2001 إلى 31 ديسمبر 2025**.

تعتمد الدراسة على مقارنة بيانات الرياح من أربع منصات عالمية:

1. ERA5-Land
2. NASA POWER
3. Open-Meteo (ERA5)
4. Visual Crossing

تركز الدراسة على سرعة الرياح واتجاهها وخصائص هبّات الرياح حيث تتوفر، إضافة إلى التغيرات الزمنية ومقاييس التوافق الإحصائي بين المنصات.

يتضمن المستودع كذلك تطبيقاً تفاعلياً باستخدام Streamlit لاستعراض النتائج التحليلية المنشورة.

### 2. تفاصيل الدراسة

| البند | التفاصيل |
|---|---|
| الموقع | مطار مصراتة الدولي، ليبيا |
| فترة الدراسة | 1 يناير 2001 – 31 ديسمبر 2025 |
| الدقة الزمنية | ساعية |
| المتغيرات الرئيسية | سرعة الرياح واتجاهها |
| متغير إضافي | هبّات الرياح حيث تتوفر |
| عدد المنصات | أربع منصات |
| أساس المقارنة | مقارنة إحصائية ومناخية ثنائية بين المصادر |

ينبغي مراعاة الاختلافات المكانية ومصادر البيانات والمعالجة الزمنية والمنهجيات الخاصة بكل مزود عند تفسير النتائج.

### 3. التطبيق التفاعلي

يتضمن المشروع تطبيقاً تفاعلياً باستخدام Streamlit، ويقدم النتائج من خلال الأقسام التالية:

- **نظرة عامة:** معلومات الدراسة ومصادر البيانات ومؤشرات المقارنة الأساسية.
- **سرعة الرياح:** الانحياز وMAE وRMSE ومعاملات الارتباط بين أزواج المصادر.
- **اتجاه الرياح:** مقاييس المقارنة الدائرية والإحصاءات الاتجاهية.
- **التغيرات المناخية:** التغيرات السنوية والشهرية والفصلية لسرعة الرياح.
- **وردات الرياح:** الصور السنوية والفصلية للمصادر الأربعة.
- **جودة البيانات والتحميل:** الإحصاءات الوصفية وإمكانية تنزيل المخرجات البحثية.

يقرأ التطبيق الجداول والرسوم ووردات الرياح والتقارير الموجودة في المستودع، ولا يجري تعديلاً على ملفات النتائج العلمية الأصلية.

### 4. التفسير الإحصائي والمنهجي

تتضمن جداول المقارنة الثنائية المؤشرات التالية:

- الانحياز (المصدر A ناقص المصدر B).
- متوسط الخطأ المطلق MAE.
- الجذر التربيعي لمتوسط مربع الخطأ RMSE.
- معامل ارتباط بيرسون.
- معامل ارتباط سبيرمان.
- الانحياز الدائري ومقاييس الخطأ الدائرية لاتجاه الرياح.

**اعتبارات منهجية مهمة:**

- ارتفاع الارتباط بين مصدرين لا يعني بالضرورة تطابق القيم أو انخفاض الأخطاء.
- يجب تقييم اختلافات اتجاه الرياح باستخدام الإحصاء الدائري، وليس الفروق الخطية الاعتيادية.
- الاتجاهان 0° و360° يمثلان الاتجاه نفسه.
- تتوفر مقارنة هبّات الرياح لمصدري Open-Meteo وVisual Crossing فقط.
- تمثل الدراسة مقارنة بين منصات البيانات، ولا تمثل تحققاً مطلقاً من الدقة مقابل مرجع مستقل من قياسات محطة أرضية.

### 5. محتويات المستودع

| المجلد أو الملف | المحتويات |
|---|---|
| `app.py` | التطبيق التفاعلي باستخدام Streamlit |
| `requirements.txt` | مكتبات ومتطلبات تشغيل التطبيق |
| `assets/` | الشعار وعناصر الهوية البصرية |
| `Report/` | التقرير البحثي الكامل بصيغتي Word وPDF |
| `Wind_Roses/` | 20 وردة رياح سنوية وفصلية |
| `Figures/` | 7 أشكال تحليلية |
| `Tables/` | 7 جداول تحليلية أساسية |
| `Documentation/` | وثائق مصادر البيانات والإسناد العلمي |
| `Scripts/` | مجلد مخصص لبرامج إعادة الإنتاج مستقبلاً |
| `README.md` | توثيق المشروع |

### 6. المخرجات التحليلية

يتضمن المستودع:

- **20 وردة رياح:** وردة للفترة الكاملة وأربع وردات فصلية لكل منصة.
- **7 أشكال تحليلية:** تشمل ملخصات سرعة الرياح وتوزيعاتها والارتباطات والمناخية الشهرية ومقارنة الهبّات.
- **7 جداول أساسية:** تشمل الإحصاءات السنوية والشهرية والفصلية والوصفية والدائرية ومقاييس المقارنة الثنائية.
- **التقرير البحثي الكامل:** متاح بصيغتي PDF وWord.

### 7. مصادر البيانات والإسناد العلمي

يستخدم المشروع بيانات من:

- ERA5-Land
- NASA POWER
- Open-Meteo (ERA5)
- Visual Crossing

ينبغي الرجوع إلى الوثائق الرسمية وشروط الاستخدام الخاصة بكل مصدر قبل إعادة استخدام البيانات أو المخرجات المشتقة منها، مع الالتزام بالإسناد العلمي المناسب.

لا يتضمن هذا المستودع ملفات البيانات الخام الساعية أو مفاتيح الوصول إلى واجهات API.

### 8. تثبيت التطبيق وتشغيله محلياً

**المتطلبات:**

- Python 3.12
- Git
- اتصال بالإنترنت لتثبيت المكتبات

استنساخ المستودع:

```bash
git clone https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025.git
cd Misrata-Wind-Comparison-2001-2025
```

تثبيت المتطلبات:

```bash
py -3.12 -m pip install -r requirements.txt
```

تشغيل التطبيق:

```bash
py -3.12 -m streamlit run app.py
```

يمكن فتح التطبيق محلياً عبر:

```text
http://localhost:8501
```

### 9. نشر التطبيق باستخدام Streamlit Community Cloud

يمكن نشر التطبيق عبر منصة Streamlit Community Cloud باتباع الخطوات التالية:

1. الدخول إلى [Streamlit Community Cloud](https://share.streamlit.io/).
2. تسجيل الدخول باستخدام حساب GitHub الذي يملك صلاحية الوصول إلى المستودع.
3. اختيار **Create app**.
4. اختيار المستودع:

   `bada-sys/Misrata-Wind-Comparison-2001-2025`

5. اختيار الفرع:

   `main`

6. تحديد ملف التشغيل الرئيسي:

   `app.py`

7. الضغط على **Deploy**.

سيُضاف رابط التطبيق المنشور إلى هذا الملف بعد إتمام عملية النشر بنجاح.

**ملف تشغيل التطبيق:** `app.py`
**ملف المتطلبات:** `requirements.txt`

### 10. الترخيص والاستخدام

إتاحة المستودع للعامة لا تعني أن بيانات الجهات الخارجية متاحة دون قيود لإعادة التوزيع.

تظل البيانات والمخرجات المشتقة خاضعة لشروط وأحكام مزوديها الأصليين.

سيُحدد ترخيص خاص بالمشروع بعد التحقق من شروط استخدام مصادر البيانات.

### 11. رابط المستودع

**GitHub:**

https://github.com/bada-sys/Misrata-Wind-Comparison-2001-2025

### 12. إعداد وتطوير

**Geo Badr**  
**قوة العلوم المكانية | The Power of Spatial Sciences**

---

*هذا المستودع مخصص للبحث والتقييم العلمي وقابلية إعادة الإنتاج. وتظل منتجات البيانات خاضعة لشروط وأحكام الجهات الأصلية الموفرة لها.*

*This repository is intended for research, scientific evaluation, and reproducibility. Data products retain their respective original providers' terms and conditions.*
