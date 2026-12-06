"""مولّد تلقائياً — مكتبة rio_tiler لـ APL.

مكتبة rio_tiler — مكتبة rio_tiler للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rio_tiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RIO_TILER_FUNCS = {
    "ريو_تيلير_أنواع_اسيت_معلومات": "rio_tiler.types.AssetInfo",
    "ريو_تيلير_بروفيليس_JPEG_بروفيل": "rio_tiler.profiles.JPEGProfile",
    "ريو_تيلير_بروفيليس_PNG_بروفيل": "rio_tiler.profiles.PNGProfile",
    "ريو_تيلير_بروفيليس_WEBP_بروفيل": "rio_tiler.profiles.WEBPProfile",
    "ريو_تيلير_بروفيليس_بنجراو_بروفيل": "rio_tiler.profiles.PNGRAWProfile",
    "ريو_تيلير_بروفيليس_يماجيس_بروفيليس": "rio_tiler.profiles.ImagesProfiles",
    "ريو_تيلير_بروفيليس_يماجيس_بروفيليس_جلب": "rio_tiler.profiles.ImagesProfiles.get",
    "ريو_تيلير_تاسكس_إنشاء_تاسكس": "rio_tiler.tasks.create_tasks",
    "ريو_تيلير_تاسكس_صفّي_تاسكس": "rio_tiler.tasks.filter_tasks",
    "ريو_تيلير_تاسكس_مولتي_اريس": "rio_tiler.tasks.multi_arrays",
    "ريو_تيلير_تاسكس_مولتي_بوينتس": "rio_tiler.tasks.multi_points",
    "ريو_تيلير_تاسكس_مولتي_قيم": "rio_tiler.tasks.multi_values",
    "ريو_تيلير_ريدير_اقرأ": "rio_tiler.reader.read",
    "ريو_تيلير_ريدير_بوينت": "rio_tiler.reader.point",
    "ريو_تيلير_ريدير_جزء": "rio_tiler.reader.part",
    "ريو_تيلير_ريدير_خيارات": "rio_tiler.reader.Options",
    "ريو_تيلير_كولورماب_ابلي_ديسكريت_كماب": "rio_tiler.colormap.apply_discrete_cmap",
    "ريو_تيلير_كولورماب_ابلي_كماب": "rio_tiler.colormap.apply_cmap",
    "ريو_تيلير_كولورماب_ابلي_ينتيرفالس_كماب": "rio_tiler.colormap.apply_intervals_cmap",
    "ريو_تيلير_كولورماب_بارس_كولور": "rio_tiler.colormap.parse_color",
    "ريو_تيلير_كولورماب_كولور_مابس": "rio_tiler.colormap.ColorMaps",
    "ريو_تيلير_كولورماب_كولور_مابس_جلب": "rio_tiler.colormap.ColorMaps.get",
    "ريو_تيلير_كولورماب_كولور_مابس_ريجيستير": "rio_tiler.colormap.ColorMaps.register",
    "ريو_تيلير_كولورماب_كولور_مابس_قائمة": "rio_tiler.colormap.ColorMaps.list",
    "ريو_تيلير_كولورماب_ماك_لوت": "rio_tiler.colormap.make_lut",
    "ريو_تيلير_موديلس_إلى_كوردسبوكس": "rio_tiler.models.to_coordsbbox",
    "ريو_تيلير_موديلس_إلى_ماسكيد": "rio_tiler.models.to_masked",
    "ريو_تيلير_موديلس_باند_إحصاءات": "rio_tiler.models.BandStatistics",
    "ريو_تيلير_موديلس_باوندس": "rio_tiler.models.Bounds",
    "ريو_تيلير_موديلس_بوينت_بيانات": "rio_tiler.models.PointData",
    "ريو_تيلير_موديلس_بوينت_بيانات_إنشاء_فروم_قائمة": "rio_tiler.models.PointData.create_from_list",
    "ريو_تيلير_موديلس_بوينت_بيانات_ابلي_يكسبريسيون": "rio_tiler.models.PointData.apply_expression",
    "ريو_تيلير_موديلس_ريسكال_يماج": "rio_tiler.models.rescale_image",
    "ريو_تيلير_موديلس_ماسكيد_اند_3_د": "rio_tiler.models.masked_and_3d",
    "ريو_تيلير_موديلس_معلومات": "rio_tiler.models.Info",
    "ريو_تيلير_موديلس_يماج_بيانات": "rio_tiler.models.ImageData",
    "ريو_تيلير_موديلس_يماج_بيانات_إحصاءات": "rio_tiler.models.ImageData.statistics",
    "ريو_تيلير_موديلس_يماج_بيانات_إلى_راستير": "rio_tiler.models.ImageData.to_raster",
    "ريو_تيلير_موديلس_يماج_بيانات_إنشاء_فروم_قائمة": "rio_tiler.models.ImageData.create_from_list",
    "ريو_تيلير_موديلس_يماج_بيانات_ابلي_كولور_فورمولا": "rio_tiler.models.ImageData.apply_color_formula",
    "ريو_تيلير_موديلس_يماج_بيانات_ابلي_كولورماب": "rio_tiler.models.ImageData.apply_colormap",
    "ريو_تيلير_موديلس_يماج_بيانات_ابلي_يكسبريسيون": "rio_tiler.models.ImageData.apply_expression",
    "ريو_تيلير_موديلس_يماج_بيانات_بوست_بروسيس": "rio_tiler.models.ImageData.post_process",
    "ريو_تيلير_موديلس_يماج_بيانات_بيانات_اس_يماج": "rio_tiler.models.ImageData.data_as_image",
    "ريو_تيلير_موديلس_يماج_بيانات_جلب_كوفيراج_اري": "rio_tiler.models.ImageData.get_coverage_array",
    "ريو_تيلير_موديلس_يماج_بيانات_ريبروجيكت": "rio_tiler.models.ImageData.reproject",
    "ريو_تيلير_موديلس_يماج_بيانات_ريسكال": "rio_tiler.models.ImageData.rescale",
    "ريو_تيلير_موديلس_يماج_بيانات_ريسيز": "rio_tiler.models.ImageData.resize",
    "ريو_تيلير_موديلس_يماج_بيانات_ريندير": "rio_tiler.models.ImageData.render",
    "ريو_تيلير_موديلس_يماج_بيانات_فروم_بايتات": "rio_tiler.models.ImageData.from_bytes",
    "ريو_تيلير_موديلس_يماج_بيانات_كليب": "rio_tiler.models.ImageData.clip",
    "ريو_تيلير_موسيك_ريدير_موسيك_بوينت_ريدير": "rio_tiler.mosaic.reader.mosaic_point_reader",
    "ريو_تيلير_موسيك_ريدير_موسيك_ريدير": "rio_tiler.mosaic.reader.mosaic_reader",
    "ريو_تيلير_موسيك_ميثودس_أساس_موسيك_ميثود_أساس": "rio_tiler.mosaic.methods.base.MosaicMethodBase",
    "ريو_تيلير_موسيك_ميثودس_أساس_موسيك_ميثود_أساس_فيد": "rio_tiler.mosaic.methods.base.MosaicMethodBase.feed",
    "ريو_تيلير_موسيك_ميثودس_بيكسيل_سيليكتيون_ميثود": "rio_tiler.mosaic.methods.PixelSelectionMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_لو_ميثود": "rio_tiler.mosaic.methods.defaults.LastBandLowMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_لو_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.LastBandLowMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_هيغ_ميثود": "rio_tiler.mosaic.methods.defaults.LastBandHighMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_آخر_باند_هيغ_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.LastBandHighMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_أول_ميثود": "rio_tiler.mosaic.methods.defaults.FirstMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_أول_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.FirstMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_ستديف_ميثود": "rio_tiler.mosaic.methods.defaults.StdevMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_ستديف_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.StdevMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_عدد_ميثود": "rio_tiler.mosaic.methods.defaults.CountMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_عدد_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.CountMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_لويست_ميثود": "rio_tiler.mosaic.methods.defaults.LowestMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_لويست_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.LowestMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_متوسط_ميثود": "rio_tiler.mosaic.methods.defaults.MeanMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_متوسط_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.MeanMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_هيغيست_ميثود": "rio_tiler.mosaic.methods.defaults.HighestMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_هيغيست_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.HighestMethod.feed",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_وسيط_ميثود": "rio_tiler.mosaic.methods.defaults.MedianMethod",
    "ريو_تيلير_موسيك_ميثودس_ديفاولتس_وسيط_ميثود_فيد": "rio_tiler.mosaic.methods.defaults.MedianMethod.feed",
    "ريو_تيلير_وتيلس_CRS_إلى_ورن": "rio_tiler.utils.CRS_to_urn",
    "ريو_تيلير_وتيلس_CRS_إلى_وري": "rio_tiler.utils.CRS_to_uri",
    "ريو_تيلير_وتيلس_إنشاء_كوتلين": "rio_tiler.utils.create_cutline",
    "ريو_تيلير_وتيلس_بانشاربينينج_بروفي": "rio_tiler.utils.pansharpening_brovey",
    "ريو_تيلير_وتيلس_جلب_اري_إحصاءات": "rio_tiler.utils.get_array_statistics",
    "ريو_تيلير_وتيلس_جلب_فرت_ترانسفورم": "rio_tiler.utils.get_vrt_transform",
    "ريو_تيلير_وتيلس_جلب_وفيرفيو_ليفيل": "rio_tiler.utils.get_overview_level",
    "ريو_تيلير_وتيلس_ريسيز_اري": "rio_tiler.utils.resize_array",
    "ريو_تيلير_وتيلس_ريندير": "rio_tiler.utils.render",
    "ريو_تيلير_وتيلس_كاست_إلى_تسلسل": "rio_tiler.utils.cast_to_sequence",
    "ريو_تيلير_وتيلس_لينير_ريسكال": "rio_tiler.utils.linear_rescale",
    "ريو_تيلير_وتيلس_مابزين_يليفاتيون_رجب": "rio_tiler.utils.mapzen_elevation_rgb",
    "ريو_تيلير_وتيلس_نورماليز_باوندس": "rio_tiler.utils.normalize_bounds",
    "ريو_تيلير_وتيلس_نون_الفا_ينديكسيس": "rio_tiler.utils.non_alpha_indexes",
    "ريو_تيلير_وتيلس_يملك_الفا_باند": "rio_tiler.utils.has_alpha_band",
    "ريو_تيلير_وتيلس_يملك_ماسك_باند": "rio_tiler.utils.has_mask_band",
    "ريو_تيلير_يرورس_أقصى_اري_حجم_خطأ": "rio_tiler.errors.MaxArraySizeError",
    "ريو_تيلير_يرورس_اسيت_اس_باند_خطأ": "rio_tiler.errors.AssetAsBandError",
    "ريو_تيلير_يرورس_الفا_باند_وارنينج": "rio_tiler.errors.AlphaBandWarning",
    "ريو_تيلير_يرورس_بوينت_اوتسيد_باوندس": "rio_tiler.errors.PointOutsideBounds",
    "ريو_تيلير_يرورس_تيل_اوتسيد_باوندس": "rio_tiler.errors.TileOutsideBounds",
    "ريو_تيلير_يرورس_ريو_تيلير_خطأ": "rio_tiler.errors.RioTilerError",
    "ريو_تيلير_يرورس_ريو_تيلير_يكسبيريمينتال_وارنينج": "rio_tiler.errors.RioTilerExperimentalWarning",
    "ريو_تيلير_يرورس_كولور_طبّق_الريدي_ريجيستيريد": "rio_tiler.errors.ColorMapAlreadyRegistered",
    "ريو_تيلير_يرورس_ميسينج_CRS": "rio_tiler.errors.MissingCRS",
    "ريو_تيلير_يرورس_ميسينج_اسيتس": "rio_tiler.errors.MissingAssets",
    "ريو_تيلير_يرورس_ميسينج_باندس": "rio_tiler.errors.MissingBands",
    "ريو_تيلير_يرورس_نو_وفيرفيو_وارنينج": "rio_tiler.errors.NoOverviewWarning",
    "ريو_تيلير_يرورس_يكسبريسيون_ميكسينج_وارنينج": "rio_tiler.errors.ExpressionMixingWarning",
    "ريو_تيلير_يرورس_يمبتي_موسيك_خطأ": "rio_tiler.errors.EmptyMosaicError",
    "ريو_تيلير_يرورس_ينفاليد_اسيت_اسم": "rio_tiler.errors.InvalidAssetName",
    "ريو_تيلير_يرورس_ينفاليد_باند_اسم": "rio_tiler.errors.InvalidBandName",
    "ريو_تيلير_يرورس_ينفاليد_بوفير_حجم": "rio_tiler.errors.InvalidBufferSize",
    "ريو_تيلير_يرورس_ينفاليد_بوينت_بيانات_خطأ": "rio_tiler.errors.InvalidPointDataError",
    "ريو_تيلير_يرورس_ينفاليد_جيوجرافيك_باوندس": "rio_tiler.errors.InvalidGeographicBounds",
    "ريو_تيلير_يرورس_ينفاليد_داتاتيب_وارنينج": "rio_tiler.errors.InvalidDatatypeWarning",
    "ريو_تيلير_يرورس_ينفاليد_فورمات": "rio_tiler.errors.InvalidFormat",
    "ريو_تيلير_يرورس_ينفاليد_كولور_طبّق_اسم": "rio_tiler.errors.InvalidColorMapName",
    "ريو_تيلير_يرورس_ينفاليد_كولور_فورمات": "rio_tiler.errors.InvalidColorFormat",
    "ريو_تيلير_يرورس_ينفاليد_موسيك_ميثود": "rio_tiler.errors.InvalidMosaicMethod",
    "ريو_تيلير_يرورس_ينفاليد_يكسبريسيون": "rio_tiler.errors.InvalidExpression",
    "ريو_تيلير_يكسبريسيون_ابلي_يكسبريسيون": "rio_tiler.expression.apply_expression",
    "ريو_تيلير_يكسبريسيون_بارس_يكسبريسيون": "rio_tiler.expression.parse_expression",
    "ريو_تيلير_يكسبريسيون_جلب_يكسبريسيون_بلوكس": "rio_tiler.expression.get_expression_blocks",
    "ريو_تيلير_يكسبريسيون_فاليدات_يكسبريسيون": "rio_tiler.expression.validate_expression",
    "ريو_تيلير_يكسبيريمينتال_فسيفيل_VSI_ريدير": "rio_tiler.experimental.vsifile.VSIReader",
    "ريو_تيلير_يو_أساس_أساس_ريدير": "rio_tiler.io.base.BaseReader",
    "ريو_تيلير_يو_أساس_أساس_ريدير_إحصاءات": "rio_tiler.io.base.BaseReader.statistics",
    "ريو_تيلير_يو_أساس_أساس_ريدير_بريفيو": "rio_tiler.io.base.BaseReader.preview",
    "ريو_تيلير_يو_أساس_أساس_ريدير_بوينت": "rio_tiler.io.base.BaseReader.point",
    "ريو_تيلير_يو_أساس_أساس_ريدير_تيل": "rio_tiler.io.base.BaseReader.tile",
    "ريو_تيلير_يو_أساس_أساس_ريدير_جزء": "rio_tiler.io.base.BaseReader.part",
    "ريو_تيلير_يو_أساس_أساس_ريدير_فيتور": "rio_tiler.io.base.BaseReader.feature",
    "ريو_تيلير_يو_أساس_أساس_ريدير_معلومات": "rio_tiler.io.base.BaseReader.info",
    "ريو_تيلير_يو_أساس_سباتيال_ميكسين": "rio_tiler.io.base.SpatialMixin",
    "ريو_تيلير_يو_أساس_سباتيال_ميكسين_تيل_يكسيستس": "rio_tiler.io.base.SpatialMixin.tile_exists",
    "ريو_تيلير_يو_أساس_سباتيال_ميكسين_جلب_جيوجرافيك_باوندس": "rio_tiler.io.base.SpatialMixin.get_geographic_bounds",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير": "rio_tiler.io.base.MultiBaseReader",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_إحصاءات": "rio_tiler.io.base.MultiBaseReader.statistics",
    "ريو_يو_أساس_مولتي_أساس_ريدير_بارس_يكسبريسيون": "rio_tiler.io.base.MultiBaseReader.parse_expression",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_بريفيو": "rio_tiler.io.base.MultiBaseReader.preview",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_بوينت": "rio_tiler.io.base.MultiBaseReader.point",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_تيل": "rio_tiler.io.base.MultiBaseReader.tile",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_جزء": "rio_tiler.io.base.MultiBaseReader.part",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_فيتور": "rio_tiler.io.base.MultiBaseReader.feature",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_معلومات": "rio_tiler.io.base.MultiBaseReader.info",
    "ريو_تيلير_يو_أساس_مولتي_أساس_ريدير_ميرجيد_إحصاءات": "rio_tiler.io.base.MultiBaseReader.merged_statistics",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير": "rio_tiler.io.base.MultiBandReader",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_إحصاءات": "rio_tiler.io.base.MultiBandReader.statistics",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بارس_يكسبريسيون": "rio_tiler.io.base.MultiBandReader.parse_expression",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بريفيو": "rio_tiler.io.base.MultiBandReader.preview",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_بوينت": "rio_tiler.io.base.MultiBandReader.point",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_تيل": "rio_tiler.io.base.MultiBandReader.tile",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_جزء": "rio_tiler.io.base.MultiBandReader.part",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_فيتور": "rio_tiler.io.base.MultiBandReader.feature",
    "ريو_تيلير_يو_أساس_مولتي_باند_ريدير_معلومات": "rio_tiler.io.base.MultiBandReader.info",
    "ريو_تيلير_يو_راستيريو_ريدير": "rio_tiler.io.rasterio.Reader",
    "ريو_تيلير_يو_راستيريو_ريدير_أغلق": "rio_tiler.io.rasterio.Reader.close",
    "ريو_تيلير_يو_راستيريو_ريدير_إحصاءات": "rio_tiler.io.rasterio.Reader.statistics",
    "ريو_تيلير_يو_راستيريو_ريدير_اقرأ": "rio_tiler.io.rasterio.Reader.read",
    "ريو_تيلير_يو_راستيريو_ريدير_بريفيو": "rio_tiler.io.rasterio.Reader.preview",
    "ريو_تيلير_يو_راستيريو_ريدير_بوينت": "rio_tiler.io.rasterio.Reader.point",
    "ريو_تيلير_يو_راستيريو_ريدير_تيل": "rio_tiler.io.rasterio.Reader.tile",
    "ريو_تيلير_يو_راستيريو_ريدير_جزء": "rio_tiler.io.rasterio.Reader.part",
    "ريو_تيلير_يو_راستيريو_ريدير_فيتور": "rio_tiler.io.rasterio.Reader.feature",
    "ريو_تيلير_يو_راستيريو_ريدير_معلومات": "rio_tiler.io.rasterio.Reader.info",
    "ريو_تيلير_يو_راستيريو_لوكال_تيل_ماتريكس_ضبط": "rio_tiler.io.rasterio.LocalTileMatrixSet",
    "ريو_تيلير_يو_راستيريو_لوكال_تيل_ماتريكس_ضبط_كسي_باوندس": "rio_tiler.io.rasterio.LocalTileMatrixSet.xy_bounds",
    "ريو_تيلير_يو_راستيريو_يماج_ريدير": "rio_tiler.io.rasterio.ImageReader",
    "ريو_تيلير_يو_راستيريو_يماج_ريدير_بوينت": "rio_tiler.io.rasterio.ImageReader.point",
    "ريو_تيلير_يو_راستيريو_يماج_ريدير_تيل": "rio_tiler.io.rasterio.ImageReader.tile",
    "ريو_تيلير_يو_راستيريو_يماج_ريدير_جزء": "rio_tiler.io.rasterio.ImageReader.part",
    "ريو_تيلير_يو_راستيريو_يماج_ريدير_فيتور": "rio_tiler.io.rasterio.ImageReader.feature",
    "ريو_تيلير_يو_ستاك_STAC_ريدير": "rio_tiler.io.stac.STACReader",
    "ريو_تيلير_يو_ستاك_STAC_ريدير_جلب_اسيت_قائمة": "rio_tiler.io.stac.STACReader.get_asset_list",
    "ريو_تيلير_يو_ستاك_اوس_جلب_وبجيكت": "rio_tiler.io.stac.aws_get_object",
    "ريو_يو_ستاك_فيتش": "rio_tiler.io.stac.fetch",
    "ريو_تيلير_يو_كساري_كساري_ريدير": "rio_tiler.io.xarray.XarrayReader",
    "ريو_تيلير_يو_كساري_كساري_ريدير_إحصاءات": "rio_tiler.io.xarray.XarrayReader.statistics",
    "ريو_تيلير_يو_كساري_كساري_ريدير_بريفيو": "rio_tiler.io.xarray.XarrayReader.preview",
    "ريو_تيلير_يو_كساري_كساري_ريدير_بوينت": "rio_tiler.io.xarray.XarrayReader.point",
    "ريو_تيلير_يو_كساري_كساري_ريدير_تيل": "rio_tiler.io.xarray.XarrayReader.tile",
    "ريو_تيلير_يو_كساري_كساري_ريدير_جزء": "rio_tiler.io.xarray.XarrayReader.part",
    "ريو_تيلير_يو_كساري_كساري_ريدير_فيتور": "rio_tiler.io.xarray.XarrayReader.feature",
    "ريو_تيلير_يو_كساري_كساري_ريدير_معلومات": "rio_tiler.io.xarray.XarrayReader.info",
}

RIO_TILER_CONSTS = {
    "ريو_تيلير_تاسكس_MAX_ثريدس": "rio_tiler.tasks.MAX_THREADS",
    "ريو_تيلير_كونستانتس_MAX_ثريدس": "rio_tiler.constants.MAX_THREADS",
    "ريو_تيلير_موسيك_ريدير_MAX_ثريدس": "rio_tiler.mosaic.reader.MAX_THREADS",
    "ريو_تيلير_يو_كساري_MAX_ARRAY_SIZE": "rio_tiler.io.xarray.MAX_ARRAY_SIZE",
}

IMPORT_MODULES = ['rio_tiler', 'rio_tiler.colormap', 'rio_tiler.constants', 'rio_tiler.errors', 'rio_tiler.experimental.vsifile', 'rio_tiler.expression', 'rio_tiler.io.base', 'rio_tiler.io.rasterio', 'rio_tiler.io.stac', 'rio_tiler.io.xarray', 'rio_tiler.models', 'rio_tiler.mosaic.methods', 'rio_tiler.mosaic.methods.base', 'rio_tiler.mosaic.methods.defaults', 'rio_tiler.mosaic.reader', 'rio_tiler.profiles', 'rio_tiler.reader', 'rio_tiler.tasks', 'rio_tiler.types', 'rio_tiler.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rio_tiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RIO_TILER_HELP = [
    "# rio_tiler - مكتبة rio_tiler — مكتبة rio_tiler للغة APL للغة APL",
]

_RIO_TILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rio_tiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RIO_TILER_CONSTS:
        return RIO_TILER_CONSTS[word]
    if word in RIO_TILER_FUNCS:
        return RIO_TILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RIO_TILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RIO_TILER_TOKEN.sub(_rio_tiler_replace, text)
