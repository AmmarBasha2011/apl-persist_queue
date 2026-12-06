"""مولّد تلقائياً — مكتبة persist_queue لـ APL.

مكتبة persistqueue للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية persistqueue، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERSIST_QUEUE_FUNCS = {
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي": "persistqueue.async_sqlqueue.AsyncSQLiteQueue",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_أغلق": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.close",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_بوت": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.put",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_بوت_نويت": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.put_nowait",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_تاسك_دون": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.task_done",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_جلب": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.get",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_جلب_نويت": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.get_nowait",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_حدّث": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.update",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_فول": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.full",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_قسيز": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.qsize",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_SQ_ليت_كويوي_يمبتي": "persistqueue.async_sqlqueue.AsyncSQLiteQueue.empty",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فريد_Q": "persistqueue.async_sqlqueue.AsyncUniqueQ",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فريد_Q_بوت": "persistqueue.async_sqlqueue.AsyncUniqueQ.put",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فيفوسق_ليت_كويوي": "persistqueue.async_sqlqueue.AsyncFIFOSQLiteQueue",
    "بيرسيستكويوي_اسينك_سقلكويوي_اسينك_فيلوسق_ليت_كويوي": "persistqueue.async_sqlqueue.AsyncFILOSQLiteQueue",
    "بيرسيستكويوي_اسينك_كويوي_اتوميك_رينام_اسينك": "persistqueue.async_queue.atomic_rename_async",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي": "persistqueue.async_queue.AsyncQueue",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_أغلق": "persistqueue.async_queue.AsyncQueue.close",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_اربط": "persistqueue.async_queue.AsyncQueue.join",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_بوت": "persistqueue.async_queue.AsyncQueue.put",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_بوت_نويت": "persistqueue.async_queue.AsyncQueue.put_nowait",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_تاسك_دون": "persistqueue.async_queue.AsyncQueue.task_done",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_جلب": "persistqueue.async_queue.AsyncQueue.get",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_جلب_نويت": "persistqueue.async_queue.AsyncQueue.get_nowait",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_فول": "persistqueue.async_queue.AsyncQueue.full",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_قسيز": "persistqueue.async_queue.AsyncQueue.qsize",
    "بيرسيستكويوي_اسينك_كويوي_اسينك_كويوي_يمبتي": "persistqueue.async_queue.AsyncQueue.empty",
    "بيرسيستكويوي_بديكت_P_قاموس": "persistqueue.pdict.PDict",
    "بيرسيستكويوي_بديكت_P_قاموس_جلب": "persistqueue.pdict.PDict.get",
    "بيرسيستكويوي_بديكت_P_قاموس_عناصر": "persistqueue.pdict.PDict.items",
    "بيرسيستكويوي_بديكت_P_قاموس_قيم": "persistqueue.pdict.PDict.values",
    "بيرسيستكويوي_بديكت_P_قاموس_مفاتيح": "persistqueue.pdict.PDict.keys",
    "بيرسيستكويوي_بديكت_P_قاموس_يتيرفالويس": "persistqueue.pdict.PDict.itervalues",
    "بيرسيستكويوي_بديكت_P_قاموس_يتيركيس": "persistqueue.pdict.PDict.iterkeys",
    "بيرسيستكويوي_بديكت_P_قاموس_يتيريتيمس": "persistqueue.pdict.PDict.iteritems",
    "بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي": "persistqueue.priorityqueue.PriorityQueue",
    "بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي_بوت": "persistqueue.priorityqueue.PriorityQueue.put",
    "بيرسيستكويوي_بريوريتيكويوي_بريوريتي_كويوي_بوت_نويت": "persistqueue.priorityqueue.PriorityQueue.put_nowait",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي": "persistqueue.sqlackqueue.SQLiteAckQueue",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك": "persistqueue.sqlackqueue.SQLiteAckQueue.ack",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك_فيليد": "persistqueue.sqlackqueue.SQLiteAckQueue.ack_failed",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اك_فيليد_عدد": "persistqueue.sqlackqueue.SQLiteAckQueue.ack_failed_count",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اكتيف_حجم": "persistqueue.sqlackqueue.SQLiteAckQueue.active_size",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_اكيد_عدد": "persistqueue.sqlackqueue.SQLiteAckQueue.acked_count",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_امسح_اكيد_بيانات": "persistqueue.sqlackqueue.SQLiteAckQueue.clear_acked_data",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_بوت": "persistqueue.sqlackqueue.SQLiteAckQueue.put",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_تاسك_دون": "persistqueue.sqlackqueue.SQLiteAckQueue.task_done",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_جلب": "persistqueue.sqlackqueue.SQLiteAckQueue.get",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_حدّث": "persistqueue.sqlackqueue.SQLiteAckQueue.update",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ريدي_عدد": "persistqueue.sqlackqueue.SQLiteAckQueue.ready_count",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ريسوم_وناك_تاسكس": "persistqueue.sqlackqueue.SQLiteAckQueue.resume_unack_tasks",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_فول": "persistqueue.sqlackqueue.SQLiteAckQueue.full",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_قسيز": "persistqueue.sqlackqueue.SQLiteAckQueue.qsize",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_كويوي": "persistqueue.sqlackqueue.SQLiteAckQueue.queue",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_ناك": "persistqueue.sqlackqueue.SQLiteAckQueue.nack",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_وناك_عدد": "persistqueue.sqlackqueue.SQLiteAckQueue.unack_count",
    "بيرسيستكويوي_سقلاكويوي_SQ_ليت_اك_كويوي_يمبتي": "persistqueue.sqlackqueue.SQLiteAckQueue.empty",
    "بيرسيستكويوي_سقلاكويوي_اك_ستاتوس": "persistqueue.sqlackqueue.AckStatus",
    "بيرسيستكويوي_سقلاكويوي_فريد_اك_Q": "persistqueue.sqlackqueue.UniqueAckQ",
    "بيرسيستكويوي_سقلاكويوي_فريد_اك_Q_بوت": "persistqueue.sqlackqueue.UniqueAckQ.put",
    "بيرسيستكويوي_سقلاكويوي_فيلوسق_ليت_اك_كويوي": "persistqueue.sqlackqueue.FILOSQLiteAckQueue",
    "بيرسيستكويوي_سقلباس_SQL_أساس": "persistqueue.sqlbase.SQLBase",
    "بيرسيستكويوي_سقلباس_SQL_أساس_تاسك_دون": "persistqueue.sqlbase.SQLBase.task_done",
    "بيرسيستكويوي_سقلباس_SQL_أساس_جلب": "persistqueue.sqlbase.SQLBase.get",
    "بيرسيستكويوي_سقلباس_SQL_أساس_جلب_نويت": "persistqueue.sqlbase.SQLBase.get_nowait",
    "بيرسيستكويوي_سقلباس_SQL_أساس_حدّث": "persistqueue.sqlbase.SQLBase.update",
    "بيرسيستكويوي_سقلباس_SQL_أساس_شرينك_ديسك_وساج": "persistqueue.sqlbase.SQLBase.shrink_disk_usage",
    "بيرسيستكويوي_سقلباس_SQL_أساس_فول": "persistqueue.sqlbase.SQLBase.full",
    "بيرسيستكويوي_سقلباس_SQL_أساس_قسيز": "persistqueue.sqlbase.SQLBase.qsize",
    "بيرسيستكويوي_سقلباس_SQL_أساس_كويوي": "persistqueue.sqlbase.SQLBase.queue",
    "بيرسيستكويوي_سقلباس_SQL_أساس_يمبتي": "persistqueue.sqlbase.SQLBase.empty",
    "بيرسيستكويوي_سقلباس_SQ_ليت_أساس": "persistqueue.sqlbase.SQLiteBase",
    "بيرسيستكويوي_سقلباس_SQ_ليت_أساس_أغلق": "persistqueue.sqlbase.SQLiteBase.close",
    "بيرسيستكويوي_سقلباس_كوميت_يجنور_خطأ": "persistqueue.sqlbase.commit_ignore_error",
    "بيرسيستكويوي_سقلباس_ويث_كونديتيونال_ترانساكتيون": "persistqueue.sqlbase.with_conditional_transaction",
    "بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي": "persistqueue.sqlqueue.SQLiteQueue",
    "بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي_بوت": "persistqueue.sqlqueue.SQLiteQueue.put",
    "بيرسيستكويوي_سقلكويوي_SQ_ليت_كويوي_بوت_نويت": "persistqueue.sqlqueue.SQLiteQueue.put_nowait",
    "بيرسيستكويوي_سقلكويوي_فريد_Q": "persistqueue.sqlqueue.UniqueQ",
    "بيرسيستكويوي_سقلكويوي_فريد_Q_بوت": "persistqueue.sqlqueue.UniqueQ.put",
    "بيرسيستكويوي_سقلكويوي_فيلوسق_ليت_كويوي": "persistqueue.sqlqueue.FILOSQLiteQueue",
    "بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_حمّل": "persistqueue.serializers.async_pickle.load",
    "بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_دومبس": "persistqueue.serializers.async_pickle.dumps",
    "بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_فرّغ": "persistqueue.serializers.async_pickle.dump",
    "بيرسيستكويوي_سيرياليزيرس_اسينك_بيكل_لودس": "persistqueue.serializers.async_pickle.loads",
    "بيرسيستكويوي_سيرياليزيرس_بيكل_حمّل": "persistqueue.serializers.pickle.load",
    "بيرسيستكويوي_سيرياليزيرس_بيكل_دومبس": "persistqueue.serializers.pickle.dumps",
    "بيرسيستكويوي_سيرياليزيرس_بيكل_فرّغ": "persistqueue.serializers.pickle.dump",
    "بيرسيستكويوي_سيرياليزيرس_بيكل_لودس": "persistqueue.serializers.pickle.loads",
    "بيرسيستكويوي_سيرياليزيرس_جسون_حمّل": "persistqueue.serializers.json.load",
    "بيرسيستكويوي_سيرياليزيرس_جسون_دومبس": "persistqueue.serializers.json.dumps",
    "بيرسيستكويوي_سيرياليزيرس_جسون_فرّغ": "persistqueue.serializers.json.dump",
    "بيرسيستكويوي_سيرياليزيرس_جسون_لودس": "persistqueue.serializers.json.loads",
    "بيرسيستكويوي_سيرياليزيرس_كبور_2_حمّل": "persistqueue.serializers.cbor2.load",
    "بيرسيستكويوي_سيرياليزيرس_كبور_2_دومبس": "persistqueue.serializers.cbor2.dumps",
    "بيرسيستكويوي_سيرياليزيرس_كبور_2_فرّغ": "persistqueue.serializers.cbor2.dump",
    "بيرسيستكويوي_سيرياليزيرس_كبور_2_لودس": "persistqueue.serializers.cbor2.loads",
    "بيرسيستكويوي_سيرياليزيرس_مسجباك_حمّل": "persistqueue.serializers.msgpack.load",
    "بيرسيستكويوي_سيرياليزيرس_مسجباك_دومبس": "persistqueue.serializers.msgpack.dumps",
    "بيرسيستكويوي_سيرياليزيرس_مسجباك_فرّغ": "persistqueue.serializers.msgpack.dump",
    "بيرسيستكويوي_سيرياليزيرس_مسجباك_لودس": "persistqueue.serializers.msgpack.loads",
    "بيرسيستكويوي_كويوي_اتوميك_رينام": "persistqueue.queue.atomic_rename",
    "بيرسيستكويوي_كويوي_كويوي": "persistqueue.queue.Queue",
    "بيرسيستكويوي_كويوي_كويوي_اربط": "persistqueue.queue.Queue.join",
    "بيرسيستكويوي_كويوي_كويوي_بوت": "persistqueue.queue.Queue.put",
    "بيرسيستكويوي_كويوي_كويوي_بوت_نويت": "persistqueue.queue.Queue.put_nowait",
    "بيرسيستكويوي_كويوي_كويوي_تاسك_دون": "persistqueue.queue.Queue.task_done",
    "بيرسيستكويوي_كويوي_كويوي_جلب": "persistqueue.queue.Queue.get",
    "بيرسيستكويوي_كويوي_كويوي_جلب_نويت": "persistqueue.queue.Queue.get_nowait",
    "بيرسيستكويوي_كويوي_كويوي_فول": "persistqueue.queue.Queue.full",
    "بيرسيستكويوي_كويوي_كويوي_قسيز": "persistqueue.queue.Queue.qsize",
    "بيرسيستكويوي_كويوي_كويوي_يمبتي": "persistqueue.queue.Queue.empty",
    "بيرسيستكويوي_يكسيبتيونس_فول": "persistqueue.exceptions.Full",
    "بيرسيستكويوي_يكسيبتيونس_يمبتي": "persistqueue.exceptions.Empty",
}

PERSIST_QUEUE_CONSTS = {
    "بيرسيستكويوي_سقلاكويوي_TICK_FOR_WAIT": "persistqueue.sqlackqueue.TICK_FOR_WAIT",
    "بيرسيستكويوي_سقلباس_TICK_FOR_WAIT": "persistqueue.sqlbase.TICK_FOR_WAIT",
}

IMPORT_MODULES = ['persistqueue', 'persistqueue.async_queue', 'persistqueue.async_sqlqueue', 'persistqueue.exceptions', 'persistqueue.pdict', 'persistqueue.priorityqueue', 'persistqueue.queue', 'persistqueue.serializers.async_pickle', 'persistqueue.serializers.cbor2', 'persistqueue.serializers.json', 'persistqueue.serializers.msgpack', 'persistqueue.serializers.pickle', 'persistqueue.sqlackqueue', 'persistqueue.sqlbase', 'persistqueue.sqlqueue']
IMPORT_CHECK = r"(?<![\w.])(?:persistqueue)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERSIST_QUEUE_HELP = [
    "# persist_queue - مكتبة persistqueue للغة APL",
]

_PERSIST_QUEUE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _persist_queue_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERSIST_QUEUE_CONSTS:
        return PERSIST_QUEUE_CONSTS[word]
    if word in PERSIST_QUEUE_FUNCS:
        return PERSIST_QUEUE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERSIST_QUEUE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERSIST_QUEUE_TOKEN.sub(_persist_queue_replace, text)
