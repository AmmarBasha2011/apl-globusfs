"""مولّد تلقائياً — مكتبة globusfs لـ APL.

مكتبة globusfs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية globusfs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLOBUSFS_FUNCS = {
    "جلوبوسفس_ترانسفير_ترانسفير_ميتاداتا": "globusfs.transfer.TransferMetadata",
    "جلوبوسفس_ترانسفير_ترانسفير_ميتاداتا_فروم_اوثوريزير": "globusfs.transfer.TransferMetadata.from_authorizer",
    "جلوبوسفس_ترانسفير_ترانسفير_ميتاداتا_لس": "globusfs.transfer.TransferMetadata.ls",
    "جلوبوسفس_ترانسفير_ترانسفير_ميتاداتا_معلومات": "globusfs.transfer.TransferMetadata.info",
    "جلوبوسفس_ترانسفير_ترانسفير_ميتاداتا_هتبس_ورل": "globusfs.transfer.TransferMetadata.https_url",
    "جلوبوسفس_كريدينتيالس_اب_كريدينتيالس": "globusfs.credentials.AppCredentials",
    "جلوبوسفس_كريدينتيالس_اب_كريدينتيالس_توكين_فور": "globusfs.credentials.AppCredentials.token_for",
    "جلوبوسفس_كريدينتيالس_انونيماوس_كريدينتيالس": "globusfs.credentials.AnonymousCredentials",
    "جلوبوسفس_كريدينتيالس_انونيماوس_كريدينتيالس_توكين_فور": "globusfs.credentials.AnonymousCredentials.token_for",
    "جلوبوسفس_كريدينتيالس_جلوبوس_كريدينتيالس": "globusfs.credentials.GlobusCredentials",
    "جلوبوسفس_كريدينتيالس_جلوبوس_كريدينتيالس_توكين_فور": "globusfs.credentials.GlobusCredentials.token_for",
    "جلوبوسفس_كريدينتيالس_ستاتيك_توكين": "globusfs.credentials.StaticToken",
    "جلوبوسفس_كريدينتيالس_ستاتيك_توكين_توكين_فور": "globusfs.credentials.StaticToken.token_for",
    "جلوبوسفس_كريدينتيالس_كالابل_توكين": "globusfs.credentials.CallableToken",
    "جلوبوسفس_كريدينتيالس_كالابل_توكين_توكين_فور": "globusfs.credentials.CallableToken.token_for",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم": "globusfs.core.GlobusFileSystem",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_جد": "globusfs.core.GlobusFileSystem.find",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_جلوب": "globusfs.core.GlobusFileSystem.glob",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_قسّم_مسار": "globusfs.core.GlobusFileSystem.split_path",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_لس": "globusfs.core.GlobusFileSystem.ls",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_معلومات": "globusfs.core.GlobusFileSystem.info",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_يسدير": "globusfs.core.GlobusFileSystem.isdir",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_يسفيل": "globusfs.core.GlobusFileSystem.isfile",
    "جلوبوسفس_كور_جلوبوس_ملف_سيستيم_يكسيستس": "globusfs.core.GlobusFileSystem.exists",
    "جلوبوسفس_يرورس_ترانسينت_باكيند_خطأ": "globusfs.errors.TransientBackendError",
    "جلوبوسفس_يرورس_جلوبوس_FS_خطأ": "globusfs.errors.GlobusFSError",
    "جلوبوسفس_يرورس_هل_ترانسينت_بودي": "globusfs.errors.is_transient_body",
}

GLOBUSFS_CONSTS = {
    "جلوبوسفس_كور_افتراضي_باكوف": "globusfs.core.DEFAULT_BACKOFF",
    "جلوبوسفس_كور_افتراضي_ريتريس": "globusfs.core.DEFAULT_RETRIES",
}

IMPORT_MODULES = ['globusfs', 'globusfs.core', 'globusfs.credentials', 'globusfs.errors', 'globusfs.login', 'globusfs.transfer']
IMPORT_CHECK = r"(?<![\w.])(?:globusfs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLOBUSFS_HELP = [
    "# globusfs - مكتبة globusfs للغة APL",
]

_GLOBUSFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _globusfs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLOBUSFS_CONSTS:
        return GLOBUSFS_CONSTS[word]
    if word in GLOBUSFS_FUNCS:
        return GLOBUSFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLOBUSFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLOBUSFS_TOKEN.sub(_globusfs_replace, text)
