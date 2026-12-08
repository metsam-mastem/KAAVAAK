# KAAVAAK — کاوک؛ کاوشگر و اطلس دانش هوافضا و هوانوردی

نسخه 0.2.0 | دامنه جامع

**معنای نام:** کاوک، کاوشگر کوچک. KAAVAAK مأمور کشف، شناسایی، اعتبارسنجی اولیه و نقشه‌برداری از منابع معتبر هوافضا و هوانوردی است؛ اطلس دانش، نقشه ساختاریافته‌ای است که از این کاوش تولید می‌شود.

KAAVAAK کتابخانه‌ای ساختاریافته برای تمام خانواده‌های هواگرد و سامانه‌های فضایی است: هواپیماهای تجاری و عمومی، نظامی، آموزشی و آزمایشی، بالگرد، گلایدر، هواگرد سبک‌تر از هوا، پهپاد، eVTOL، ماهواره، فضاپیما، پرتابگر و زیرساخت زمینی.

## وضعیت نسخه
این نسخه پایه شامل معماری دانش، نقشه آموزشی، طبقه‌بندی پلتفرم‌ها، رجیستر منابع رسمی، رجیستر استانداردها، فهرست پروژه‌های متن‌باز و رویه کنترل اسناد است. این نسخه **آرشیو کامل PDFهای دانلودشده نیست**؛ فایل‌های حجیم FAA در محیط اجرای فعلی دریافت نشدند. هیچ فایل خارجی را دانلودشده یا اعتبارسنجی‌شده معرفی نمی‌کنیم مگر اینکه فایل، اندازه، قابلیت بازشدن و SHA-256 آن ثبت شده باشد.

## اعتبارسنجی کاتالوگ

GitHub Actions ساختار رجیستر منابع و استانداردها را در تغییرات مرتبط و Pull Requestها بررسی می‌کند. اجرای محلی همان کنترل‌ها:

```bash
python scripts/validate_catalogue.py
python -m unittest discover -s tests -v
```

اعتبارسنج، سرستون‌های CSV، ساختار ردیف‌ها، یکتایی شناسه‌های پایدار، فیلدهای ضروری و قالب مطلق HTTPS را کنترل می‌کند. این کنترل‌ها دسترس‌پذیری فعلی URLها، مالکیت حقوقی یا تأیید مهندسی منبع را اثبات نمی‌کنند.

## اصول اصلی
- دانش مشترک یک‌بار ثبت شود؛ الزامات و گواهی‌نامه‌های هر پلتفرم مستقل باقی بماند.
- هر سند ناشر، شناسه، ویرایش، تاریخ، حوزه کاربرد، مجوز، URL، وضعیت و SHA-256 داشته باشد.
- استانداردهای پولی/دارای حق نشر و اسناد کنترل‌شده بدون مجوز بازنشر نمی‌شوند.
- منابع آموزشی جایگزین داده طراحی تأییدشده، AMM/SRM/IPC کنترل‌شده یا مقررات جاری نیستند.

## شروع
- `GOVERNANCE/SOURCE_SCOUTING_WORKFLOW.md`
- `CATALOGUE/SOURCE_DISCOVERY_QUEUE.csv`
- `CATALOGUE/SOURCE_REGISTER.csv`
- `CATALOGUE/STANDARDS_REGISTER.csv`
- `CATALOGUE/PLATFORM_TAXONOMY.md`
- `CATALOGUE/LEARNING_PATHS.md`
- `CATALOGUE/OPEN_SOURCE_PROJECTS.md`
- `GOVERNANCE/DOCUMENT_CONTROL.md`
- `GOVERNANCE/INGESTION_AND_VERIFICATION.md`

## منابع رسمی
- FAA: https://www.faa.gov/regulations_policies
- FAA DRS: https://drs.faa.gov/
- EASA Easy Access Rules: https://www.easa.europa.eu/en/document-library/easy-access-rules
- NASA Technical Standards: https://standards.nasa.gov/NASA-Technical-Standards
- NASA NTRS: https://ntrs.nasa.gov/
- ICAO Publications: https://www.icao.int/publications
- AeroCommons: https://aerocommons.org/

## مرز ایمنی و انطباق
KAAVAAK مرجع آموزشی/پژوهشی است و به‌تنهایی سامانه تأیید طراحی، برنامه نگهداری مصوب، داده تعمیراتی مجاز یا مجوز پرواز نیست. برای تصمیم‌های صلاحیت پروازی باید از داده جاری و تأییدشده مرجع صلاحیت‌دار و افراد مجاز استفاده شود.
