"""مولّد تلقائياً — مكتبة cliffcompaction لـ APL.

مكتبة cliffcompaction للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cliffcompaction، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIFFCOMPACTION_FUNCS = {
    "مكتبة_إعداد_إعداد": "cliffcompaction.config.Config",
    "مكتبة_إعداد_إعداد_فروم_ينف": "cliffcompaction.config.Config.from_env",
    "مكتبة_بروكسي_إنشاء_اب": "cliffcompaction.proxy.create_app",
    "مكتبة_بروكسي_سيسيون_يد": "cliffcompaction.proxy.session_id",
    "مكتبة_بروكسي_كود_متيم": "cliffcompaction.proxy.code_mtime",
    "مكتبة_بروكسي_هل_سيد_استدعاء": "cliffcompaction.proxy.is_side_call",
    "مكتبة_بروكسي_هل_كونتيكست_خطأ": "cliffcompaction.proxy.is_context_error",
    "مكتبة_دايمون_إيقاف_سيرفيك": "cliffcompaction.daemon.stop_service",
    "مكتبة_دايمون_افتراضي_بروفيل": "cliffcompaction.daemon.default_profile",
    "مكتبة_دايمون_انتظار_هيلثي": "cliffcompaction.daemon.wait_healthy",
    "مكتبة_دايمون_بدء_سيرفيك": "cliffcompaction.daemon.start_service",
    "مكتبة_دايمون_بروب": "cliffcompaction.daemon.probe",
    "مكتبة_دايمون_بروفيل_هل_ويريد": "cliffcompaction.daemon.profile_is_wired",
    "مكتبة_دايمون_بليست_كونتينت": "cliffcompaction.daemon.plist_content",
    "مكتبة_دايمون_بليست_مسار": "cliffcompaction.daemon.plist_path",
    "مكتبة_دايمون_بورت_ين_وس": "cliffcompaction.daemon.port_in_use",
    "مكتبة_دايمون_ريستارت_سيرفيك": "cliffcompaction.daemon.restart_service",
    "مكتبة_دايمون_سجل_مسار": "cliffcompaction.daemon.log_path",
    "مكتبة_دايمون_سيرف_ارجف": "cliffcompaction.daemon.serve_argv",
    "مكتبة_دايمون_سيرفيك_رونينج": "cliffcompaction.daemon.service_running",
    "مكتبة_دايمون_سيرفيك_ينستاليد": "cliffcompaction.daemon.service_installed",
    "مكتبة_دايمون_سيستيمد_ونيت": "cliffcompaction.daemon.systemd_unit",
    "مكتبة_دايمون_سيستيمد_ونيت_كونتينت": "cliffcompaction.daemon.systemd_unit_content",
    "مكتبة_دايمون_سيستيمد_ونيت_مسار": "cliffcompaction.daemon.systemd_unit_path",
    "مكتبة_دايمون_فاليدات_اسم": "cliffcompaction.daemon.validate_name",
    "مكتبة_دايمون_لابيل": "cliffcompaction.daemon.label",
    "مكتبة_دايمون_ونوير_بروفيل": "cliffcompaction.daemon.unwire_profile",
    "مكتبة_دايمون_وير_بروفيل": "cliffcompaction.daemon.wire_profile",
    "مكتبة_دايمون_ينستاليد_بورت": "cliffcompaction.daemon.installed_port",
    "مكتبة_دايمون_ينستاليد_ناميس": "cliffcompaction.daemon.installed_names",
    "مكتبة_دايمون_ينف_بلوك": "cliffcompaction.daemon.env_block",
    "مكتبة_دياليكتس_أساس_ترونكات": "cliffcompaction.dialects.base.truncate",
    "مكتبة_دياليكتس_أساس_دياليكت": "cliffcompaction.dialects.base.Dialect",
    "مكتبة_دياليكتس_أساس_ستريب_تاسك_نوتيفيكاتيونس": "cliffcompaction.dialects.base.strip_task_notifications",
    "مكتبة_دياليكتس_انثروبيك_ديجيست_ميساج": "cliffcompaction.dialects.anthropic.digest_message",
    "مكتبة_دياليكتس_انثروبيك_سوماريز_ميساج": "cliffcompaction.dialects.anthropic.summarize_message",
    "مكتبة_دياليكتس_انثروبيك_سيسيون_مفتاح": "cliffcompaction.dialects.anthropic.session_key",
    "مكتبة_دياليكتس_انثروبيك_هل_اسيستانت": "cliffcompaction.dialects.anthropic.is_assistant",
    "مكتبة_دياليكتس_انثروبيك_هل_سوماري_ميساج": "cliffcompaction.dialects.anthropic.is_summary_message",
    "مكتبة_دياليكتس_انثروبيك_وسير_ميساج": "cliffcompaction.dialects.anthropic.user_message",
    "مكتبة_دياليكتس_ديتيكت": "cliffcompaction.dialects.detect",
    "مكتبة_دياليكتس_وبيني_تشات_ديجيست_ميساج": "cliffcompaction.dialects.openai_chat.digest_message",
    "مكتبة_دياليكتس_وبيني_تشات_سوماريز_ميساج": "cliffcompaction.dialects.openai_chat.summarize_message",
    "مكتبة_دياليكتس_وبيني_تشات_سيسيون_مفتاح": "cliffcompaction.dialects.openai_chat.session_key",
    "مكتبة_دياليكتس_وبيني_تشات_هل_اسيستانت": "cliffcompaction.dialects.openai_chat.is_assistant",
    "مكتبة_دياليكتس_وبيني_تشات_هل_سوماري_ميساج": "cliffcompaction.dialects.openai_chat.is_summary_message",
    "مكتبة_دياليكتس_وبيني_تشات_وسير_ميساج": "cliffcompaction.dialects.openai_chat.user_message",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_جمّع_تورنس": "cliffcompaction.dialects.openai_responses.group_turns",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_ديجيست_ميساج": "cliffcompaction.dialects.openai_responses.digest_message",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_سوماريز_ميساج": "cliffcompaction.dialects.openai_responses.summarize_message",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_سيسيون_مفتاح": "cliffcompaction.dialects.openai_responses.session_key",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_هل_اسيستانت": "cliffcompaction.dialects.openai_responses.is_assistant",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_هل_سوماري_ميساج": "cliffcompaction.dialects.openai_responses.is_summary_message",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_وسير_ميساج": "cliffcompaction.dialects.openai_responses.user_message",
    "مكتبة_ستور_بريفيكس_ستور": "cliffcompaction.store.PrefixStore",
    "مكتبة_ستور_بريفيكس_ستور_بوت": "cliffcompaction.store.PrefixStore.put",
    "مكتبة_ستور_بريفيكس_ستور_جلب": "cliffcompaction.store.PrefixStore.get",
    "مكتبة_ستور_ينتري": "cliffcompaction.store.Entry",
    "مكتبة_ستور_ينتري_حجم": "cliffcompaction.store.entry_size",
    "مكتبة_كلي_كمد_ديسابل": "cliffcompaction.cli.cmd_disable",
    "مكتبة_كلي_كمد_ريستارت": "cliffcompaction.cli.cmd_restart",
    "مكتبة_كلي_كمد_ستاتوس": "cliffcompaction.cli.cmd_status",
    "مكتبة_كلي_كمد_سيرف": "cliffcompaction.cli.cmd_serve",
    "مكتبة_كلي_كمد_شغّل": "cliffcompaction.cli.cmd_run",
    "مكتبة_كلي_كمد_واتش": "cliffcompaction.cli.cmd_watch",
    "مكتبة_كلي_كمد_ينابل": "cliffcompaction.cli.cmd_enable",
    "مكتبة_كلي_مين": "cliffcompaction.cli.main",
    "مكتبة_كليف_جمّع_تورنس": "cliffcompaction.cliff.group_turns",
    "مكتبة_كليف_كومباكت": "cliffcompaction.cliff.compact",
    "مكتبة_كليف_كومباكت_نتيجة": "cliffcompaction.cliff.CompactResult",
    "مكتبة_هاشينج_ديجيست_بايتات": "cliffcompaction.hashing.digest_bytes",
    "مكتبة_هاشينج_ديجيست_وبج": "cliffcompaction.hashing.digest_obj",
    "مكتبة_هاشينج_سلسلة_هاشيس": "cliffcompaction.hashing.chain_hashes",
    "مكتبة_هاشينج_كانونيكال_جسون": "cliffcompaction.hashing.canonical_json",
    "مكتبة_واتش_اجيفمت": "cliffcompaction.watch.agefmt",
    "مكتبة_واتش_سيسيون": "cliffcompaction.watch.Session",
    "مكتبة_واتش_سيسيون_حدّث": "cliffcompaction.watch.Session.update",
    "مكتبة_واتش_سيسيون_سبارك": "cliffcompaction.watch.Session.spark",
    "مكتبة_واتش_شغّل": "cliffcompaction.watch.run",
    "مكتبة_واتش_شورت_موديل": "cliffcompaction.watch.short_model",
    "مكتبة_واتش_كفمت": "cliffcompaction.watch.kfmt",
    "مكتبة_واتش_واتشير": "cliffcompaction.watch.Watcher",
    "مكتبة_واتش_واتشير_ريندير": "cliffcompaction.watch.Watcher.render",
    "مكتبة_واتش_واتشير_عند_يفينت": "cliffcompaction.watch.Watcher.on_event",
    "مكتبة_واتش_واتشير_فيد_سطر": "cliffcompaction.watch.Watcher.feed_line",
    "مكتبة_واتش_واتشير_ليف_سيسيونس": "cliffcompaction.watch.Watcher.live_sessions",
    "مكتبة_وي_بانير": "cliffcompaction.ui.banner",
    "مكتبة_وي_تيرم": "cliffcompaction.ui.Term",
    "مكتبة_وي_تيرم_اوت": "cliffcompaction.ui.Term.out",
    "مكتبة_وي_تيرم_رول": "cliffcompaction.ui.Term.rule",
    "مكتبة_وي_تيرم_ريفريش": "cliffcompaction.ui.Term.refresh",
    "مكتبة_وي_تيرم_ك": "cliffcompaction.ui.Term.c",
    "مكتبة_يفينتس_س": "cliffcompaction.events.sse",
    "مكتبة_يفينتس_يفينت_هوب": "cliffcompaction.events.EventHub",
    "مكتبة_يفينتس_يفينت_هوب_باكلوج": "cliffcompaction.events.EventHub.backlog",
    "مكتبة_يفينتس_يفينت_هوب_سوبسكريب": "cliffcompaction.events.EventHub.subscribe",
    "مكتبة_يفينتس_يفينت_هوب_ونسوبسكريب": "cliffcompaction.events.EventHub.unsubscribe",
    "مكتبة_يفينتس_يفينت_هوب_يميت": "cliffcompaction.events.EventHub.emit",
    "مكتبة_يماجيس_توكينس_فور_بيلود": "cliffcompaction.images.tokens_for_payload",
    "مكتبة_يماجيس_ديمينسيونس": "cliffcompaction.images.dimensions",
    "مكتبة_يماجيس_يماج_بيلودس": "cliffcompaction.images.image_payloads",
    "مكتبة_ينجين_بيلابل_تشارس": "cliffcompaction.engine.billable_chars",
    "مكتبة_ينجين_ريكويست_كتكس": "cliffcompaction.engine.RequestCtx",
    "مكتبة_ينجين_ريكويست_كتكس_اوتجوينج_بودي": "cliffcompaction.engine.RequestCtx.outgoing_body",
    "مكتبة_ينجين_يستيمات_توكينس": "cliffcompaction.engine.estimate_tokens",
    "مكتبة_ينجين_ينجين": "cliffcompaction.engine.Engine",
    "مكتبة_ينجين_ينجين_بريبار": "cliffcompaction.engine.Engine.prepare",
    "مكتبة_ينجين_ينجين_ريكتيف": "cliffcompaction.engine.Engine.reactive",
}

CLIFFCOMPACTION_CONSTS = {
    "مكتبة_إعداد_افتراضي_انثروبيك_وبستريم": "cliffcompaction.config.DEFAULT_ANTHROPIC_UPSTREAM",
    "مكتبة_إعداد_افتراضي_وبيني_وبستريم": "cliffcompaction.config.DEFAULT_OPENAI_UPSTREAM",
    "مكتبة_بروكسي_MAX_سيسيونس": "cliffcompaction.proxy.MAX_SESSIONS",
    "مكتبة_بروكسي_افتراضي_انثروبيك_وبستريم": "cliffcompaction.proxy.DEFAULT_ANTHROPIC_UPSTREAM",
    "مكتبة_بروكسي_افتراضي_وبيني_وبستريم": "cliffcompaction.proxy.DEFAULT_OPENAI_UPSTREAM",
    "مكتبة_دايمون_LABEL": "cliffcompaction.daemon.LABEL",
    "مكتبة_دايمون_MARK_BEGIN": "cliffcompaction.daemon.MARK_BEGIN",
    "مكتبة_دايمون_MARK_END": "cliffcompaction.daemon.MARK_END",
    "مكتبة_دايمون_سيستيمد_UNIT": "cliffcompaction.daemon.SYSTEMD_UNIT",
    "مكتبة_دياليكتس_أساس_سوماري_هيدير": "cliffcompaction.dialects.base.SUMMARY_HEADER",
    "مكتبة_دياليكتس_انثروبيك_سوماري_هيدير": "cliffcompaction.dialects.anthropic.SUMMARY_HEADER",
    "مكتبة_دياليكتس_وبيني_تشات_سوماري_هيدير": "cliffcompaction.dialects.openai_chat.SUMMARY_HEADER",
    "مكتبة_دياليكتس_وبيني_ريسبونسيس_سوماري_هيدير": "cliffcompaction.dialects.openai_responses.SUMMARY_HEADER",
    "مكتبة_كليف_سوماري_هيدير": "cliffcompaction.cliff.SUMMARY_HEADER",
    "مكتبة_واتش_BARS": "cliffcompaction.watch.BARS",
    "مكتبة_واتش_DROP_AFTER": "cliffcompaction.watch.DROP_AFTER",
    "مكتبة_واتش_FEED": "cliffcompaction.watch.FEED",
    "مكتبة_واتش_IDLE_AFTER": "cliffcompaction.watch.IDLE_AFTER",
    "مكتبة_واتش_MIN_SPAN": "cliffcompaction.watch.MIN_SPAN",
    "مكتبة_واتش_سيريس": "cliffcompaction.watch.SERIES",
    "مكتبة_وي_BRAND": "cliffcompaction.ui.BRAND",
    "مكتبة_وي_DIM": "cliffcompaction.ui.DIM",
    "مكتبة_وي_FAINT": "cliffcompaction.ui.FAINT",
    "مكتبة_وي_IDLE": "cliffcompaction.ui.IDLE",
    "مكتبة_وي_MAX_WIDTH": "cliffcompaction.ui.MAX_WIDTH",
    "مكتبة_وي_RED": "cliffcompaction.ui.RED",
    "مكتبة_وي_TEXT": "cliffcompaction.ui.TEXT",
    "مكتبة_وي_جليفس": "cliffcompaction.ui._GLYPHS",
    "مكتبة_وي_يلو": "cliffcompaction.ui.YELLOW",
    "مكتبة_يفينتس_QUEUE_DEPTH": "cliffcompaction.events.QUEUE_DEPTH",
    "مكتبة_يماجيس_MAX_IMAGE_توكينس": "cliffcompaction.images.MAX_IMAGE_TOKENS",
    "مكتبة_يماجيس_PATCH_PX": "cliffcompaction.images.PATCH_PX",
    "مكتبة_يماجيس_افتراضي_IMAGE_توكينس": "cliffcompaction.images.DEFAULT_IMAGE_TOKENS",
    "مكتبة_يماجيس_هيدير_B64_CHARS": "cliffcompaction.images._HEADER_B64_CHARS",
    "مكتبة_ينجين_سوماري_هيدير": "cliffcompaction.engine.SUMMARY_HEADER",
}

IMPORT_MODULES = ['cliffcompaction', 'cliffcompaction.cli', 'cliffcompaction.cliff', 'cliffcompaction.config', 'cliffcompaction.daemon', 'cliffcompaction.dialects', 'cliffcompaction.dialects.anthropic', 'cliffcompaction.dialects.base', 'cliffcompaction.dialects.openai_chat', 'cliffcompaction.dialects.openai_responses', 'cliffcompaction.engine', 'cliffcompaction.events', 'cliffcompaction.hashing', 'cliffcompaction.images', 'cliffcompaction.proxy', 'cliffcompaction.store', 'cliffcompaction.ui', 'cliffcompaction.watch']
IMPORT_CHECK = r"(?<![\w.])(?:cliffcompaction)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIFFCOMPACTION_HELP = [
    "# cliffcompaction - مكتبة cliffcompaction للغة APL",
]

_CLIFFCOMPACTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cliffcompaction_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIFFCOMPACTION_CONSTS:
        return CLIFFCOMPACTION_CONSTS[word]
    if word in CLIFFCOMPACTION_FUNCS:
        return CLIFFCOMPACTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIFFCOMPACTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIFFCOMPACTION_TOKEN.sub(_cliffcompaction_replace, text)
