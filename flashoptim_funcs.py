"""مولّد تلقائياً — مكتبة flashoptim لـ APL.

مكتبة flashoptim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flashoptim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASHOPTIM_FUNCS = {
    "فلاشوبتيم_وبتيميزيرس_جرادينت_ريليس_هاندل": "flashoptim.optimizers.GradientReleaseHandle",
    "فلاشوبتيم_وبتيميزيرس_جرادينت_ريليس_هاندل_احذف": "flashoptim.optimizers.GradientReleaseHandle.remove",
    "فلاشوبتيم_وبتيميزيرس_ديكوانتيز": "flashoptim.optimizers.dequantize",
    "فلاشوبتيم_وبتيميزيرس_ريكونستروكت_فب_32_بارام": "flashoptim.optimizers.reconstruct_fp32_param",
    "فلاشوبتيم_وبتيميزيرس_فلاش_SGD": "flashoptim.optimizers.FlashSGD",
    "فلاشوبتيم_وبتيميزيرس_فلاش_SGDW": "flashoptim.optimizers.FlashSGDW",
    "فلاشوبتيم_وبتيميزيرس_فلاش_ادام": "flashoptim.optimizers.FlashAdam",
    "فلاشوبتيم_وبتيميزيرس_فلاش_ادام_W": "flashoptim.optimizers.FlashAdamW",
    "فلاشوبتيم_وبتيميزيرس_فلاش_ليون": "flashoptim.optimizers.FlashLion",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير": "flashoptim.optimizers.FlashOptimizer",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_أضف_بارام_جمّع": "flashoptim.optimizers.FlashOptimizer.add_param_group",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_جلب_فب_32_موديل_حالة_قاموس": "flashoptim.optimizers.FlashOptimizer.get_fp32_model_state_dict",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_حالة_قاموس": "flashoptim.optimizers.FlashOptimizer.state_dict",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_حمّل_حالة_قاموس": "flashoptim.optimizers.FlashOptimizer.load_state_dict",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ريكومبوت_بارام_إحصاءات": "flashoptim.optimizers.FlashOptimizer.recompute_param_stats",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_زيرو_جراد": "flashoptim.optimizers.FlashOptimizer.zero_grad",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ستيب": "flashoptim.optimizers.FlashOptimizer.step",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ستيب_بارام": "flashoptim.optimizers.FlashOptimizer.step_param",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ضبط_فب_32_موديل_حالة_قاموس": "flashoptim.optimizers.FlashOptimizer.set_fp32_model_state_dict",
    "فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_كوانتيزيد_حالة_سبيك": "flashoptim.optimizers.FlashOptimizer.quantized_state_spec",
    "فلاشوبتيم_وبتيميزيرس_كاست_موديل": "flashoptim.optimizers.cast_model",
    "فلاشوبتيم_وبتيميزيرس_كوانتيز": "flashoptim.optimizers.quantize",
    "فلاشوبتيم_وبتيميزيرس_كوانتيزيد_تينسور_سبيك": "flashoptim.optimizers.QuantizedTensorSpec",
    "فلاشوبتيم_وبتيميزيرس_كومبوت_يك_بيتس": "flashoptim.optimizers.compute_ecc_bits",
    "فلاشوبتيم_وبتيميزيرس_نوميريكس_خطأ": "flashoptim.optimizers.NumericsError",
    "فلاشوبتيم_وبتيميزيرس_ينابل_جرادينت_ريليس": "flashoptim.optimizers.enable_gradient_release",
}

FLASHOPTIM_CONSTS = {
}

IMPORT_MODULES = ['flashoptim', 'flashoptim.optimizers']
IMPORT_CHECK = r"(?<![\w.])(?:flashoptim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASHOPTIM_HELP = [
    "# flashoptim - مكتبة flashoptim للغة APL",
]

_FLASHOPTIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flashoptim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASHOPTIM_CONSTS:
        return FLASHOPTIM_CONSTS[word]
    if word in FLASHOPTIM_FUNCS:
        return FLASHOPTIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASHOPTIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASHOPTIM_TOKEN.sub(_flashoptim_replace, text)
