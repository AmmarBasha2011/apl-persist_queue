# مكتبة persist_queue للغة APL

مكتبة persistqueue للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `persistqueue`.

## التثبيت

```
عمار مكتبة تحميل persist_queue
```

أو من داخل مشروعك:

```apl
استورد persistqueue
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `persistqueue`، فلازم تكون متسطبة:

```
pip install persist-queue
```

## الكلمات اللي بتضيفها

**116 عنصراً عربياً** (الدوال: 114، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_أغلق` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.close` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_بوت` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.put` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_بوت_نويت` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.put_nowait` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_تاسك_دون` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.task_done` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_جلب` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.get` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_جلب_نويت` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.get_nowait` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_حدّث` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.update` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_فول` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.full` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_قسيز` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.qsize` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_يمبتي` | `persistqueue.async_sqlqueue.AsyncSQLiteQueue.empty` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فريد_Q` | `persistqueue.async_sqlqueue.AsyncUniqueQ` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فريد_Q_بوت` | `persistqueue.async_sqlqueue.AsyncUniqueQ.put` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فيفوسق_ليت_كويوي` | `persistqueue.async_sqlqueue.AsyncFIFOSQLiteQueue` | دالة |
| `بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فيلوسق_ليت_كويوي` | `persistqueue.async_sqlqueue.AsyncFILOSQLiteQueue` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اتوميك_رينام_اسينك` | `persistqueue.async_queue.atomic_rename_async` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي` | `persistqueue.async_queue.AsyncQueue` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_أغلق` | `persistqueue.async_queue.AsyncQueue.close` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_اربط` | `persistqueue.async_queue.AsyncQueue.join` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_بوت` | `persistqueue.async_queue.AsyncQueue.put` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_بوت_نويت` | `persistqueue.async_queue.AsyncQueue.put_nowait` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_تاسك_دون` | `persistqueue.async_queue.AsyncQueue.task_done` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_جلب` | `persistqueue.async_queue.AsyncQueue.get` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_جلب_نويت` | `persistqueue.async_queue.AsyncQueue.get_nowait` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_فول` | `persistqueue.async_queue.AsyncQueue.full` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_قسيز` | `persistqueue.async_queue.AsyncQueue.qsize` | دالة |
| `بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_يمبتي` | `persistqueue.async_queue.AsyncQueue.empty` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس` | `persistqueue.pdict.PDict` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_جلب` | `persistqueue.pdict.PDict.get` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_عناصر` | `persistqueue.pdict.PDict.items` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_قيم` | `persistqueue.pdict.PDict.values` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_مفاتيح` | `persistqueue.pdict.PDict.keys` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_يتيرفالويس` | `persistqueue.pdict.PDict.itervalues` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_يتيركيس` | `persistqueue.pdict.PDict.iterkeys` | دالة |
| `بيرسيستكويوي_بديكت_P_قاموس_يتيريتيمس` | `persistqueue.pdict.PDict.iteritems` | دالة |
| `بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي` | `persistqueue.priorityqueue.PriorityQueue` | دالة |
| `بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي_بوت` | `persistqueue.priorityqueue.PriorityQueue.put` | دالة |
| `بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي_بوت_نويت` | `persistqueue.priorityqueue.PriorityQueue.put_nowait` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي` | `persistqueue.sqlackqueue.SQLiteAckQueue` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك` | `persistqueue.sqlackqueue.SQLiteAckQueue.ack` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك_فيليد` | `persistqueue.sqlackqueue.SQLiteAckQueue.ack_failed` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك_فيليد_عدد` | `persistqueue.sqlackqueue.SQLiteAckQueue.ack_failed_count` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اكتيف_حجم` | `persistqueue.sqlackqueue.SQLiteAckQueue.active_size` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اكيد_عدد` | `persistqueue.sqlackqueue.SQLiteAckQueue.acked_count` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_امسح_اكيد_بيانات` | `persistqueue.sqlackqueue.SQLiteAckQueue.clear_acked_data` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_بوت` | `persistqueue.sqlackqueue.SQLiteAckQueue.put` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_تاسك_دون` | `persistqueue.sqlackqueue.SQLiteAckQueue.task_done` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_جلب` | `persistqueue.sqlackqueue.SQLiteAckQueue.get` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_حدّث` | `persistqueue.sqlackqueue.SQLiteAckQueue.update` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ريدي_عدد` | `persistqueue.sqlackqueue.SQLiteAckQueue.ready_count` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ريسوم_وناك_تاسكس` | `persistqueue.sqlackqueue.SQLiteAckQueue.resume_unack_tasks` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_فول` | `persistqueue.sqlackqueue.SQLiteAckQueue.full` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_قسيز` | `persistqueue.sqlackqueue.SQLiteAckQueue.qsize` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_كويوي` | `persistqueue.sqlackqueue.SQLiteAckQueue.queue` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ناك` | `persistqueue.sqlackqueue.SQLiteAckQueue.nack` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_وناك_عدد` | `persistqueue.sqlackqueue.SQLiteAckQueue.unack_count` | دالة |
| `بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_يمبتي` | `persistqueue.sqlackqueue.SQLiteAckQueue.empty` | دالة |
| `بيرسيستكويوي_سقلاكويوي_اك_ستاتوس` | `persistqueue.sqlackqueue.AckStatus` | دالة |
| `بيرسيستكويوي_سقلاكويوي_فريد_اك_Q` | `persistqueue.sqlackqueue.UniqueAckQ` | دالة |
| `بيرسيستكويوي_سقلاكويوي_فريد_اك_Q_بوت` | `persistqueue.sqlackqueue.UniqueAckQ.put` | دالة |
| `بيرسيستكويوي_سقلاكويوي_فيلوسق_ليت_اك_كويوي` | `persistqueue.sqlackqueue.FILOSQLiteAckQueue` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس` | `persistqueue.sqlbase.SQLBase` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_تاسك_دون` | `persistqueue.sqlbase.SQLBase.task_done` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_جلب` | `persistqueue.sqlbase.SQLBase.get` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_جلب_نويت` | `persistqueue.sqlbase.SQLBase.get_nowait` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_حدّث` | `persistqueue.sqlbase.SQLBase.update` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_شرينك_ديسك_وساج` | `persistqueue.sqlbase.SQLBase.shrink_disk_usage` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_فول` | `persistqueue.sqlbase.SQLBase.full` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_قسيز` | `persistqueue.sqlbase.SQLBase.qsize` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_كويوي` | `persistqueue.sqlbase.SQLBase.queue` | دالة |
| `بيرسيستكويوي_سقلباس_SQL_أساس_يمبتي` | `persistqueue.sqlbase.SQLBase.empty` | دالة |
| `بيرسيستكويوي_سقلباس_SQ_ليت_أساس` | `persistqueue.sqlbase.SQLiteBase` | دالة |
| `بيرسيستكويوي_سقلباس_SQ_ليت_أساس_أغلق` | `persistqueue.sqlbase.SQLiteBase.close` | دالة |
| `بيرسيستكويوي_سقلباس_كوميت_يجنور_خطأ` | `persistqueue.sqlbase.commit_ignore_error` | دالة |
| `بيرسيستكويوي_سقلباس_ويث_كونديتيونال_ترانساكتيون` | `persistqueue.sqlbase.with_conditional_transaction` | دالة |
| `بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي` | `persistqueue.sqlqueue.SQLiteQueue` | دالة |
| `بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي_بوت` | `persistqueue.sqlqueue.SQLiteQueue.put` | دالة |
| `بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي_بوت_نويت` | `persistqueue.sqlqueue.SQLiteQueue.put_nowait` | دالة |
| `بيرسيستكويوي_سقلكويوي_فريد_Q` | `persistqueue.sqlqueue.UniqueQ` | دالة |
| `بيرسيستكويوي_سقلكويوي_فريد_Q_بوت` | `persistqueue.sqlqueue.UniqueQ.put` | دالة |
| `بيرسيستكويوي_سقلكويوي_فيلوسق_ليت_كويوي` | `persistqueue.sqlqueue.FILOSQLiteQueue` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_حمّل` | `persistqueue.serializers.async_pickle.load` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_دومبس` | `persistqueue.serializers.async_pickle.dumps` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_فرّغ` | `persistqueue.serializers.async_pickle.dump` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_لودس` | `persistqueue.serializers.async_pickle.loads` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_بيكل_حمّل` | `persistqueue.serializers.pickle.load` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_بيكل_دومبس` | `persistqueue.serializers.pickle.dumps` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_بيكل_فرّغ` | `persistqueue.serializers.pickle.dump` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_بيكل_لودس` | `persistqueue.serializers.pickle.loads` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_جسون_حمّل` | `persistqueue.serializers.json.load` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_جسون_دومبس` | `persistqueue.serializers.json.dumps` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_جسون_فرّغ` | `persistqueue.serializers.json.dump` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_جسون_لودس` | `persistqueue.serializers.json.loads` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_كبور_2_حمّل` | `persistqueue.serializers.cbor2.load` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_كبور_2_دومبس` | `persistqueue.serializers.cbor2.dumps` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_كبور_2_فرّغ` | `persistqueue.serializers.cbor2.dump` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_كبور_2_لودس` | `persistqueue.serializers.cbor2.loads` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_مسجباك_حمّل` | `persistqueue.serializers.msgpack.load` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_مسجباك_دومبس` | `persistqueue.serializers.msgpack.dumps` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_مسجباك_فرّغ` | `persistqueue.serializers.msgpack.dump` | دالة |
| `بيرسيستكويوي_سيرياليزيرس_مسجباك_لودس` | `persistqueue.serializers.msgpack.loads` | دالة |
| `بيرسيستكويوي_كويوي_اتوميك_رينام` | `persistqueue.queue.atomic_rename` | دالة |
| `بيرسيستكويوي_كويوي_كويوي` | `persistqueue.queue.Queue` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_اربط` | `persistqueue.queue.Queue.join` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_بوت` | `persistqueue.queue.Queue.put` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_بوت_نويت` | `persistqueue.queue.Queue.put_nowait` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_تاسك_دون` | `persistqueue.queue.Queue.task_done` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_جلب` | `persistqueue.queue.Queue.get` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_جلب_نويت` | `persistqueue.queue.Queue.get_nowait` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_فول` | `persistqueue.queue.Queue.full` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_قسيز` | `persistqueue.queue.Queue.qsize` | دالة |
| `بيرسيستكويوي_كويوي_كويوي_يمبتي` | `persistqueue.queue.Queue.empty` | دالة |
| `بيرسيستكويوي_يكسيبتيونس_فول` | `persistqueue.exceptions.Full` | دالة |
| `بيرسيستكويوي_يكسيبتيونس_يمبتي` | `persistqueue.exceptions.Empty` | دالة |
| `بيرسيستكويوي_سقلاكويوي_TICK_FOR_WAIT` | `persistqueue.sqlackqueue.TICK_FOR_WAIT` | ثابت |
| `بيرسيستكويوي_سقلباس_TICK_FOR_WAIT` | `persistqueue.sqlbase.TICK_FOR_WAIT` | ثابت |
