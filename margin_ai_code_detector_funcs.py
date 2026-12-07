"""مولّد تلقائياً — مكتبة margin_ai_code_detector لـ APL.

مكتبة ai_code_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_code_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARGIN_AI_CODE_DETECTOR_FUNCS = {
    "ي_كود_ديتيكتور_اجريجات_جودج_شيفت": "ai_code_detector.aggregate.judge_shift",
    "ي_كود_ديتيكتور_اجريجات_ريبو_شيفت": "ai_code_detector.aggregate.repo_shift",
    "ي_كود_ديتيكتور_اجريجات_ريبو_يستيمات": "ai_code_detector.aggregate.repo_estimate",
    "ي_كود_ديتيكتور_اجريجات_سيجمويد": "ai_code_detector.aggregate.sigmoid",
    "ي_كود_ديتيكتور_اجريجات_فاميلي_سكوريس": "ai_code_detector.aggregate.family_scores",
    "ي_كود_ديتيكتور_اجريجات_كونفيدينك_فاكتس": "ai_code_detector.aggregate.ConfidenceFacts",
    "ي_كود_ديتيكتور_اجريجات_كونفيدينك_ليفيل": "ai_code_detector.aggregate.confidence_level",
    "ي_كود_ديتيكتور_اجريجات_لوجيت": "ai_code_detector.aggregate.logit",
    "ي_كود_ديتيكتور_اجريجات_ملف_بروبابيليتي": "ai_code_detector.aggregate.file_probability",
    "ي_كود_ديتيكتور_اجريجات_ملف_لوجيت": "ai_code_detector.aggregate.file_logit",
    "ي_كود_ديتيكتور_اجريجات_ويدين_مدى": "ai_code_detector.aggregate.widen_range",
    "ي_كود_ديتيكتور_اجريجات_يستيمات_مدى": "ai_code_detector.aggregate.estimate_range",
    "ي_كود_ديتيكتور_اجينت_AI_كود_ديتيكتور": "ai_code_detector.agent.AICodeDetector",
    "ي_كود_ديتيكتور_اجينت_AI_كود_ديتيكتور_شغّل": "ai_code_detector.agent.AICodeDetector.run",
    "ي_كود_ديتيكتور_بيبيلين_ديتيكت": "ai_code_detector.pipeline.detect",
    "ي_كود_ديتيكتور_بيبيلين_ديتيكتيون": "ai_code_detector.pipeline.Detection",
    "ي_كود_ديتيكتور_بيبيلين_هل_تيست_مسار": "ai_code_detector.pipeline.is_test_path",
    "ي_كود_ديتيكتور_جودج_سامبلير_عينة_فيليس": "ai_code_detector.judge.sampler.sample_files",
    "ي_كود_ديتيكتور_جودج_لم_جودج_بويلد_سيستيم_برومبت": "ai_code_detector.judge.llm_judge.build_system_prompt",
    "ي_كود_ديتيكتور_جودج_لم_جودج_تشوس_نافذة": "ai_code_detector.judge.llm_judge.choose_window",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج": "ai_code_detector.judge.llm_judge.Judge",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج_انسوير": "ai_code_detector.judge.llm_judge.JudgeAnswer",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج_جودج_ملف": "ai_code_detector.judge.llm_judge.Judge.judge_file",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج_سيتينجس": "ai_code_detector.judge.llm_judge.JudgeSettings",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج_شغّل": "ai_code_detector.judge.llm_judge.Judge.run",
    "ي_كود_ديتيكتور_جودج_لم_جودج_جودج_شغّل_2": "ai_code_detector.judge.llm_judge.JudgeRun",
    "ي_كود_ديتيكتور_جودج_لم_جودج_حمّل_برومبت": "ai_code_detector.judge.llm_judge.load_prompt",
    "ي_كود_ديتيكتور_جودج_لم_جودج_ريسولف_بوينتيرس": "ai_code_detector.judge.llm_judge.resolve_pointers",
    "ي_كود_ديتيكتور_جودج_لم_جودج_سطر_بوينتير": "ai_code_detector.judge.llm_judge.LinePointer",
    "ي_كود_ديتيكتور_جودج_لم_جودج_فلاجيد_أسطر": "ai_code_detector.judge.llm_judge.flagged_lines",
    "ي_كود_ديتيكتور_جودج_لم_جودج_فيرديكت_سوماري": "ai_code_detector.judge.llm_judge.verdict_summary",
    "ي_كود_ديتيكتور_جودج_لم_جودج_نومبيريد": "ai_code_detector.judge.llm_judge.numbered",
    "ي_كود_ديتيكتور_ريبورت_بارس_لوكاتيون": "ai_code_detector.report.parse_location",
    "ي_كود_ديتيكتور_ريبورت_بويلد_يكسيربت": "ai_code_detector.report.build_excerpt",
    "ي_كود_ديتيكتور_ريبورت_بويلد_يكسيربتس": "ai_code_detector.report.build_excerpts",
    "ي_كود_ديتيكتور_ريبورت_كوميت_سوماريس": "ai_code_detector.report.commit_summaries",
    "ي_كود_ديتيكتور_ريبورت_ماركس_فور": "ai_code_detector.report.marks_for",
    "ي_كود_ديتيكتور_ريبورت_ونسكوريد": "ai_code_detector.report.unscored",
    "ي_كود_ديتيكتور_ساورك_بارس_ساورك": "ai_code_detector.source.parse_source",
    "ي_كود_ديتيكتور_ساورك_بيثون_بارس_بيثون": "ai_code_detector.source.python.parse_python",
    "ي_كود_ديتيكتور_ساورك_بيثون_لوكس_ليك_بيثون": "ai_code_detector.source.python.looks_like_python",
    "ي_كود_ديتيكتور_ساورك_جافاسكريبت_بارس_جافاسكريبت": "ai_code_detector.source.javascript.parse_javascript",
    "ي_كود_ديتيكتور_ساورك_جافاسكريبت_لوكس_ليك_جافاسكريبت": "ai_code_detector.source.javascript.looks_like_javascript",
    "ي_كود_ديتيكتور_ساورك_ساورك_ملف": "ai_code_detector.source.SourceFile",
    "ي_كود_ديتيكتور_ساورك_ساورك_ملف_التالي_كود_سطر": "ai_code_detector.source.SourceFile.next_code_line",
    "ي_كود_ديتيكتور_ساورك_فونكتيون": "ai_code_detector.source.Function",
    "ي_كود_ديتيكتور_ساورك_قسّم_كلمات": "ai_code_detector.source.split_words",
    "ي_كود_ديتيكتور_ساورك_كومينت": "ai_code_detector.source.Comment",
    "ي_كود_ديتيكتور_ساورك_هل_سوبورتيد": "ai_code_detector.source.is_supported",
    "ي_كود_ديتيكتور_سيجنالس_أساس_رامب": "ai_code_detector.signals.base.ramp",
    "ي_كود_ديتيكتور_سيجنالس_أساس_ريبو_سيجنال": "ai_code_detector.signals.base.RepoSignal",
    "ي_كود_ديتيكتور_سيجنالس_أساس_ريبو_سيجنال_يفالوات": "ai_code_detector.signals.base.RepoSignal.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_أساس_ريبو_كونتيكست": "ai_code_detector.signals.base.RepoContext",
    "ي_كود_ديتيكتور_سيجنالس_أساس_قيّد_01": "ai_code_detector.signals.base.clamp01",
    "ي_كود_ديتيكتور_سيجنالس_أساس_ملف_سيجنال": "ai_code_detector.signals.base.FileSignal",
    "ي_كود_ديتيكتور_سيجنالس_أساس_ملف_سيجنال_يفالوات": "ai_code_detector.signals.base.FileSignal.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_ريدم_باتيرنس": "ai_code_detector.signals.repo.ReadmePatterns",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_ريدم_باتيرنس_يفالوات": "ai_code_detector.signals.repo.ReadmePatterns.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_كوميت_شاب": "ai_code_detector.signals.repo.CommitShape",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_كوميت_شاب_يفالوات": "ai_code_detector.signals.repo.CommitShape.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_هيستوري_ديبث": "ai_code_detector.signals.repo.HistoryDepth",
    "ي_كود_ديتيكتور_سيجنالس_ريبو_هيستوري_ديبث_يفالوات": "ai_code_detector.signals.repo.HistoryDepth.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ملف_ديد_ور_ديبوج_كود": "ai_code_detector.signals.file.DeadOrDebugCode",
    "ي_كود_ديتيكتور_سيجنالس_ملف_ديد_ور_ديبوج_كود_يفالوات": "ai_code_detector.signals.file.DeadOrDebugCode.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ملف_ريستاتينج_كومينتس": "ai_code_detector.signals.file.RestatingComments",
    "ي_كود_ديتيكتور_سيجنالس_ملف_ريستاتينج_كومينتس_يفالوات": "ai_code_detector.signals.file.RestatingComments.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ملف_كومينت_دينسيتي": "ai_code_detector.signals.file.CommentDensity",
    "ي_كود_ديتيكتور_سيجنالس_ملف_كومينت_دينسيتي_يفالوات": "ai_code_detector.signals.file.CommentDensity.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ملف_نامينج_باتيرنس": "ai_code_detector.signals.file.NamingPatterns",
    "ي_كود_ديتيكتور_سيجنالس_ملف_نامينج_باتيرنس_يفالوات": "ai_code_detector.signals.file.NamingPatterns.evaluate",
    "ي_كود_ديتيكتور_سيجنالس_ملف_يديوسينكراسي": "ai_code_detector.signals.file.Idiosyncrasy",
    "ي_كود_ديتيكتور_سيجنالس_ملف_يديوسينكراسي_يفالوات": "ai_code_detector.signals.file.Idiosyncrasy.evaluate",
    "ي_كود_ديتيكتور_ماركيرس_حمّل_ماركيرس": "ai_code_detector.markers.load_markers",
    "ي_كود_ديتيكتور_ماركيرس_ديتيكت_إعداد_فيليس": "ai_code_detector.markers.detect_config_files",
    "ي_كود_ديتيكتور_ماركيرس_ديتيكت_كوميت_ماركيرس": "ai_code_detector.markers.detect_commit_markers",
    "ي_كود_ديتيكتور_ماركيرس_كوميت_ماركير_تولس": "ai_code_detector.markers.commit_marker_tools",
    "ي_كود_ديتيكتور_ماركيرس_ماركير_ضبط": "ai_code_detector.markers.MarkerSet",
    "ي_كود_ديتيكتور_موديلس_جودج_فيرديكت": "ai_code_detector.models.JudgeVerdict",
    "ي_كود_ديتيكتور_موديلس_ديتيكتور_اوتبوت": "ai_code_detector.models.DetectorOutput",
    "ي_كود_ديتيكتور_موديلس_ديتيكتور_ينبوت": "ai_code_detector.models.DetectorInput",
    "ي_كود_ديتيكتور_موديلس_سيجنال_هيت": "ai_code_detector.models.SignalHit",
    "ي_كود_ديتيكتور_موديلس_كوتيد_يفيدينك": "ai_code_detector.models.QuotedEvidence",
    "ي_كود_ديتيكتور_موديلس_كوميت_سوماري": "ai_code_detector.models.CommitSummary",
    "ي_كود_ديتيكتور_موديلس_ملف_سكور": "ai_code_detector.models.FileScore",
    "ي_كود_ديتيكتور_موديلس_ميتاداتا_ماركير": "ai_code_detector.models.MetadataMarker",
    "ي_كود_ديتيكتور_موديلس_ونسكوريد_ملف": "ai_code_detector.models.UnscoredFile",
    "ي_كود_ديتيكتور_موديلس_يكسيربت": "ai_code_detector.models.Excerpt",
    "ي_كود_ديتيكتور_موديلس_يكسيربت_مارك": "ai_code_detector.models.ExcerptMark",
    "ي_كود_ديتيكتور_موديلس_يكسيربت_هونك": "ai_code_detector.models.ExcerptHunk",
    "ي_كود_ديتيكتور_ميثودولوجي_حمّل_ميثودولوجي": "ai_code_detector.methodology.load_methodology",
    "ي_كود_ديتيكتور_ميثودولوجي_ميثودولوجي": "ai_code_detector.methodology.Methodology",
    "ي_كود_ديتيكتور_ميثودولوجي_ميثودولوجي_ثريشولدس_فور": "ai_code_detector.methodology.Methodology.thresholds_for",
    "ي_كود_ديتيكتور_ميثودولوجي_ميثودولوجي_سيكتيون": "ai_code_detector.methodology.Methodology.section",
    "ي_كود_ديتيكتور_يكسبورتس_اكتب_هتمل_ريبورت": "ai_code_detector.exports.write_html_report",
}

MARGIN_AI_CODE_DETECTOR_CONSTS = {
    "ي_كود_ديتيكتور_اجينت_افتراضي_ماركيرس": "ai_code_detector.agent.DEFAULT_MARKERS",
    "ي_كود_ديتيكتور_اجينت_افتراضي_ميثودولوجي": "ai_code_detector.agent.DEFAULT_METHODOLOGY",
    "ي_كود_ديتيكتور_بيبيلين_FILE_BATCH": "ai_code_detector.pipeline.FILE_BATCH",
    "ي_كود_ديتيكتور_بيبيلين_MAX_كوميتس": "ai_code_detector.pipeline.MAX_COMMITS",
    "ي_كود_ديتيكتور_بيبيلين_كافيت": "ai_code_detector.pipeline.CAVEAT",
    "ي_كود_ديتيكتور_جودج_لم_جودج_CHARS_PER_TOKEN": "ai_code_detector.judge.llm_judge.CHARS_PER_TOKEN",
    "ي_كود_ديتيكتور_جودج_لم_جودج_MAX_NOTES_CHARS": "ai_code_detector.judge.llm_judge.MAX_NOTES_CHARS",
    "ي_كود_ديتيكتور_جودج_لم_جودج_MAX_WHY_CHARS": "ai_code_detector.judge.llm_judge.MAX_WHY_CHARS",
    "ي_كود_ديتيكتور_جودج_لم_جودج_MAX_فيلوريس_IN_A_ROW": "ai_code_detector.judge.llm_judge.MAX_FAILURES_IN_A_ROW",
    "ي_كود_ديتيكتور_جودج_لم_جودج_MAX_يفيدينك_ITEMS": "ai_code_detector.judge.llm_judge.MAX_EVIDENCE_ITEMS",
    "ي_كود_ديتيكتور_جودج_لم_جودج_برومبت_فيرسيون": "ai_code_detector.judge.llm_judge.PROMPT_VERSION",
    "ي_كود_ديتيكتور_جودج_لم_جودج_ستشيما_TEXT": "ai_code_detector.judge.llm_judge.SCHEMA_TEXT",
    "ي_كود_ديتيكتور_ريبورت_MAX_LINES_PER_FILE": "ai_code_detector.report.MAX_LINES_PER_FILE",
    "ي_كود_ديتيكتور_ريبورت_MAX_LINES_TOTAL": "ai_code_detector.report.MAX_LINES_TOTAL",
    "ي_كود_ديتيكتور_ريبورت_MAX_LINE_CHARS": "ai_code_detector.report.MAX_LINE_CHARS",
    "ي_كود_ديتيكتور_ريبورت_MAX_NOTE_CHARS": "ai_code_detector.report.MAX_NOTE_CHARS",
    "ي_كود_ديتيكتور_ريبورت_MAX_سوبجيكت_CHARS": "ai_code_detector.report.MAX_SUBJECT_CHARS",
    "ي_كود_ديتيكتور_ريبورت_MAX_كوميتس_ريبورتيد": "ai_code_detector.report.MAX_COMMITS_REPORTED",
    "ي_كود_ديتيكتور_ريبورت_MAX_ونسكوريد": "ai_code_detector.report.MAX_UNSCORED",
    "ي_كود_ديتيكتور_ريبورت_MAX_يكسيربت_FILES": "ai_code_detector.report.MAX_EXCERPT_FILES",
    "ي_كود_ديتيكتور_ريبورت_MERGE_GAP": "ai_code_detector.report.MERGE_GAP",
    "ي_كود_ديتيكتور_ريبورت_كونتيكست_LINES": "ai_code_detector.report.CONTEXT_LINES",
    "ي_كود_ديتيكتور_ساورك_جافاسكريبت_MAX_ERROR_SHARE": "ai_code_detector.source.javascript.MAX_ERROR_SHARE",
    "ي_كود_ديتيكتور_ماركيرس_افتراضي_ماركيرس": "ai_code_detector.markers.DEFAULT_MARKERS",
    "ي_كود_ديتيكتور_موديلس_MAX_NOTES_CHARS": "ai_code_detector.models.MAX_NOTES_CHARS",
    "ي_كود_ديتيكتور_موديلس_MAX_QUOTE_CHARS": "ai_code_detector.models.MAX_QUOTE_CHARS",
    "ي_كود_ديتيكتور_موديلس_MAX_WHY_CHARS": "ai_code_detector.models.MAX_WHY_CHARS",
    "ي_كود_ديتيكتور_موديلس_MAX_يفيدينك_ITEMS": "ai_code_detector.models.MAX_EVIDENCE_ITEMS",
    "ي_كود_ديتيكتور_ميثودولوجي_افتراضي_ميثودولوجي": "ai_code_detector.methodology.DEFAULT_METHODOLOGY",
}

IMPORT_MODULES = ['ai_code_detector', 'ai_code_detector.agent', 'ai_code_detector.aggregate', 'ai_code_detector.exports', 'ai_code_detector.judge.llm_judge', 'ai_code_detector.judge.sampler', 'ai_code_detector.markers', 'ai_code_detector.methodology', 'ai_code_detector.models', 'ai_code_detector.pipeline', 'ai_code_detector.report', 'ai_code_detector.signals.base', 'ai_code_detector.signals.file', 'ai_code_detector.signals.repo', 'ai_code_detector.source', 'ai_code_detector.source.javascript', 'ai_code_detector.source.python']
IMPORT_CHECK = r"(?<![\w.])(?:ai_code_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARGIN_AI_CODE_DETECTOR_HELP = [
    "# margin_ai_code_detector - مكتبة ai_code_detector للغة APL",
]

_MARGIN_AI_CODE_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _margin_ai_code_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARGIN_AI_CODE_DETECTOR_CONSTS:
        return MARGIN_AI_CODE_DETECTOR_CONSTS[word]
    if word in MARGIN_AI_CODE_DETECTOR_FUNCS:
        return MARGIN_AI_CODE_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARGIN_AI_CODE_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARGIN_AI_CODE_DETECTOR_TOKEN.sub(_margin_ai_code_detector_replace, text)
