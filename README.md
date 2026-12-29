# AWS Educate Serverless — a Lambda-style handler with pure business logic

## English

**Course:** AWS Educate Getting Started with Serverless (badge, December 2026).

**What was built:** A task API handler split into pure functions (create, complete, list) and a thin lambda_handler that maps API Gateway proxy events to HTTP responses, so the logic is testable without deploying anything.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 5 unit tests covering create, validation, duplicates, listing, completion and 404. All passing.

## العربية

**الكورس:** AWS Educate — Getting Started with Serverless (بادج، ديسمبر ٢٠٢٦).

**اللي اتبني:** هاندلر API للمهام مقسوم لدوال نقية (إنشاء، إكمال، عرض) وlambda_handler رفيع بيحوّل أحداث API Gateway لردود HTTP، فالمنطق بيتاختبار من غير نشر.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٥ اختبارات: إنشاء، تحقق، تكرار، عرض، إكمال، و404. كلها ناجحة.
