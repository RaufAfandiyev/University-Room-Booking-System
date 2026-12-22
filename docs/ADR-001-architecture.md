# ADR-001: Modul monolit arxitekturası

- Status: Accepted
- Kontekst: Layihə kiçikdir və 7 həftə ərzində hazırlanmalıdır.
- Qərar: Bir FastAPI tətbiqi daxilində database, models, schemas, services və API qatları ayrılır.
- Səbəb: Sadə deploy, asan test və modulların aydın məsuliyyəti.
- Nəticə: Mikroservis mürəkkəbliyi yoxdur; gələcəkdə modullar ayrıca inkişaf etdirilə bilər.
