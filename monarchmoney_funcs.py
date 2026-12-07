"""مولّد تلقائياً — مكتبة monarchmoney لـ APL.

مكتبة monarchmoney للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية monarchmoney، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONARCHMONEY_FUNCS = {
    "مونارتشموني_مونارتشموني_ريكوير_MFA_استثناء": "monarchmoney.monarchmoney.RequireMFAException",
    "مونارتشموني_مونارتشموني_ريكويست_فيليد_استثناء": "monarchmoney.monarchmoney.RequestFailedException",
    "مونارتشموني_مونارتشموني_لوجين_فيليد_استثناء": "monarchmoney.monarchmoney.LoginFailedException",
    "مونارتشموني_مونارتشموني_مونارتش_موني": "monarchmoney.monarchmoney.MonarchMoney",
    "مونارتشموني_مونارتشموني_مونارتش_موني_إنشاء_ترانساكتيون": "monarchmoney.monarchmoney.MonarchMoney.create_transaction",
    "مونارتشموني_مونارتشموني_مونارتش_موني_إنشاء_ترانساكتيون_تاج": "monarchmoney.monarchmoney.MonarchMoney.create_transaction_tag",
    "مونارتشموني_مونارتشموني_مونارتش_موني_إنشاء_ترانساكتيون_كاتيجوري": "monarchmoney.monarchmoney.MonarchMoney.create_transaction_category",
    "مونارتشموني_مونارتشموني_مونارتش_موني_إنشاء_مانوال_اكاونت": "monarchmoney.monarchmoney.MonarchMoney.create_manual_account",
    "مونارتشموني_مونارتشموني_مونارتش_موني_احذف_اكاونت": "monarchmoney.monarchmoney.MonarchMoney.delete_account",
    "مونارتشموني_مونارتشموني_مونارتش_موني_احذف_ترانساكتيون": "monarchmoney.monarchmoney.MonarchMoney.delete_transaction",
    "مونارتشموني_مونارتشموني_مونارتش_موني_احذف_ترانساكتيون_كاتيجوري": "monarchmoney.monarchmoney.MonarchMoney.delete_transaction_category",
    "مونارتشموني_مونارتشموني_مونارتش_موني_احذف_ترانساكتيون_كاتيجوريس": "monarchmoney.monarchmoney.MonarchMoney.delete_transaction_categories",
    "مونارتشموني_مونارتشموني_مونارتش_موني_احذف_سيسيون": "monarchmoney.monarchmoney.MonarchMoney.delete_session",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جقل_استدعاء": "monarchmoney.monarchmoney.MonarchMoney.gql_call",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اجريجات_سنابشوتس": "monarchmoney.monarchmoney.MonarchMoney.get_aggregate_snapshots",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اكاونت_سنابشوتس_حسب_نوع": "monarchmoney.monarchmoney.MonarchMoney.get_account_snapshots_by_type",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اكاونت_نوع_خيارات": "monarchmoney.monarchmoney.MonarchMoney.get_account_type_options",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اكاونت_هولدينجس": "monarchmoney.monarchmoney.MonarchMoney.get_account_holdings",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اكاونت_هيستوري": "monarchmoney.monarchmoney.MonarchMoney.get_account_history",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_اكاونتس": "monarchmoney.monarchmoney.MonarchMoney.get_accounts",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_بودجيتس": "monarchmoney.monarchmoney.MonarchMoney.get_budgets",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيون_تاجس": "monarchmoney.monarchmoney.MonarchMoney.get_transaction_tags",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيون_ديتيلس": "monarchmoney.monarchmoney.MonarchMoney.get_transaction_details",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيون_سبليتس": "monarchmoney.monarchmoney.MonarchMoney.get_transaction_splits",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيون_كاتيجوري_جراوبس": "monarchmoney.monarchmoney.MonarchMoney.get_transaction_category_groups",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيون_كاتيجوريس": "monarchmoney.monarchmoney.MonarchMoney.get_transaction_categories",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيونس": "monarchmoney.monarchmoney.MonarchMoney.get_transactions",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ترانساكتيونس_سوماري": "monarchmoney.monarchmoney.MonarchMoney.get_transactions_summary",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ريسينت_اكاونت_بالانسيس": "monarchmoney.monarchmoney.MonarchMoney.get_recent_account_balances",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ريكورينج_ترانساكتيونس": "monarchmoney.monarchmoney.MonarchMoney.get_recurring_transactions",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_سوبسكريبتيون_ديتيلس": "monarchmoney.monarchmoney.MonarchMoney.get_subscription_details",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_كاشفلو": "monarchmoney.monarchmoney.MonarchMoney.get_cashflow",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_كاشفلو_سوماري": "monarchmoney.monarchmoney.MonarchMoney.get_cashflow_summary",
    "مونارتشموني_مونارتشموني_مونارتش_موني_جلب_ينستيتوتيونس": "monarchmoney.monarchmoney.MonarchMoney.get_institutions",
    "مونارتشموني_مونارتشموني_مونارتش_موني_حدّث_اكاونت": "monarchmoney.monarchmoney.MonarchMoney.update_account",
    "مونارتشموني_مونارتشموني_مونارتش_موني_حدّث_ترانساكتيون": "monarchmoney.monarchmoney.MonarchMoney.update_transaction",
    "مونارتشموني_مونارتشموني_مونارتش_موني_حدّث_ترانساكتيون_سبليتس": "monarchmoney.monarchmoney.MonarchMoney.update_transaction_splits",
    "مونارتشموني_مونارتشموني_مونارتش_موني_حمّل_سيسيون": "monarchmoney.monarchmoney.MonarchMoney.load_session",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ريكويست_اكاونتس_ريفريش": "monarchmoney.monarchmoney.MonarchMoney.request_accounts_refresh",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ريكويست_اكاونتس_ريفريش_اند_انتظار": "monarchmoney.monarchmoney.MonarchMoney.request_accounts_refresh_and_wait",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ساف_سيسيون": "monarchmoney.monarchmoney.MonarchMoney.save_session",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ضبط_بودجيت_اماونت": "monarchmoney.monarchmoney.MonarchMoney.set_budget_amount",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ضبط_ترانساكتيون_تاجس": "monarchmoney.monarchmoney.MonarchMoney.set_transaction_tags",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ضبط_توكين": "monarchmoney.monarchmoney.MonarchMoney.set_token",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ضبط_مهلة": "monarchmoney.monarchmoney.MonarchMoney.set_timeout",
    "مونارتشموني_مونارتشموني_مونارتش_موني_لوجين": "monarchmoney.monarchmoney.MonarchMoney.login",
    "مونارتشموني_مونارتشموني_مونارتش_موني_مولتي_عامل_اوثينتيكات": "monarchmoney.monarchmoney.MonarchMoney.multi_factor_authenticate",
    "مونارتشموني_مونارتشموني_مونارتش_موني_هل_اكاونتس_ريفريش_كومبليت": "monarchmoney.monarchmoney.MonarchMoney.is_accounts_refresh_complete",
    "مونارتشموني_مونارتشموني_مونارتش_موني_وبلود_اكاونت_بالانك_هيستوري": "monarchmoney.monarchmoney.MonarchMoney.upload_account_balance_history",
    "مونارتشموني_مونارتشموني_مونارتش_موني_ينتيراكتيف_لوجين": "monarchmoney.monarchmoney.MonarchMoney.interactive_login",
    "مونارتشموني_مونارتشموني_مونارتش_موني_يندبوينتس": "monarchmoney.monarchmoney.MonarchMoneyEndpoints",
    "مونارتشموني_مونارتشموني_مونارتش_موني_يندبوينتس_جلب_اكاونت_بالانك_هيستوري_وبلود_يندبوينت": "monarchmoney.monarchmoney.MonarchMoneyEndpoints.getAccountBalanceHistoryUploadEndpoint",
    "مونارتشموني_مونارتشموني_مونارتش_موني_يندبوينتس_جلب_جراف_QL": "monarchmoney.monarchmoney.MonarchMoneyEndpoints.getGraphQL",
    "مونارتشموني_مونارتشموني_مونارتش_موني_يندبوينتس_جلب_لوجين_يندبوينت": "monarchmoney.monarchmoney.MonarchMoneyEndpoints.getLoginEndpoint",
}

MONARCHMONEY_CONSTS = {
    "مونارتشموني_مونارتشموني_AUTH_هيدير_KEY": "monarchmoney.monarchmoney.AUTH_HEADER_KEY",
    "مونارتشموني_مونارتشموني_CSRF_KEY": "monarchmoney.monarchmoney.CSRF_KEY",
    "مونارتشموني_مونارتشموني_افتراضي_ريكورد_LIMIT": "monarchmoney.monarchmoney.DEFAULT_RECORD_LIMIT",
    "مونارتشموني_مونارتشموني_سيسيون_DIR": "monarchmoney.monarchmoney.SESSION_DIR",
    "مونارتشموني_مونارتشموني_سيسيون_FILE": "monarchmoney.monarchmoney.SESSION_FILE",
    "مونارتشموني_مونارتشموني_مونارتش_موني_يندبوينتس_BASE_URL": "monarchmoney.monarchmoney.MonarchMoneyEndpoints.BASE_URL",
    "مونارتشموني_مونارتشموني_يرورس_KEY": "monarchmoney.monarchmoney.ERRORS_KEY",
}

IMPORT_MODULES = ['monarchmoney', 'monarchmoney.monarchmoney']
IMPORT_CHECK = r"(?<![\w.])(?:monarchmoney)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONARCHMONEY_HELP = [
    "# monarchmoney - مكتبة monarchmoney للغة APL",
]

_MONARCHMONEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _monarchmoney_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONARCHMONEY_CONSTS:
        return MONARCHMONEY_CONSTS[word]
    if word in MONARCHMONEY_FUNCS:
        return MONARCHMONEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONARCHMONEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONARCHMONEY_TOKEN.sub(_monarchmoney_replace, text)
