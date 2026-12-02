# مكتبة cachelib للغة APL

مكتبة التخزين المؤقت. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cachelib`.

## التثبيت

```
عمار مكتبة تحميل cachelib
```

أو من داخل مشروعك:

```apl
استورد cachelib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cachelib`، فلازم تكون متسطبة:

```
pip install cachelib
```

## الكلمات اللي بتضيفها

**129 عنصراً عربياً** (الدوال: 127، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة` | `cachelib.base.BaseCache` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_أضف` | `cachelib.base.BaseCache.add` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_احذف` | `cachelib.base.BaseCache.delete` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.base.BaseCache.delete_many` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_امسح` | `cachelib.base.BaseCache.clear` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب` | `cachelib.base.BaseCache.get` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب_قاموس` | `cachelib.base.BaseCache.get_dict` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب_كثير` | `cachelib.base.BaseCache.get_many` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ديك` | `cachelib.base.BaseCache.dec` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ضبط` | `cachelib.base.BaseCache.set` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.base.BaseCache.set_many` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_يملك` | `cachelib.base.BaseCache.has` | دالة |
| `كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ينك` | `cachelib.base.BaseCache.inc` | دالة |
| `كاش_ليب_أساس_نول_ذاكرة_مؤقتة` | `cachelib.base.NullCache` | دالة |
| `كاش_ليب_أساس_نول_ذاكرة_مؤقتة_يملك` | `cachelib.base.NullCache.has` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة` | `cachelib.googlecloudstorage.GoogleCloudStorageCache` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_أضف` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.add` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.delete` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.delete_many` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_امسح` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.clear` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_جلب` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.get` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_ضبط` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.set` | دالة |
| `كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_يملك` | `cachelib.googlecloudstorage.GoogleCloudStorageCache.has` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة` | `cachelib.dynamodb.DynamoDbCache` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_أضف` | `cachelib.dynamodb.DynamoDbCache.add` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_احذف` | `cachelib.dynamodb.DynamoDbCache.delete` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_امسح` | `cachelib.dynamodb.DynamoDbCache.clear` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_جلب` | `cachelib.dynamodb.DynamoDbCache.get` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_ضبط` | `cachelib.dynamodb.DynamoDbCache.set` | دالة |
| `كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_يملك` | `cachelib.dynamodb.DynamoDbCache.has` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة` | `cachelib.redis_base.BaseRedisCache` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_أضف` | `cachelib.redis_base.BaseRedisCache.add` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف` | `cachelib.redis_base.BaseRedisCache.delete` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.redis_base.BaseRedisCache.delete_many` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_امسح` | `cachelib.redis_base.BaseRedisCache.clear` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب` | `cachelib.redis_base.BaseRedisCache.get` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كثير` | `cachelib.redis_base.BaseRedisCache.get_many` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ديك` | `cachelib.redis_base.BaseRedisCache.dec` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط` | `cachelib.redis_base.BaseRedisCache.set` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.redis_base.BaseRedisCache.set_many` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ونلينك` | `cachelib.redis_base.BaseRedisCache.unlink` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_يملك` | `cachelib.redis_base.BaseRedisCache.has` | دالة |
| `كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ينك` | `cachelib.redis_base.BaseRedisCache.inc` | دالة |
| `كاش_ليب_ريديس_ريديس_ذاكرة_مؤقتة` | `cachelib.redis.RedisCache` | دالة |
| `كاش_ليب_ريديس_ريديس_سينتينيل_ذاكرة_مؤقتة` | `cachelib.redis.RedisSentinelCache` | دالة |
| `كاش_ليب_ريديس_ريديس_كلوستير_ذاكرة_مؤقتة` | `cachelib.redis.RedisClusterCache` | دالة |
| `كاش_ليب_سيرياليزيرس_JSON_سيرياليزير` | `cachelib.serializers.JSONSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_حمّل` | `cachelib.serializers.JSONSerializer.load` | دالة |
| `كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_دومبس` | `cachelib.serializers.JSONSerializer.dumps` | دالة |
| `كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_فرّغ` | `cachelib.serializers.JSONSerializer.dump` | دالة |
| `كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_لودس` | `cachelib.serializers.JSONSerializer.loads` | دالة |
| `كاش_ليب_سيرياليزيرس_UWSGI_سيرياليزير` | `cachelib.serializers.UWSGISerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير` | `cachelib.serializers.BaseRedisSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير_دومبس` | `cachelib.serializers.BaseRedisSerializer.dumps` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير_لودس` | `cachelib.serializers.BaseRedisSerializer.loads` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_سيرياليزير` | `cachelib.serializers.BaseSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_حمّل` | `cachelib.serializers.BaseSerializer.load` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_دومبس` | `cachelib.serializers.BaseSerializer.dumps` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_فرّغ` | `cachelib.serializers.BaseSerializer.dump` | دالة |
| `كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_لودس` | `cachelib.serializers.BaseSerializer.loads` | دالة |
| `كاش_ليب_سيرياليزيرس_جوجل_كلاود_ستوراج_سيرياليزير` | `cachelib.serializers.GoogleCloudStorageSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_دينامو_دب_سيرياليزير` | `cachelib.serializers.DynamoDbSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_ريديس_سيرياليزير` | `cachelib.serializers.RedisSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_سبريد_SASL_ميمكاتشيد_سيرياليزير` | `cachelib.serializers.SpreadSASLMemcachedSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_سيمبل_سيرياليزير` | `cachelib.serializers.SimpleSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_فالكي_سيرياليزير` | `cachelib.serializers.ValkeySerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_ملف_سيستيم_سيرياليزير` | `cachelib.serializers.FileSystemSerializer` | دالة |
| `كاش_ليب_سيرياليزيرس_مونجو_دب_سيرياليزير` | `cachelib.serializers.MongoDbSerializer` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة` | `cachelib.simple.SimpleCache` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_أضف` | `cachelib.simple.SimpleCache.add` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_احذف` | `cachelib.simple.SimpleCache.delete` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_امسح` | `cachelib.simple.SimpleCache.clear` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_جلب` | `cachelib.simple.SimpleCache.get` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ديك` | `cachelib.simple.SimpleCache.dec` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ضبط` | `cachelib.simple.SimpleCache.set` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_يملك` | `cachelib.simple.SimpleCache.has` | دالة |
| `كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ينك` | `cachelib.simple.SimpleCache.inc` | دالة |
| `كاش_ليب_فالكي_فالكي_ذاكرة_مؤقتة` | `cachelib.valkey.ValkeyCache` | دالة |
| `كاش_ليب_فالكي_فالكي_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.valkey.ValkeyCache.set_many` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة` | `cachelib.file.FileSystemCache` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_أضف` | `cachelib.file.FileSystemCache.add` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_احذف` | `cachelib.file.FileSystemCache.delete` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_امسح` | `cachelib.file.FileSystemCache.clear` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_جلب` | `cachelib.file.FileSystemCache.get` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_ضبط` | `cachelib.file.FileSystemCache.set` | دالة |
| `كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_يملك` | `cachelib.file.FileSystemCache.has` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة` | `cachelib.mongodb.MongoDbCache` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_أضف` | `cachelib.mongodb.MongoDbCache.add` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_احذف` | `cachelib.mongodb.MongoDbCache.delete` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.mongodb.MongoDbCache.delete_many` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_امسح` | `cachelib.mongodb.MongoDbCache.clear` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب` | `cachelib.mongodb.MongoDbCache.get` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب_قاموس` | `cachelib.mongodb.MongoDbCache.get_dict` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب_كثير` | `cachelib.mongodb.MongoDbCache.get_many` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_ضبط` | `cachelib.mongodb.MongoDbCache.set` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.mongodb.MongoDbCache.set_many` | دالة |
| `كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_يملك` | `cachelib.mongodb.MongoDbCache.has` | دالة |
| `كاش_ليب_ميمكاتشيد_SASL_ميمكاتشيد_ذاكرة_مؤقتة` | `cachelib.memcached.SASLMemcachedCache` | دالة |
| `كاش_ليب_ميمكاتشيد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_يمبورت_بريفيريد_ميمكاتش_ليب` | `cachelib.memcached.SASLMemcachedCache.import_preferred_memcache_lib` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة` | `cachelib.memcached.SpreadSASLMemcachedCache` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_أضف` | `cachelib.memcached.SpreadSASLMemcachedCache.add` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف` | `cachelib.memcached.SpreadSASLMemcachedCache.delete` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.memcached.SpreadSASLMemcachedCache.delete_many` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب` | `cachelib.memcached.SpreadSASLMemcachedCache.get` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب_قاموس` | `cachelib.memcached.SpreadSASLMemcachedCache.get_dict` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط` | `cachelib.memcached.SpreadSASLMemcachedCache.set` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.memcached.SpreadSASLMemcachedCache.set_many` | دالة |
| `كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_يملك` | `cachelib.memcached.SpreadSASLMemcachedCache.has` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة` | `cachelib.memcached.MemcachedCache` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_أضف` | `cachelib.memcached.MemcachedCache.add` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_احذف` | `cachelib.memcached.MemcachedCache.delete` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_احذف_كثير` | `cachelib.memcached.MemcachedCache.delete_many` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_امسح` | `cachelib.memcached.MemcachedCache.clear` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب` | `cachelib.memcached.MemcachedCache.get` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب_قاموس` | `cachelib.memcached.MemcachedCache.get_dict` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب_كثير` | `cachelib.memcached.MemcachedCache.get_many` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_ضبط` | `cachelib.memcached.MemcachedCache.set` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_ضبط_كثير` | `cachelib.memcached.MemcachedCache.set_many` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_يمبورت_بريفيريد_ميمكاتش_ليب` | `cachelib.memcached.MemcachedCache.import_preferred_memcache_lib` | دالة |
| `كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_يملك` | `cachelib.memcached.MemcachedCache.has` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة` | `cachelib.uwsgi.UWSGICache` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_أضف` | `cachelib.uwsgi.UWSGICache.add` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_احذف` | `cachelib.uwsgi.UWSGICache.delete` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_امسح` | `cachelib.uwsgi.UWSGICache.clear` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_جلب` | `cachelib.uwsgi.UWSGICache.get` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_ضبط` | `cachelib.uwsgi.UWSGICache.set` | دالة |
| `كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_يملك` | `cachelib.uwsgi.UWSGICache.has` | دالة |
| `كاش_ليب_دينامودب_ريسبونس_FIELD` | `cachelib.dynamodb.RESPONSE_FIELD` | ثابت |
| `كاش_ليب_دينامودب_كريتيد_AT_FIELD` | `cachelib.dynamodb.CREATED_AT_FIELD` | ثابت |
