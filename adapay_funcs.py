"""مولّد تلقائياً — مكتبة adapay لـ APL.

مكتبة adapay للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adapay، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPAY_FUNCS = {
    "ادابي_ادابي_تولس_ادابي_تولس": "adapay.adapay_tools.AdapayTools",
    "ادابي_ادابي_تولس_ادابي_تولس_اتحاد_وسير_يد": "adapay.adapay_tools.AdapayTools.union_user_id",
    "ادابي_ادابي_تولس_ادابي_تولس_دونلود_بيل": "adapay.adapay_tools.AdapayTools.download_bill",
    "ادابي_ادابي_تولس_ادابي_تولس_فيريفي_سيجن": "adapay.adapay_tools.AdapayTools.verify_sign",
    "ادابي_اكاونت_اكاونت": "adapay.account.Account",
    "ادابي_اكاونت_اكاونت_بيمينت": "adapay.account.Account.payment",
    "ادابي_بيمينت_اعكس_بيمينت_اعكس": "adapay.payment_reverse.PaymentReverse",
    "ادابي_بيمينت_اعكس_بيمينت_اعكس_إنشاء": "adapay.payment_reverse.PaymentReverse.create",
    "ادابي_بيمينت_اعكس_بيمينت_اعكس_قائمة": "adapay.payment_reverse.PaymentReverse.list",
    "ادابي_بيمينت_اعكس_بيمينت_اعكس_كويري": "adapay.payment_reverse.PaymentReverse.query",
    "ادابي_بيمينت_بيمينت": "adapay.payment.Payment",
    "ادابي_بيمينت_بيمينت_أغلق": "adapay.payment.Payment.close",
    "ادابي_بيمينت_بيمينت_إنشاء": "adapay.payment.Payment.create",
    "ادابي_بيمينت_بيمينت_قائمة": "adapay.payment.Payment.list",
    "ادابي_بيمينت_بيمينت_كويري": "adapay.payment.Payment.query",
    "ادابي_بيمينت_كونفريم_بيمينت_كونفريم": "adapay.payment_confrim.PaymentConfrim",
    "ادابي_بيمينت_كونفريم_بيمينت_كونفريم_إنشاء": "adapay.payment_confrim.PaymentConfrim.create",
    "ادابي_بيمينت_كونفريم_بيمينت_كونفريم_قائمة": "adapay.payment_confrim.PaymentConfrim.list",
    "ادابي_بيمينت_كونفريم_بيمينت_كونفريم_كويري": "adapay.payment_confrim.PaymentConfrim.query",
    "ادابي_ترانسفير_ترانسفير": "adapay.transfer.Transfer",
    "ادابي_ترانسفير_ترانسفير_إنشاء": "adapay.transfer.Transfer.create",
    "ادابي_ترانسفير_ترانسفير_قائمة": "adapay.transfer.Transfer.list",
    "ادابي_تشيكاوت_تشيكاوت": "adapay.checkout.Checkout",
    "ادابي_تشيكاوت_تشيكاوت_إنشاء": "adapay.checkout.Checkout.create",
    "ادابي_تشيكاوت_تشيكاوت_قائمة": "adapay.checkout.Checkout.list",
    "ادابي_دراوكاش_دراوكاش": "adapay.drawcash.Drawcash",
    "ادابي_دراوكاش_دراوكاش_إنشاء": "adapay.drawcash.Drawcash.create",
    "ادابي_دراوكاش_دراوكاش_كويري": "adapay.drawcash.Drawcash.query",
    "ادابي_ريفوند_ريفوند": "adapay.refund.Refund",
    "ادابي_ريفوند_ريفوند_إنشاء": "adapay.refund.Refund.create",
    "ادابي_ريفوند_ريفوند_كويري": "adapay.refund.Refund.query",
    "ادابي_ريكويست_تولس_ريكويست_بوست": "adapay.request_tools.request_post",
    "ادابي_ريكويست_تولس_ريكويست_جلب": "adapay.request_tools.request_get",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت": "adapay.settle_account.SettleAccount",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_إنشاء": "adapay.settle_account.SettleAccount.create",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_إنشاء_كوميسيونس_سيتل": "adapay.settle_account.SettleAccount.create_commissions_settle",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_احذف": "adapay.settle_account.SettleAccount.delete",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_حدّث": "adapay.settle_account.SettleAccount.update",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_قائمة_كوميسيونس_سيتل": "adapay.settle_account.SettleAccount.list_commissions_settle",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_كويري": "adapay.settle_account.SettleAccount.query",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_كويري_بالانك": "adapay.settle_account.SettleAccount.query_balance",
    "ادابي_سيتل_اكاونت_سيتل_اكاونت_كويري_ديتيلس": "adapay.settle_account.SettleAccount.query_details",
    "ادابي_فاست_بي_فاست_بي": "adapay.fast_pay.FastPay",
    "ادابي_فاست_بي_فاست_بي_سمس_كود": "adapay.fast_pay.FastPay.sms_code",
    "ادابي_فاست_بي_فاست_بي_كارد_بيند": "adapay.fast_pay.FastPay.card_bind",
    "ادابي_فاست_بي_فاست_بي_كارد_بيند_قائمة": "adapay.fast_pay.FastPay.card_bind_list",
    "ادابي_فاست_بي_فاست_بي_كارد_بيند_كونفيرم": "adapay.fast_pay.FastPay.card_bind_confirm",
    "ادابي_فاست_بي_فاست_بي_كونفيرم": "adapay.fast_pay.FastPay.confirm",
    "ادابي_فريز_اكاونت_فريز_اكاونت": "adapay.freeze_account.FreezeAccount",
    "ادابي_فريز_اكاونت_فريز_اكاونت_إنشاء": "adapay.freeze_account.FreezeAccount.create",
    "ادابي_فريز_اكاونت_فريز_اكاونت_قائمة": "adapay.freeze_account.FreezeAccount.list",
    "ادابي_كورب_ميمبير_كورب_ميمبير": "adapay.corp_member.CorpMember",
    "ادابي_كورب_ميمبير_كورب_ميمبير_إنشاء": "adapay.corp_member.CorpMember.create",
    "ادابي_كورب_ميمبير_كورب_ميمبير_كويري": "adapay.corp_member.CorpMember.query",
    "ادابي_كومون_ادابي_كومون": "adapay.common.AdapayCommon",
    "ادابي_كومون_ادابي_كومون_ريكويست_ادابي": "adapay.common.AdapayCommon.requestAdapay",
    "ادابي_كومون_ادابي_كومون_ريكويست_ادابي_ويتس": "adapay.common.AdapayCommon.requestAdapayUits",
    "ادابي_كومون_ادابي_كومون_كويري_ادابي": "adapay.common.AdapayCommon.queryAdapay",
    "ادابي_كومون_ادابي_كومون_كويري_ادابي_ويتس": "adapay.common.AdapayCommon.queryAdapayUits",
    "ادابي_ميمبير_ميمبير": "adapay.member.Member",
    "ادابي_ميمبير_ميمبير_إنشاء": "adapay.member.Member.create",
    "ادابي_ميمبير_ميمبير_حدّث": "adapay.member.Member.update",
    "ادابي_ميمبير_ميمبير_قائمة": "adapay.member.Member.list",
    "ادابي_ميمبير_ميمبير_كويري": "adapay.member.Member.query",
    "ادابي_واليت_واليت": "adapay.wallet.Wallet",
    "ادابي_واليت_واليت_لوجين": "adapay.wallet.Wallet.login",
    "ادابي_ون_فريز_اكاونت_ون_فريز_اكاونت": "adapay.un_freeze_account.UnFreezeAccount",
    "ادابي_ون_فريز_اكاونت_ون_فريز_اكاونت_إنشاء": "adapay.un_freeze_account.UnFreezeAccount.create",
    "ادابي_ون_فريز_اكاونت_ون_فريز_اكاونت_قائمة": "adapay.un_freeze_account.UnFreezeAccount.list",
    "ادابي_ينيت_سجل": "adapay.init_log",
}

ADAPAY_CONSTS = {
}

IMPORT_MODULES = ['adapay', 'adapay.account', 'adapay.adapay_tools', 'adapay.checkout', 'adapay.common', 'adapay.corp_member', 'adapay.drawcash', 'adapay.fast_pay', 'adapay.freeze_account', 'adapay.member', 'adapay.payment', 'adapay.payment_confrim', 'adapay.payment_reverse', 'adapay.refund', 'adapay.request_tools', 'adapay.settle_account', 'adapay.transfer', 'adapay.un_freeze_account', 'adapay.wallet']
IMPORT_CHECK = r"(?<![\w.])(?:adapay)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPAY_HELP = [
    "# adapay - مكتبة adapay للغة APL",
]

_ADAPAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adapay_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPAY_CONSTS:
        return ADAPAY_CONSTS[word]
    if word in ADAPAY_FUNCS:
        return ADAPAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPAY_TOKEN.sub(_adapay_replace, text)
