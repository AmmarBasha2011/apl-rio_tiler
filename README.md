# مكتبة rio_tiler للغة APL

مكتبة rio_tiler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rio_tiler`.

## التثبيت

```
عمار مكتبة تحميل rio_tiler
```

أو من داخل مشروعك:

```apl
استورد rio_tiler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rio_tiler`، فلازم تكون متسطبة:

```
pip install rio-tiler
```

## الكلمات اللي بتضيفها

**247 عنصراً عربياً** (الدوال: 240، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريو_تيلير_أنواع_اسيت_معلومات` | `rio_tiler.types.AssetInfo` | دالة |
| `ريو_تيلير_أنواع_اسيت_ويث_خيارات` | `rio_tiler.types.AssetWithOptions` | دالة |
| `ريو_تيلير_بروفيليس_JPEG_بروفيل` | `rio_tiler.profiles.JPEGProfile` | دالة |
| `ريو_تيلير_بروفيليس_PNG_بروفيل` | `rio_tiler.profiles.PNGProfile` | دالة |
| `ريو_تيلير_بروفيليس_WEBP_بروفيل` | `rio_tiler.profiles.WEBPProfile` | دالة |
| `ريو_تيلير_بروفيليس_بنجراو_بروفيل` | `rio_tiler.profiles.PNGRAWProfile` | دالة |
| `ريو_تيلير_بروفيليس_يماجيس_بروفيليس` | `rio_tiler.profiles.ImagesProfiles` | دالة |
| `ريو_تيلير_بروفيليس_يماجيس_بروفيليس_جلب` | `rio_tiler.profiles.ImagesProfiles.get` | دالة |
| `ريو_تيلير_تاسكس_إنشاء_تاسكس` | `rio_tiler.tasks.create_tasks` | دالة |
| `ريو_تيلير_تاسكس_اسينك_مولتي_اريس` | `rio_tiler.tasks.async_multi_arrays` | دالة |
| `ريو_تيلير_تاسكس_اسينك_مولتي_بوينتس` | `rio_tiler.tasks.async_multi_points` | دالة |
| `ريو_تيلير_تاسكس_اسينك_مولتي_قيم_قائمة` | `rio_tiler.tasks.async_multi_values_list` | دالة |
| `ريو_تيلير_تاسكس_صفّي_تاسكس` | `rio_tiler.tasks.filter_tasks` | دالة |
| `ريو_تيلير_تاسكس_مولتي_اريس` | `rio_tiler.tasks.multi_arrays` | دالة |
| `ريو_تيلير_تاسكس_مولتي_بوينتس` | `rio_tiler.tasks.multi_points` | دالة |
| `ريو_تيلير_تاسكس_مولتي_قيم` | `rio_tiler.tasks.multi_values` | دالة |
| `ريو_تيلير_تاسكس_مولتي_قيم_قائمة` | `rio_tiler.tasks.multi_values_list` | دالة |
| `ريو_تيلير_ريدير_اقرأ` | `rio_tiler.reader.read` | دالة |
| `ريو_تيلير_ريدير_بوينت` | `rio_tiler.reader.point` | دالة |
| `ريو_تيلير_ريدير_جزء` | `rio_tiler.reader.part` | دالة |
| `ريو_تيلير_ريدير_خيارات` | `rio_tiler.reader.Options` | دالة |
| `ريو_تيلير_كولورماب_ابلي_ديسكريت_كماب` | `rio_tiler.colormap.apply_discrete_cmap` | دالة |
| `ريو_تيلير_كولورماب_ابلي_كماب` | `rio_tiler.colormap.apply_cmap` | دالة |
| `ريو_تيلير_كولورماب_ابلي_ينتيرفالس_كماب` | `rio_tiler.colormap.apply_intervals_cmap` | دالة |
| `ريو_تيلير_كولورماب_بارس_كولور` | `rio_tiler.colormap.parse_color` | دالة |
| `ريو_تيلير_كولورماب_كولور_مابس` | `rio_tiler.colormap.ColorMaps` | دالة |
| `ريو_تيلير_كولورماب_كولور_مابس_جلب` | `rio_tiler.colormap.ColorMaps.get` | دالة |
| `ريو_تيلير_كولورماب_كولور_مابس_ريجيستير` | `rio_tiler.colormap.ColorMaps.register` | دالة |
| `ريو_تيلير_كولورماب_كولور_مابس_قائمة` | `rio_tiler.colormap.ColorMaps.list` | دالة |
| `ريو_تيلير_كولورماب_ماك_لوت` | `rio_tiler.colormap.make_lut` | دالة |
| `ريو_تيلير_موديلس_إلى_كوردسبوكس` | `rio_tiler.models.to_coordsbbox` | دالة |
| `ريو_تيلير_موديلس_إلى_ماسكيد` | `rio_tiler.models.to_masked` | دالة |
| `ريو_تيلير_موديلس_باند_إحصاءات` | `rio_tiler.models.BandStatistics` | دالة |
| `ريو_تيلير_موديلس_باوندس` | `rio_tiler.models.Bounds` | دالة |
| `ريو_تيلير_موديلس_بوينت_بيانات` | `rio_tiler.models.PointData` | دالة |
| `ريو_تيلير_موديلس_بوينت_بيانات_إنشاء_فروم_قائمة` | `rio_tiler.models.PointData.create_from_list` | دالة |
| `ريو_تيلير_موديلس_بوينت_بيانات_ابلي_يكسبريسيون` | `rio_tiler.models.PointData.apply_expression` | دالة |
| `ريو_تيلير_موديلس_ريسكال_يماج` | `rio_tiler.models.rescale_image` | دالة |
| `ريو_تيلير_موديلس_ماسكيد_اند_3_د` | `rio_tiler.models.masked_and_3d` | دالة |
| `ريو_تيلير_موديلس_معلومات` | `rio_tiler.models.Info` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات` | `rio_tiler.models.ImageData` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_إحصاءات` | `rio_tiler.models.ImageData.statistics` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_إلى_راستير` | `rio_tiler.models.ImageData.to_raster` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_إنشاء_فروم_قائمة` | `rio_tiler.models.ImageData.create_from_list` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ابلي_كولور_فورمولا` | `rio_tiler.models.ImageData.apply_color_formula` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ابلي_كولورماب` | `rio_tiler.models.ImageData.apply_colormap` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ابلي_يكسبريسيون` | `rio_tiler.models.ImageData.apply_expression` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_بوست_بروسيس` | `rio_tiler.models.ImageData.post_process` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_بيانات_اس_يماج` | `rio_tiler.models.ImageData.data_as_image` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_جلب_كوفيراج_اري` | `rio_tiler.models.ImageData.get_coverage_array` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ريبروجيكت` | `rio_tiler.models.ImageData.reproject` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ريسكال` | `rio_tiler.models.ImageData.rescale` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ريسيز` | `rio_tiler.models.ImageData.resize` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_ريندير` | `rio_tiler.models.ImageData.render` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_فروم_بايتات` | `rio_tiler.models.ImageData.from_bytes` | دالة |
| `ريو_تيلير_موديلس_يماج_بيانات_كليب` | `rio_tiler.models.ImageData.clip` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند` | `rio_tiler.mosaic.backend.BaseBackend` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_إحصاءات` | `rio_tiler.mosaic.backend.BaseBackend.statistics` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_اسيت_اسم` | `rio_tiler.mosaic.backend.BaseBackend.asset_name` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_اسيتس_فور_بوكس` | `rio_tiler.mosaic.backend.BaseBackend.assets_for_bbox` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_اسيتس_فور_بوينت` | `rio_tiler.mosaic.backend.BaseBackend.assets_for_point` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_اسيتس_فور_تيل` | `rio_tiler.mosaic.backend.BaseBackend.assets_for_tile` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_بريفيو` | `rio_tiler.mosaic.backend.BaseBackend.preview` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_بوينت` | `rio_tiler.mosaic.backend.BaseBackend.point` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_تيل` | `rio_tiler.mosaic.backend.BaseBackend.tile` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_جزء` | `rio_tiler.mosaic.backend.BaseBackend.part` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_فيتور` | `rio_tiler.mosaic.backend.BaseBackend.feature` | دالة |
| `ريو_تيلير_موسيك_باكيند_أساس_باكيند_معلومات` | `rio_tiler.mosaic.backend.BaseBackend.info` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند` | `rio_tiler.mosaic.backend.AsyncBaseBackend` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_إحصاءات` | `rio_tiler.mosaic.backend.AsyncBaseBackend.statistics` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_اسيت_اسم` | `rio_tiler.mosaic.backend.AsyncBaseBackend.asset_name` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_اسيتس_فور_بوكس` | `rio_tiler.mosaic.backend.AsyncBaseBackend.assets_for_bbox` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_اسيتس_فور_بوينت` | `rio_tiler.mosaic.backend.AsyncBaseBackend.assets_for_point` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_اسيتس_فور_تيل` | `rio_tiler.mosaic.backend.AsyncBaseBackend.assets_for_tile` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_بريفيو` | `rio_tiler.mosaic.backend.AsyncBaseBackend.preview` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_بوينت` | `rio_tiler.mosaic.backend.AsyncBaseBackend.point` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_تيل` | `rio_tiler.mosaic.backend.AsyncBaseBackend.tile` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_جزء` | `rio_tiler.mosaic.backend.AsyncBaseBackend.part` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_فيتور` | `rio_tiler.mosaic.backend.AsyncBaseBackend.feature` | دالة |
| `ريو_تيلير_موسيك_باكيند_اسينك_أساس_باكيند_معلومات` | `rio_tiler.mosaic.backend.AsyncBaseBackend.info` | دالة |
| `ريو_تيلير_موسيك_باكيند_موسيك_معلومات` | `rio_tiler.mosaic.backend.MosaicInfo` | دالة |
| `ريو_تيلير_موسيك_ريدير_اسينك_موسيك_ريدير` | `rio_tiler.mosaic.reader.async_mosaic_reader` | دالة |
| `ريو_تيلير_موسيك_ريدير_موسيك_بوينت_ريدير` | `rio_tiler.mosaic.reader.mosaic_point_reader` | دالة |
| `ريو_تيلير_موسيك_ريدير_موسيك_ريدير` | `rio_tiler.mosaic.reader.mosaic_reader` | دالة |
| `ريو_تيلير_موسيك_ميثودس_أساس_موسيك_ميثود_أساس` | `rio_tiler.mosaic.methods.base.MosaicMethodBase` | دالة |
| `ريو_تيلير_موسيك_ميثودس_أساس_موسيك_ميثود_أساس_فيد` | `rio_tiler.mosaic.methods.base.MosaicMethodBase.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_بيكسيل_سيليكتيون_ميثود` | `rio_tiler.mosaic.methods.PixelSelectionMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_لو_ميثود` | `rio_tiler.mosaic.methods.defaults.LastBandLowMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_لو_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.LastBandLowMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_هيغ_ميثود` | `rio_tiler.mosaic.methods.defaults.LastBandHighMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_هيغ_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.LastBandHighMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_أول_ميثود` | `rio_tiler.mosaic.methods.defaults.FirstMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_أول_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.FirstMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_ستديف_ميثود` | `rio_tiler.mosaic.methods.defaults.StdevMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_ستديف_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.StdevMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_عدد_ميثود` | `rio_tiler.mosaic.methods.defaults.CountMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_عدد_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.CountMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_لويست_ميثود` | `rio_tiler.mosaic.methods.defaults.LowestMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_لويست_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.LowestMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_متوسط_ميثود` | `rio_tiler.mosaic.methods.defaults.MeanMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_متوسط_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.MeanMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_مجموع_ميثود` | `rio_tiler.mosaic.methods.defaults.SumMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_مجموع_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.SumMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_هيغيست_ميثود` | `rio_tiler.mosaic.methods.defaults.HighestMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_هيغيست_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.HighestMethod.feed` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_وسيط_ميثود` | `rio_tiler.mosaic.methods.defaults.MedianMethod` | دالة |
| `ريو_تيلير_موسيك_ميثودس_ديفاولتس_وسيط_ميثود_فيد` | `rio_tiler.mosaic.methods.defaults.MedianMethod.feed` | دالة |
| `ريو_تيلير_وتيلس_CRS_إلى_ورن` | `rio_tiler.utils.CRS_to_urn` | دالة |
| `ريو_تيلير_وتيلس_CRS_إلى_وري` | `rio_tiler.utils.CRS_to_uri` | دالة |
| `ريو_تيلير_وتيلس_إنشاء_كوتلين` | `rio_tiler.utils.create_cutline` | دالة |
| `ريو_تيلير_وتيلس_اوتبوت_حجم` | `rio_tiler.utils.output_size` | دالة |
| `ريو_تيلير_وتيلس_بانشاربينينج_بروفي` | `rio_tiler.utils.pansharpening_brovey` | دالة |
| `ريو_تيلير_وتيلس_تيمير` | `rio_tiler.utils.Timer` | دالة |
| `ريو_تيلير_وتيلس_جلب_اري_إحصاءات` | `rio_tiler.utils.get_array_statistics` | دالة |
| `ريو_تيلير_وتيلس_جلب_فرت_ترانسفورم` | `rio_tiler.utils.get_vrt_transform` | دالة |
| `ريو_تيلير_وتيلس_جلب_وفيرفيو_ليفيل` | `rio_tiler.utils.get_overview_level` | دالة |
| `ريو_تيلير_وتيلس_ريسيز_اري` | `rio_tiler.utils.resize_array` | دالة |
| `ريو_تيلير_وتيلس_ريندير` | `rio_tiler.utils.render` | دالة |
| `ريو_تيلير_وتيلس_كاست_إلى_تسلسل` | `rio_tiler.utils.cast_to_sequence` | دالة |
| `ريو_تيلير_وتيلس_لينير_ريسكال` | `rio_tiler.utils.linear_rescale` | دالة |
| `ريو_تيلير_وتيلس_مابزين_يليفاتيون_رجب` | `rio_tiler.utils.mapzen_elevation_rgb` | دالة |
| `ريو_تيلير_وتيلس_نافذة_فروم_باوندس` | `rio_tiler.utils.window_from_bounds` | دالة |
| `ريو_تيلير_وتيلس_نورماليز_باوندس` | `rio_tiler.utils.normalize_bounds` | دالة |
| `ريو_تيلير_وتيلس_نون_الفا_ينديكسيس` | `rio_tiler.utils.non_alpha_indexes` | دالة |
| `ريو_تيلير_وتيلس_يستيمات_اوتبوت` | `rio_tiler.utils.estimate_output` | دالة |
| `ريو_تيلير_وتيلس_يملك_الفا_باند` | `rio_tiler.utils.has_alpha_band` | دالة |
| `ريو_تيلير_وتيلس_يملك_ماسك_باند` | `rio_tiler.utils.has_mask_band` | دالة |
| `ريو_تيلير_وتيلس_يملك_ويدث_ور_هيغت` | `rio_tiler.utils.has_width_or_height` | دالة |
| `ريو_تيلير_وتيلس_ينهيريت_راستيريو_ينف` | `rio_tiler.utils.inherit_rasterio_env` | دالة |
| `ريو_تيلير_يرورس_أقصى_اري_حجم_خطأ` | `rio_tiler.errors.MaxArraySizeError` | دالة |
| `ريو_تيلير_يرورس_اسيت_اس_باند_خطأ` | `rio_tiler.errors.AssetAsBandError` | دالة |
| `ريو_تيلير_يرورس_الفا_باند_وارنينج` | `rio_tiler.errors.AlphaBandWarning` | دالة |
| `ريو_تيلير_يرورس_بوينت_اوتسيد_باوندس` | `rio_tiler.errors.PointOutsideBounds` | دالة |
| `ريو_تيلير_يرورس_تيل_اوتسيد_باوندس` | `rio_tiler.errors.TileOutsideBounds` | دالة |
| `ريو_تيلير_يرورس_ريو_تيلير_خطأ` | `rio_tiler.errors.RioTilerError` | دالة |
| `ريو_تيلير_يرورس_ريو_تيلير_يكسبيريمينتال_وارنينج` | `rio_tiler.errors.RioTilerExperimentalWarning` | دالة |
| `ريو_تيلير_يرورس_زوم_اوتسيد_ناتيف_مدى_وارنينج` | `rio_tiler.errors.ZoomOutsideNativeRangeWarning` | دالة |
| `ريو_تيلير_يرورس_كولور_طبّق_الريدي_ريجيستيريد` | `rio_tiler.errors.ColorMapAlreadyRegistered` | دالة |
| `ريو_تيلير_يرورس_ميسينج_CRS` | `rio_tiler.errors.MissingCRS` | دالة |
| `ريو_تيلير_يرورس_ميسينج_اسيتس` | `rio_tiler.errors.MissingAssets` | دالة |
| `ريو_تيلير_يرورس_ميسينج_باندس` | `rio_tiler.errors.MissingBands` | دالة |
| `ريو_تيلير_يرورس_نو_اسيت_فاوند_خطأ` | `rio_tiler.errors.NoAssetFoundError` | دالة |
| `ريو_تيلير_يرورس_نو_وفيرفيو_وارنينج` | `rio_tiler.errors.NoOverviewWarning` | دالة |
| `ريو_تيلير_يرورس_يكسبريسيون_ميكسينج_وارنينج` | `rio_tiler.errors.ExpressionMixingWarning` | دالة |
| `ريو_تيلير_يرورس_يمبتي_موسيك_خطأ` | `rio_tiler.errors.EmptyMosaicError` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_اسيت_اسم` | `rio_tiler.errors.InvalidAssetName` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_باند_اسم` | `rio_tiler.errors.InvalidBandName` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_باوندس` | `rio_tiler.errors.InvalidBounds` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_بوفير_حجم` | `rio_tiler.errors.InvalidBufferSize` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_بوينت_بيانات_خطأ` | `rio_tiler.errors.InvalidPointDataError` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_جيوجرافيك_باوندس` | `rio_tiler.errors.InvalidGeographicBounds` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_داتاتيب_وارنينج` | `rio_tiler.errors.InvalidDatatypeWarning` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_فورمات` | `rio_tiler.errors.InvalidFormat` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_كولور_طبّق_اسم` | `rio_tiler.errors.InvalidColorMapName` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_كولور_فورمات` | `rio_tiler.errors.InvalidColorFormat` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_موسيك_ميثود` | `rio_tiler.errors.InvalidMosaicMethod` | دالة |
| `ريو_تيلير_يرورس_ينفاليد_يكسبريسيون` | `rio_tiler.errors.InvalidExpression` | دالة |
| `ريو_تيلير_يكسبريسيون_ابلي_يكسبريسيون` | `rio_tiler.expression.apply_expression` | دالة |
| `ريو_تيلير_يكسبريسيون_بارس_يكسبريسيون` | `rio_tiler.expression.parse_expression` | دالة |
| `ريو_تيلير_يكسبريسيون_جلب_يكسبريسيون_بلوكس` | `rio_tiler.expression.get_expression_blocks` | دالة |
| `ريو_تيلير_يكسبريسيون_فاليدات_يكسبريسيون` | `rio_tiler.expression.validate_expression` | دالة |
| `ريو_تيلير_يكسبيريمينتال_اسينك_ستاك_اسينك_STAC_ريدير` | `rio_tiler.experimental.async_stac.AsyncSTACReader` | دالة |
| `ريو_تيلير_يكسبيريمينتال_اسينك_ستاك_اسينك_STAC_ريدير_جلب_اسيت_قائمة` | `rio_tiler.experimental.async_stac.AsyncSTACReader.get_asset_list` | دالة |
| `ريو_تيلير_يكسبيريمينتال_فسيفيل_VSI_ريدير` | `rio_tiler.experimental.vsifile.VSIReader` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير` | `rio_tiler.io.base.BaseReader` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_إحصاءات` | `rio_tiler.io.base.BaseReader.statistics` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_بريفيو` | `rio_tiler.io.base.BaseReader.preview` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_بوينت` | `rio_tiler.io.base.BaseReader.point` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_تيل` | `rio_tiler.io.base.BaseReader.tile` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_جزء` | `rio_tiler.io.base.BaseReader.part` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_فيتور` | `rio_tiler.io.base.BaseReader.feature` | دالة |
| `ريو_تيلير_يو_أساس_أساس_ريدير_معلومات` | `rio_tiler.io.base.BaseReader.info` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير` | `rio_tiler.io.base.AsyncBaseReader` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_إحصاءات` | `rio_tiler.io.base.AsyncBaseReader.statistics` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_بريفيو` | `rio_tiler.io.base.AsyncBaseReader.preview` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_بوينت` | `rio_tiler.io.base.AsyncBaseReader.point` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_تيل` | `rio_tiler.io.base.AsyncBaseReader.tile` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_جزء` | `rio_tiler.io.base.AsyncBaseReader.part` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_فيتور` | `rio_tiler.io.base.AsyncBaseReader.feature` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_أساس_ريدير_معلومات` | `rio_tiler.io.base.AsyncBaseReader.info` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير` | `rio_tiler.io.base.AsyncMultiBaseReader` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_إحصاءات` | `rio_tiler.io.base.AsyncMultiBaseReader.statistics` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_بريفيو` | `rio_tiler.io.base.AsyncMultiBaseReader.preview` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_بوينت` | `rio_tiler.io.base.AsyncMultiBaseReader.point` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_تيل` | `rio_tiler.io.base.AsyncMultiBaseReader.tile` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_جزء` | `rio_tiler.io.base.AsyncMultiBaseReader.part` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_فيتور` | `rio_tiler.io.base.AsyncMultiBaseReader.feature` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_معلومات` | `rio_tiler.io.base.AsyncMultiBaseReader.info` | دالة |
| `ريو_تيلير_يو_أساس_اسينك_مولتي_أساس_ريدير_ميرجيد_إحصاءات` | `rio_tiler.io.base.AsyncMultiBaseReader.merged_statistics` | دالة |
| `ريو_تيلير_يو_أساس_سباتيال_ميكسين` | `rio_tiler.io.base.SpatialMixin` | دالة |
| `ريو_تيلير_يو_أساس_سباتيال_ميكسين_تيل_يكسيستس` | `rio_tiler.io.base.SpatialMixin.tile_exists` | دالة |
| `ريو_تيلير_يو_أساس_سباتيال_ميكسين_جلب_جيوجرافيك_باوندس` | `rio_tiler.io.base.SpatialMixin.get_geographic_bounds` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير` | `rio_tiler.io.base.MultiBaseReader` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_إحصاءات` | `rio_tiler.io.base.MultiBaseReader.statistics` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_بريفيو` | `rio_tiler.io.base.MultiBaseReader.preview` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_بوينت` | `rio_tiler.io.base.MultiBaseReader.point` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_تيل` | `rio_tiler.io.base.MultiBaseReader.tile` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_جزء` | `rio_tiler.io.base.MultiBaseReader.part` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_فيتور` | `rio_tiler.io.base.MultiBaseReader.feature` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_معلومات` | `rio_tiler.io.base.MultiBaseReader.info` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_ميرجيد_إحصاءات` | `rio_tiler.io.base.MultiBaseReader.merged_statistics` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير` | `rio_tiler.io.base.MultiBandReader` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_إحصاءات` | `rio_tiler.io.base.MultiBandReader.statistics` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بارس_يكسبريسيون` | `rio_tiler.io.base.MultiBandReader.parse_expression` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بريفيو` | `rio_tiler.io.base.MultiBandReader.preview` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بوينت` | `rio_tiler.io.base.MultiBandReader.point` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_تيل` | `rio_tiler.io.base.MultiBandReader.tile` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_جزء` | `rio_tiler.io.base.MultiBandReader.part` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_فيتور` | `rio_tiler.io.base.MultiBandReader.feature` | دالة |
| `ريو_تيلير_يو_أساس_مولتي_باند_ريدير_معلومات` | `rio_tiler.io.base.MultiBandReader.info` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير` | `rio_tiler.io.rasterio.Reader` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_أغلق` | `rio_tiler.io.rasterio.Reader.close` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_إحصاءات` | `rio_tiler.io.rasterio.Reader.statistics` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_اقرأ` | `rio_tiler.io.rasterio.Reader.read` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_بريفيو` | `rio_tiler.io.rasterio.Reader.preview` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_بوينت` | `rio_tiler.io.rasterio.Reader.point` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_تيل` | `rio_tiler.io.rasterio.Reader.tile` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_جزء` | `rio_tiler.io.rasterio.Reader.part` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_فيتور` | `rio_tiler.io.rasterio.Reader.feature` | دالة |
| `ريو_تيلير_يو_راستيريو_ريدير_معلومات` | `rio_tiler.io.rasterio.Reader.info` | دالة |
| `ريو_تيلير_يو_راستيريو_لوكال_تيل_ماتريكس_ضبط` | `rio_tiler.io.rasterio.LocalTileMatrixSet` | دالة |
| `ريو_تيلير_يو_راستيريو_لوكال_تيل_ماتريكس_ضبط_كسي_باوندس` | `rio_tiler.io.rasterio.LocalTileMatrixSet.xy_bounds` | دالة |
| `ريو_تيلير_يو_راستيريو_يماج_ريدير` | `rio_tiler.io.rasterio.ImageReader` | دالة |
| `ريو_تيلير_يو_راستيريو_يماج_ريدير_بوينت` | `rio_tiler.io.rasterio.ImageReader.point` | دالة |
| `ريو_تيلير_يو_راستيريو_يماج_ريدير_تيل` | `rio_tiler.io.rasterio.ImageReader.tile` | دالة |
| `ريو_تيلير_يو_راستيريو_يماج_ريدير_جزء` | `rio_tiler.io.rasterio.ImageReader.part` | دالة |
| `ريو_تيلير_يو_راستيريو_يماج_ريدير_فيتور` | `rio_tiler.io.rasterio.ImageReader.feature` | دالة |
| `ريو_تيلير_يو_ستاك_STAC_ريدير` | `rio_tiler.io.stac.STACReader` | دالة |
| `ريو_تيلير_يو_ستاك_STAC_ريدير_جلب_اسيت_قائمة` | `rio_tiler.io.stac.STACReader.get_asset_list` | دالة |
| `ريو_تيلير_يو_ستاك_اوس_جلب_وبجيكت` | `rio_tiler.io.stac.aws_get_object` | دالة |
| `ريو_تيلير_يو_ستاك_بروجيكتيون` | `rio_tiler.io.stac.Projection` | دالة |
| `ريو_تيلير_يو_كساري_خيارات` | `rio_tiler.io.xarray.Options` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير` | `rio_tiler.io.xarray.XarrayReader` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_إحصاءات` | `rio_tiler.io.xarray.XarrayReader.statistics` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_بريفيو` | `rio_tiler.io.xarray.XarrayReader.preview` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_بوينت` | `rio_tiler.io.xarray.XarrayReader.point` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_تيل` | `rio_tiler.io.xarray.XarrayReader.tile` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_جزء` | `rio_tiler.io.xarray.XarrayReader.part` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_فيتور` | `rio_tiler.io.xarray.XarrayReader.feature` | دالة |
| `ريو_تيلير_يو_كساري_كساري_ريدير_معلومات` | `rio_tiler.io.xarray.XarrayReader.info` | دالة |
| `ريو_تيلير_تاسكس_MAX_ثريدس` | `rio_tiler.tasks.MAX_THREADS` | ثابت |
| `ريو_تيلير_ريدير_MAX_ARRAY_SIZE` | `rio_tiler.reader.MAX_ARRAY_SIZE` | ثابت |
| `ريو_تيلير_كونستانتس_MAX_ARRAY_SIZE` | `rio_tiler.constants.MAX_ARRAY_SIZE` | ثابت |
| `ريو_تيلير_كونستانتس_MAX_ثريدس` | `rio_tiler.constants.MAX_THREADS` | ثابت |
| `ريو_تيلير_موديلس_MAX_ARRAY_SIZE` | `rio_tiler.models.MAX_ARRAY_SIZE` | ثابت |
| `ريو_تيلير_موسيك_ريدير_MAX_ثريدس` | `rio_tiler.mosaic.reader.MAX_THREADS` | ثابت |
| `ريو_تيلير_يو_كساري_MAX_ARRAY_SIZE` | `rio_tiler.io.xarray.MAX_ARRAY_SIZE` | ثابت |
