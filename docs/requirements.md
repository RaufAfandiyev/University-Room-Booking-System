# Tələblər və user story-lər

## User stories

1. Tələbə kimi otaqların siyahısını görmək istəyirəm ki, uyğun otaq seçə bilim.
   - Qəbul meyarı: GET /rooms bütün otaqları qaytarır.
2. Administrator kimi yeni otaq əlavə etmək istəyirəm.
   - Qəbul meyarı: ad, tutum və yer düzgün olduqda otaq yaradılır; ad unikal olmalıdır.
3. Tələbə kimi otağı müəyyən vaxt üçün rezerv etmək istəyirəm.
   - Qəbul meyarı: otaq mövcud olmalı, bitmə vaxtı başlanğıcdan sonra olmalıdır.
4. Tələbə kimi rezervasiyalar siyahısını görmək istəyirəm.
   - Qəbul meyarı: GET /bookings rezervasiyaları başlanğıc vaxtına görə qaytarır.
5. Tələbə kimi rezervasiyanı ləğv etmək istəyirəm.
   - Qəbul meyarı: mövcud rezervasiyanın statusu cancelled olur.
6. Sistem kimi eyni otağın üst-üstə düşən rezervasiyasını rədd etmək istəyirəm.
   - Qəbul meyarı: üst-üstə düşmə varsa HTTP 409 qaytarılır.
7. Sistem kimi ləğv edilmiş rezervasiyanın otağı bloklamamasını istəyirəm.
   - Qəbul meyarı: ləğvdən sonra həmin interval üçün yeni rezervasiya mümkündür.
8. İstifadəçi kimi xidmətin işlək olub-olmadığını yoxlamaq istəyirəm.
   - Qəbul meyarı: GET /health {"status":"ok"} qaytarır.

## Çətin hissə: eyni otaqda vaxt toqquşmasının qarşısı

### Ssenari 1 — üst-üstə düşən interval
Given otaq 10:00–11:00 üçün təsdiqlənmiş rezervasiyaya malikdir
When başqa istifadəçi 10:30–11:30 üçün rezervasiya yaradır
Then sistem HTTP 409 qaytarmalı və ikinci rezervasiyanı yaratmamalıdır.

### Ssenari 2 — ardıcıl intervallar
Given otaq 10:00–11:00 üçün rezerv edilib
When istifadəçi 11:00–12:00 üçün rezervasiya yaradır
Then rezervasiya qəbul edilməlidir.

### Ssenari 3 — ləğv
Given 10:00–11:00 rezervasiyası ləğv edilib
When həmin interval üçün yeni rezervasiya edilir
Then yeni rezervasiya qəbul edilməlidir.

### Ssenari 4 — səhv vaxt
Given bitmə vaxtı başlanğıc vaxtından əvvəl və ya ona bərabərdir
When rezervasiya sorğusu göndərilir
Then sistem sorğunu HTTP 422 ilə rədd etməlidir.

## Qeyd
PostgreSQL istifadə ediləndə Alembic miqrasiyası `btree_gist` və exclusion constraint yaradır; bu, eyni anda gələn sorğularda da vaxt intervalı toqquşmasını DB səviyyəsində bloklayır. SQLite test mühiti biznes qaydasının adi halları üçün istifadə olunur; paralel sorğu zəmanəti PostgreSQL mühitində yoxlanmalıdır.
