"""مولّد تلقائياً — مكتبة cachelib لـ APL.

مكتبة التخزين المؤقت.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cachelib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CACHELIB_FUNCS = {
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة": "cachelib.base.BaseCache",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_أضف": "cachelib.base.BaseCache.add",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_احذف": "cachelib.base.BaseCache.delete",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_احذف_كثير": "cachelib.base.BaseCache.delete_many",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_امسح": "cachelib.base.BaseCache.clear",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب": "cachelib.base.BaseCache.get",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب_قاموس": "cachelib.base.BaseCache.get_dict",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_جلب_كثير": "cachelib.base.BaseCache.get_many",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ديك": "cachelib.base.BaseCache.dec",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ضبط": "cachelib.base.BaseCache.set",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.base.BaseCache.set_many",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_يملك": "cachelib.base.BaseCache.has",
    "كاش_ليب_أساس_أساس_ذاكرة_مؤقتة_ينك": "cachelib.base.BaseCache.inc",
    "كاش_ليب_أساس_نول_ذاكرة_مؤقتة": "cachelib.base.NullCache",
    "كاش_ليب_أساس_نول_ذاكرة_مؤقتة_يملك": "cachelib.base.NullCache.has",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة": "cachelib.googlecloudstorage.GoogleCloudStorageCache",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_أضف": "cachelib.googlecloudstorage.GoogleCloudStorageCache.add",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف": "cachelib.googlecloudstorage.GoogleCloudStorageCache.delete",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_احذف_كثير": "cachelib.googlecloudstorage.GoogleCloudStorageCache.delete_many",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_امسح": "cachelib.googlecloudstorage.GoogleCloudStorageCache.clear",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_جلب": "cachelib.googlecloudstorage.GoogleCloudStorageCache.get",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_ضبط": "cachelib.googlecloudstorage.GoogleCloudStorageCache.set",
    "كاش_ليب_جوجليكلاودستوراج_جوجل_كلاود_ستوراج_ذاكرة_مؤقتة_يملك": "cachelib.googlecloudstorage.GoogleCloudStorageCache.has",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة": "cachelib.dynamodb.DynamoDbCache",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_أضف": "cachelib.dynamodb.DynamoDbCache.add",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_احذف": "cachelib.dynamodb.DynamoDbCache.delete",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_امسح": "cachelib.dynamodb.DynamoDbCache.clear",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_جلب": "cachelib.dynamodb.DynamoDbCache.get",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_ضبط": "cachelib.dynamodb.DynamoDbCache.set",
    "كاش_ليب_دينامودب_دينامو_دب_ذاكرة_مؤقتة_يملك": "cachelib.dynamodb.DynamoDbCache.has",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة": "cachelib.redis_base.BaseRedisCache",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_أضف": "cachelib.redis_base.BaseRedisCache.add",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف": "cachelib.redis_base.BaseRedisCache.delete",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف_كثير": "cachelib.redis_base.BaseRedisCache.delete_many",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_امسح": "cachelib.redis_base.BaseRedisCache.clear",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب": "cachelib.redis_base.BaseRedisCache.get",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كثير": "cachelib.redis_base.BaseRedisCache.get_many",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ديك": "cachelib.redis_base.BaseRedisCache.dec",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط": "cachelib.redis_base.BaseRedisCache.set",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.redis_base.BaseRedisCache.set_many",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ونلينك": "cachelib.redis_base.BaseRedisCache.unlink",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_يملك": "cachelib.redis_base.BaseRedisCache.has",
    "كاش_ليب_ريديس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ينك": "cachelib.redis_base.BaseRedisCache.inc",
    "كاش_ليب_ريديس_ريديس_ذاكرة_مؤقتة": "cachelib.redis.RedisCache",
    "كاش_ليب_ريديس_ريديس_سينتينيل_ذاكرة_مؤقتة": "cachelib.redis.RedisSentinelCache",
    "كاش_ليب_ريديس_ريديس_كلوستير_ذاكرة_مؤقتة": "cachelib.redis.RedisClusterCache",
    "كاش_ليب_سيرياليزيرس_JSON_سيرياليزير": "cachelib.serializers.JSONSerializer",
    "كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_حمّل": "cachelib.serializers.JSONSerializer.load",
    "كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_دومبس": "cachelib.serializers.JSONSerializer.dumps",
    "كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_فرّغ": "cachelib.serializers.JSONSerializer.dump",
    "كاش_ليب_سيرياليزيرس_JSON_سيرياليزير_لودس": "cachelib.serializers.JSONSerializer.loads",
    "كاش_ليب_سيرياليزيرس_UWSGI_سيرياليزير": "cachelib.serializers.UWSGISerializer",
    "كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير": "cachelib.serializers.BaseRedisSerializer",
    "كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير_دومبس": "cachelib.serializers.BaseRedisSerializer.dumps",
    "كاش_ليب_سيرياليزيرس_أساس_ريديس_سيرياليزير_لودس": "cachelib.serializers.BaseRedisSerializer.loads",
    "كاش_ليب_سيرياليزيرس_أساس_سيرياليزير": "cachelib.serializers.BaseSerializer",
    "كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_حمّل": "cachelib.serializers.BaseSerializer.load",
    "كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_دومبس": "cachelib.serializers.BaseSerializer.dumps",
    "كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_فرّغ": "cachelib.serializers.BaseSerializer.dump",
    "كاش_ليب_سيرياليزيرس_أساس_سيرياليزير_لودس": "cachelib.serializers.BaseSerializer.loads",
    "كاش_ليب_سيرياليزيرس_جوجل_كلاود_ستوراج_سيرياليزير": "cachelib.serializers.GoogleCloudStorageSerializer",
    "كاش_ليب_سيرياليزيرس_دينامو_دب_سيرياليزير": "cachelib.serializers.DynamoDbSerializer",
    "كاش_ليب_سيرياليزيرس_ريديس_سيرياليزير": "cachelib.serializers.RedisSerializer",
    "كاش_ليب_سيرياليزيرس_سبريد_SASL_ميمكاتشيد_سيرياليزير": "cachelib.serializers.SpreadSASLMemcachedSerializer",
    "كاش_ليب_سيرياليزيرس_سيمبل_سيرياليزير": "cachelib.serializers.SimpleSerializer",
    "كاش_ليب_سيرياليزيرس_فالكي_سيرياليزير": "cachelib.serializers.ValkeySerializer",
    "كاش_ليب_سيرياليزيرس_ملف_سيستيم_سيرياليزير": "cachelib.serializers.FileSystemSerializer",
    "كاش_ليب_سيرياليزيرس_مونجو_دب_سيرياليزير": "cachelib.serializers.MongoDbSerializer",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة": "cachelib.simple.SimpleCache",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_أضف": "cachelib.simple.SimpleCache.add",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_احذف": "cachelib.simple.SimpleCache.delete",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_امسح": "cachelib.simple.SimpleCache.clear",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_جلب": "cachelib.simple.SimpleCache.get",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ديك": "cachelib.simple.SimpleCache.dec",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ضبط": "cachelib.simple.SimpleCache.set",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_يملك": "cachelib.simple.SimpleCache.has",
    "كاش_ليب_سيمبل_سيمبل_ذاكرة_مؤقتة_ينك": "cachelib.simple.SimpleCache.inc",
    "كاش_ليب_فالكي_فالكي_ذاكرة_مؤقتة": "cachelib.valkey.ValkeyCache",
    "كاش_ليب_فالكي_فالكي_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.valkey.ValkeyCache.set_many",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة": "cachelib.file.FileSystemCache",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_أضف": "cachelib.file.FileSystemCache.add",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_احذف": "cachelib.file.FileSystemCache.delete",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_امسح": "cachelib.file.FileSystemCache.clear",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_جلب": "cachelib.file.FileSystemCache.get",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_ضبط": "cachelib.file.FileSystemCache.set",
    "كاش_ليب_ملف_ملف_سيستيم_ذاكرة_مؤقتة_يملك": "cachelib.file.FileSystemCache.has",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة": "cachelib.mongodb.MongoDbCache",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_أضف": "cachelib.mongodb.MongoDbCache.add",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_احذف": "cachelib.mongodb.MongoDbCache.delete",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_احذف_كثير": "cachelib.mongodb.MongoDbCache.delete_many",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_امسح": "cachelib.mongodb.MongoDbCache.clear",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب": "cachelib.mongodb.MongoDbCache.get",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب_قاموس": "cachelib.mongodb.MongoDbCache.get_dict",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_جلب_كثير": "cachelib.mongodb.MongoDbCache.get_many",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_ضبط": "cachelib.mongodb.MongoDbCache.set",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.mongodb.MongoDbCache.set_many",
    "كاش_ليب_مونجودب_مونجو_دب_ذاكرة_مؤقتة_يملك": "cachelib.mongodb.MongoDbCache.has",
    "كاش_ليب_ميمكاتشيد_SASL_ميمكاتشيد_ذاكرة_مؤقتة": "cachelib.memcached.SASLMemcachedCache",
    "كاش_ليب_ميمكاتشيد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_يمبورت_بريفيريد_ميمكاتش_ليب": "cachelib.memcached.SASLMemcachedCache.import_preferred_memcache_lib",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة": "cachelib.memcached.SpreadSASLMemcachedCache",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_أضف": "cachelib.memcached.SpreadSASLMemcachedCache.add",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف": "cachelib.memcached.SpreadSASLMemcachedCache.delete",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_احذف_كثير": "cachelib.memcached.SpreadSASLMemcachedCache.delete_many",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب": "cachelib.memcached.SpreadSASLMemcachedCache.get",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_جلب_قاموس": "cachelib.memcached.SpreadSASLMemcachedCache.get_dict",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط": "cachelib.memcached.SpreadSASLMemcachedCache.set",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.memcached.SpreadSASLMemcachedCache.set_many",
    "كاش_ليب_ميمكاتشيد_سبريد_SASL_ميمكاتشيد_ذاكرة_مؤقتة_يملك": "cachelib.memcached.SpreadSASLMemcachedCache.has",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة": "cachelib.memcached.MemcachedCache",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_أضف": "cachelib.memcached.MemcachedCache.add",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_احذف": "cachelib.memcached.MemcachedCache.delete",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_احذف_كثير": "cachelib.memcached.MemcachedCache.delete_many",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_امسح": "cachelib.memcached.MemcachedCache.clear",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب": "cachelib.memcached.MemcachedCache.get",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب_قاموس": "cachelib.memcached.MemcachedCache.get_dict",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_جلب_كثير": "cachelib.memcached.MemcachedCache.get_many",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_ضبط": "cachelib.memcached.MemcachedCache.set",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_ضبط_كثير": "cachelib.memcached.MemcachedCache.set_many",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_يمبورت_بريفيريد_ميمكاتش_ليب": "cachelib.memcached.MemcachedCache.import_preferred_memcache_lib",
    "كاش_ليب_ميمكاتشيد_ميمكاتشيد_ذاكرة_مؤقتة_يملك": "cachelib.memcached.MemcachedCache.has",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة": "cachelib.uwsgi.UWSGICache",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_أضف": "cachelib.uwsgi.UWSGICache.add",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_احذف": "cachelib.uwsgi.UWSGICache.delete",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_امسح": "cachelib.uwsgi.UWSGICache.clear",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_جلب": "cachelib.uwsgi.UWSGICache.get",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_ضبط": "cachelib.uwsgi.UWSGICache.set",
    "كاش_ليب_وسجي_UWSGI_ذاكرة_مؤقتة_يملك": "cachelib.uwsgi.UWSGICache.has",
}

CACHELIB_CONSTS = {
    "كاش_ليب_دينامودب_ريسبونس_FIELD": "cachelib.dynamodb.RESPONSE_FIELD",
    "كاش_ليب_دينامودب_كريتيد_AT_FIELD": "cachelib.dynamodb.CREATED_AT_FIELD",
}

IMPORT_MODULES = ['cachelib', 'cachelib.base', 'cachelib.dynamodb', 'cachelib.file', 'cachelib.googlecloudstorage', 'cachelib.memcached', 'cachelib.mongodb', 'cachelib.redis', 'cachelib.redis_base', 'cachelib.serializers', 'cachelib.simple', 'cachelib.uwsgi', 'cachelib.valkey']
IMPORT_CHECK = r"(?<![\w.])(?:cachelib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CACHELIB_HELP = [
    "# cachelib - مكتبة التخزين المؤقت",
]

_CACHELIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cachelib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CACHELIB_CONSTS:
        return CACHELIB_CONSTS[word]
    if word in CACHELIB_FUNCS:
        return CACHELIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CACHELIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CACHELIB_TOKEN.sub(_cachelib_replace, text)
