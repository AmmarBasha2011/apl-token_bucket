Last updated: 2026-12-04

# مكتبة token_bucket للغة APL

مكتبة token_bucket للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `token_bucket`.

## التثبيت

```
عمار مكتبة تحميل token_bucket
```

أو من داخل مشروعك:

```apl
استورد token_bucket
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `token_bucket`، فلازم تكون متسطبة:

```
pip install token_bucket
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توكين_بوكيت_ستوراج_أساس_ستوراج_أساس` | `token_bucket.storage_base.StorageBase` | دالة |
| `توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_استهلك` | `token_bucket.storage_base.StorageBase.consume` | دالة |
| `توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_جلب_توكين_عدد` | `token_bucket.storage_base.StorageBase.get_token_count` | دالة |
| `توكين_بوكيت_ستوراج_أساس_ستوراج_أساس_ريبلينيش` | `token_bucket.storage_base.StorageBase.replenish` | دالة |
| `توكين_بوكيت_ستوراج_ميموري_ستوراج` | `token_bucket.storage.MemoryStorage` | دالة |
| `توكين_بوكيت_ستوراج_ميموري_ستوراج_استهلك` | `token_bucket.storage.MemoryStorage.consume` | دالة |
| `توكين_بوكيت_ستوراج_ميموري_ستوراج_جلب_توكين_عدد` | `token_bucket.storage.MemoryStorage.get_token_count` | دالة |
| `توكين_بوكيت_ستوراج_ميموري_ستوراج_ريبلينيش` | `token_bucket.storage.MemoryStorage.replenish` | دالة |
| `توكين_بوكيت_ليميتير_ليميتير` | `token_bucket.limiter.Limiter` | دالة |
| `توكين_بوكيت_ليميتير_ليميتير_استهلك` | `token_bucket.limiter.Limiter.consume` | دالة |
