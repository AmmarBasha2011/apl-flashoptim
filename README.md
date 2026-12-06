# مكتبة flashoptim للغة APL

مكتبة flashoptim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flashoptim`.

## التثبيت

```
عمار مكتبة تحميل flashoptim
```

أو من داخل مشروعك:

```apl
استورد flashoptim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flashoptim`، فلازم تكون متسطبة:

```
pip install flashoptim
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاشوبتيم_وبتيميزيرس_جرادينت_ريليس_هاندل` | `flashoptim.optimizers.GradientReleaseHandle` | دالة |
| `فلاشوبتيم_وبتيميزيرس_جرادينت_ريليس_هاندل_احذف` | `flashoptim.optimizers.GradientReleaseHandle.remove` | دالة |
| `فلاشوبتيم_وبتيميزيرس_ديكوانتيز` | `flashoptim.optimizers.dequantize` | دالة |
| `فلاشوبتيم_وبتيميزيرس_ريكونستروكت_فب_32_بارام` | `flashoptim.optimizers.reconstruct_fp32_param` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_SGD` | `flashoptim.optimizers.FlashSGD` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_SGDW` | `flashoptim.optimizers.FlashSGDW` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_ادام` | `flashoptim.optimizers.FlashAdam` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_ادام_W` | `flashoptim.optimizers.FlashAdamW` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_ليون` | `flashoptim.optimizers.FlashLion` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير` | `flashoptim.optimizers.FlashOptimizer` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_أضف_بارام_جمّع` | `flashoptim.optimizers.FlashOptimizer.add_param_group` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_جلب_فب_32_موديل_حالة_قاموس` | `flashoptim.optimizers.FlashOptimizer.get_fp32_model_state_dict` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_حالة_قاموس` | `flashoptim.optimizers.FlashOptimizer.state_dict` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_حمّل_حالة_قاموس` | `flashoptim.optimizers.FlashOptimizer.load_state_dict` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ريكومبوت_بارام_إحصاءات` | `flashoptim.optimizers.FlashOptimizer.recompute_param_stats` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_زيرو_جراد` | `flashoptim.optimizers.FlashOptimizer.zero_grad` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ستيب` | `flashoptim.optimizers.FlashOptimizer.step` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ستيب_بارام` | `flashoptim.optimizers.FlashOptimizer.step_param` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_ضبط_فب_32_موديل_حالة_قاموس` | `flashoptim.optimizers.FlashOptimizer.set_fp32_model_state_dict` | دالة |
| `فلاشوبتيم_وبتيميزيرس_فلاش_وبتيميزير_كوانتيزيد_حالة_سبيك` | `flashoptim.optimizers.FlashOptimizer.quantized_state_spec` | دالة |
| `فلاشوبتيم_وبتيميزيرس_كاست_موديل` | `flashoptim.optimizers.cast_model` | دالة |
| `فلاشوبتيم_وبتيميزيرس_كوانتيز` | `flashoptim.optimizers.quantize` | دالة |
| `فلاشوبتيم_وبتيميزيرس_كوانتيزيد_تينسور_سبيك` | `flashoptim.optimizers.QuantizedTensorSpec` | دالة |
| `فلاشوبتيم_وبتيميزيرس_كومبوت_يك_بيتس` | `flashoptim.optimizers.compute_ecc_bits` | دالة |
| `فلاشوبتيم_وبتيميزيرس_نوميريكس_خطأ` | `flashoptim.optimizers.NumericsError` | دالة |
| `فلاشوبتيم_وبتيميزيرس_ينابل_جرادينت_ريليس` | `flashoptim.optimizers.enable_gradient_release` | دالة |
