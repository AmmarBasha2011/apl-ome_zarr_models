"""مولّد تلقائياً — مكتبة ome_zarr_models لـ APL.

مكتبة ome_zarr_models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ome_zarr_models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OME_ZARR_MODELS_FUNCS = {
    "وم_زار_موديلس_أساس_أساس_اترس": "ome_zarr_models.base.BaseAttrs",
    "وم_زار_موديلس_أساس_أساس_اترسف_2": "ome_zarr_models.base.BaseAttrsv2",
    "وم_زار_موديلس_أساس_أساس_اترسف_2_جلب_اري_باثس": "ome_zarr_models.base.BaseAttrsv2.get_array_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_2_جلب_جمّع_باثس": "ome_zarr_models.base.BaseAttrsv2.get_group_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_2_جلب_وبتيونال_اري_باثس": "ome_zarr_models.base.BaseAttrsv2.get_optional_array_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_2_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.base.BaseAttrsv2.get_optional_group_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_3": "ome_zarr_models.base.BaseAttrsv3",
    "وم_زار_موديلس_أساس_أساس_اترسف_3_جلب_اري_باثس": "ome_zarr_models.base.BaseAttrsv3.get_array_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_3_جلب_جمّع_باثس": "ome_zarr_models.base.BaseAttrsv3.get_group_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_3_جلب_وبتيونال_اري_باثس": "ome_zarr_models.base.BaseAttrsv3.get_optional_array_paths",
    "وم_زار_موديلس_أساس_أساس_اترسف_3_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.base.BaseAttrsv3.get_optional_group_paths",
    "وم_زار_موديلس_أساس_أساس_جمّع": "ome_zarr_models.base.BaseGroup",
    "وم_زار_موديلس_أساس_جراوبف_04_أي": "ome_zarr_models.BaseGroupv04[Any]",
    "وم_زار_موديلس_أساس_جراوبف_05_أي": "ome_zarr_models.BaseGroupv05[Any]",
    "وم_زار_موديلس_افتح_وم_زار": "ome_zarr_models.open_ome_zarr",
    "وم_زار_موديلس_ف_04_أساس_أساس_جراوبف_04": "ome_zarr_models.v04.base.BaseGroupv04",
    "وم_زار_موديلس_ف_04_أساس_أساس_جراوبف_04_فروم_زار": "ome_zarr_models.v04.base.BaseGroupv04.from_zarr",
    "وم_زار_موديلس_ف_04_أساس_جمّع_سبيك_T_اتحاد_فوروارد_ريف_جمّع_سبيك_فوروارد_ريف_اري_سبيك": "ome_zarr_models.v04.base.GroupSpec[~T, Union[ForwardRef('GroupSpec'), ForwardRef('ArraySpec')]]",
    "وم_زار_موديلس_ف_04_اكسيس_اكسيس": "ome_zarr_models.v04.axes.Axis",
    "وم_زار_موديلس_ف_04_بلات_بلات": "ome_zarr_models.v04.plate.Plate",
    "وم_زار_موديلس_ف_04_بيوفورماتس_2_راو_أساس_جراوبف_04_بيو_فورماتس_2_راو_اترس": "ome_zarr_models.v04.bioformats2raw.BaseGroupv04[BioFormats2RawAttrs]",
    "وم_زار_موديلس_ف_04_بيوفورماتس_2_راو_بيو_فورماتس_2_راو": "ome_zarr_models.v04.bioformats2raw.BioFormats2Raw",
    "وم_زار_موديلس_ف_04_بيوفورماتس_2_راو_بيو_فورماتس_2_راو_اترس": "ome_zarr_models.v04.bioformats2raw.BioFormats2RawAttrs",
    "وم_زار_موديلس_ف_04_بيوفورماتس_2_راو_بيو_فورماتس_2_راو_فروم_زار": "ome_zarr_models.v04.bioformats2raw.BioFormats2Raw.from_zarr",
    "وم_زار_موديلس_ف_04_لابيلس_أساس_جراوبف_04_لابيلس_اترس": "ome_zarr_models.v04.labels.BaseGroupv04[LabelsAttrs]",
    "وم_زار_موديلس_ف_04_لابيلس_لابيلس": "ome_zarr_models.v04.labels.Labels",
    "وم_زار_موديلس_ف_04_لابيلس_لابيلس_اترس": "ome_zarr_models.v04.labels.LabelsAttrs",
    "وم_زار_موديلس_ف_04_لابيلس_لابيلس_فروم_زار": "ome_zarr_models.v04.labels.Labels.from_zarr",
    "وم_زار_موديلس_ف_04_مولتيسكاليس_داتاسيت": "ome_zarr_models.v04.multiscales.Dataset",
    "وم_زار_موديلس_ف_04_مولتيسكاليس_داتاسيت_بويلد": "ome_zarr_models.v04.multiscales.Dataset.build",
    "وم_زار_موديلس_ف_04_مولتيسكاليس_مولتيسكال": "ome_zarr_models.v04.multiscales.Multiscale",
    "وم_زار_موديلس_ف_04_مولتيسكاليس_مولتيسكال_إلى_فيرسيون": "ome_zarr_models.v04.multiscales.Multiscale.to_version",
    "وم_زار_موديلس_ف_04_هكس_HCS": "ome_zarr_models.v04.hcs.HCS",
    "وم_زار_موديلس_ف_04_هكس_HCS_اترس": "ome_zarr_models.v04.hcs.HCSAttrs",
    "وم_زار_موديلس_ف_04_هكس_HCS_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v04.hcs.HCSAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_04_هكس_HCS_جلب_ويل_جمّع": "ome_zarr_models.v04.hcs.HCS.get_well_group",
    "وم_زار_موديلس_ف_04_هكس_HCS_فروم_زار": "ome_zarr_models.v04.hcs.HCS.from_zarr",
    "وم_زار_موديلس_ف_04_هكس_أساس_جراوبف_04_HCS_اترس": "ome_zarr_models.v04.hcs.BaseGroupv04[HCSAttrs]",
    "وم_زار_موديلس_ف_04_ويل_أساس_جراوبف_04_ويل_اترس": "ome_zarr_models.v04.well.BaseGroupv04[WellAttrs]",
    "وم_زار_موديلس_ف_04_ويل_أنواع_ويل_ميتا": "ome_zarr_models.v04.well_types.WellMeta",
    "وم_زار_موديلس_ف_04_ويل_ويل": "ome_zarr_models.v04.well.Well",
    "وم_زار_موديلس_ف_04_ويل_ويل_اترس": "ome_zarr_models.v04.well.WellAttrs",
    "وم_زار_موديلس_ف_04_ويل_ويل_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v04.well.WellAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_04_ويل_ويل_جلب_يماج": "ome_zarr_models.v04.well.Well.get_image",
    "وم_زار_موديلس_ف_04_ويل_ويل_فروم_زار": "ome_zarr_models.v04.well.Well.from_zarr",
    "وم_زار_موديلس_ف_04_يماج_أساس_جراوبف_04_يماج_اترس": "ome_zarr_models.v04.image.BaseGroupv04[ImageAttrs]",
    "وم_زار_موديلس_ف_04_يماج_لابيل_أساس_جراوبف_04_يماج_لابيل_اترس": "ome_zarr_models.v04.image_label.BaseGroupv04[ImageLabelAttrs]",
    "وم_زار_موديلس_ف_04_يماج_لابيل_أنواع_لابيل": "ome_zarr_models.v04.image_label_types.Label",
    "وم_زار_موديلس_ف_04_يماج_لابيل_يماج_لابيل": "ome_zarr_models.v04.image_label.ImageLabel",
    "وم_زار_موديلس_ف_04_يماج_لابيل_يماج_لابيل_اترس": "ome_zarr_models.v04.image_label.ImageLabelAttrs",
    "وم_زار_موديلس_ف_04_يماج_لابيل_يماج_لابيل_فروم_زار": "ome_zarr_models.v04.image_label.ImageLabel.from_zarr",
    "وم_زار_موديلس_ف_04_يماج_يماج": "ome_zarr_models.v04.image.Image",
    "وم_زار_موديلس_ف_04_يماج_يماج_اترس": "ome_zarr_models.v04.image.ImageAttrs",
    "وم_زار_موديلس_ف_04_يماج_يماج_اترس_جلب_اري_باثس": "ome_zarr_models.v04.image.ImageAttrs.get_array_paths",
    "وم_زار_موديلس_ف_04_يماج_يماج_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v04.image.ImageAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_04_يماج_يماج_جديد": "ome_zarr_models.v04.image.Image.new",
    "وم_زار_موديلس_ف_04_يماج_يماج_فروم_زار": "ome_zarr_models.v04.image.Image.from_zarr",
    "وم_زار_موديلس_ف_05_أساس_أساس_OME_اترس": "ome_zarr_models.v05.base.BaseOMEAttrs",
    "وم_زار_موديلس_ف_05_أساس_أساس_جراوبف_05": "ome_zarr_models.v05.base.BaseGroupv05",
    "وم_زار_موديلس_ف_05_أساس_أساس_جراوبف_05_فروم_زار": "ome_zarr_models.v05.base.BaseGroupv05.from_zarr",
    "وم_زار_موديلس_ف_05_أساس_أساس_زار_اترس": "ome_zarr_models.v05.base.BaseZarrAttrs",
    "وم_زار_موديلس_ف_05_اكسيس_اكسيس": "ome_zarr_models.v05.axes.Axis",
    "وم_زار_موديلس_ف_05_بلات_بلات": "ome_zarr_models.v05.plate.Plate",
    "وم_زار_موديلس_ف_05_بلات_بلات_تشيك_فيرسيون_جيفين": "ome_zarr_models.v05.plate.Plate.check_version_given",
    "وم_زار_موديلس_ف_05_بيوفورماتس_2_راو_أساس_جراوبف_05_بيو_فورماتس_2_راو_اترس": "ome_zarr_models.v05.bioformats2raw.BaseGroupv05[BioFormats2RawAttrs]",
    "وم_زار_موديلس_ف_05_بيوفورماتس_2_راو_بيو_فورماتس_2_راو": "ome_zarr_models.v05.bioformats2raw.BioFormats2Raw",
    "وم_زار_موديلس_ف_05_بيوفورماتس_2_راو_بيو_فورماتس_2_راو_اترس": "ome_zarr_models.v05.bioformats2raw.BioFormats2RawAttrs",
    "وم_زار_موديلس_ف_05_بيوفورماتس_2_راو_بيو_فورماتس_2_راو_فروم_زار": "ome_zarr_models.v05.bioformats2raw.BioFormats2Raw.from_zarr",
    "وم_زار_موديلس_ف_05_لابيلس_أساس_جراوبف_05_لابيلس_اترس": "ome_zarr_models.v05.labels.BaseGroupv05[LabelsAttrs]",
    "وم_زار_موديلس_ف_05_لابيلس_لابيلس": "ome_zarr_models.v05.labels.Labels",
    "وم_زار_موديلس_ف_05_لابيلس_لابيلس_اترس": "ome_zarr_models.v05.labels.LabelsAttrs",
    "وم_زار_موديلس_ف_05_لابيلس_لابيلس_جلب_يماج_لابيلس_جمّع": "ome_zarr_models.v05.labels.Labels.get_image_labels_group",
    "وم_زار_موديلس_ف_05_لابيلس_لابيلس_فروم_زار": "ome_zarr_models.v05.labels.Labels.from_zarr",
    "وم_زار_موديلس_ف_05_مولتيسكاليس_داتاسيت": "ome_zarr_models.v05.multiscales.Dataset",
    "وم_زار_موديلس_ف_05_مولتيسكاليس_داتاسيت_بويلد": "ome_zarr_models.v05.multiscales.Dataset.build",
    "وم_زار_موديلس_ف_05_مولتيسكاليس_مولتيسكال": "ome_zarr_models.v05.multiscales.Multiscale",
    "وم_زار_موديلس_ف_05_مولتيسكاليس_مولتيسكال_إلى_فيرسيون": "ome_zarr_models.v05.multiscales.Multiscale.to_version",
    "وم_زار_موديلس_ف_05_هكس_HCS": "ome_zarr_models.v05.hcs.HCS",
    "وم_زار_موديلس_ف_05_هكس_HCS_اترس": "ome_zarr_models.v05.hcs.HCSAttrs",
    "وم_زار_موديلس_ف_05_هكس_HCS_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v05.hcs.HCSAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_05_هكس_HCS_جلب_ويل_جمّع": "ome_zarr_models.v05.hcs.HCS.get_well_group",
    "وم_زار_موديلس_ف_05_هكس_HCS_فروم_زار": "ome_zarr_models.v05.hcs.HCS.from_zarr",
    "وم_زار_موديلس_ف_05_هكس_أساس_جراوبف_05_HCS_اترس": "ome_zarr_models.v05.hcs.BaseGroupv05[HCSAttrs]",
    "وم_زار_موديلس_ف_05_ويل_أساس_جراوبف_05_ويل_اترس": "ome_zarr_models.v05.well.BaseGroupv05[WellAttrs]",
    "وم_زار_موديلس_ف_05_ويل_أنواع_ويل_ميتا": "ome_zarr_models.v05.well_types.WellMeta",
    "وم_زار_موديلس_ف_05_ويل_ويل": "ome_zarr_models.v05.well.Well",
    "وم_زار_موديلس_ف_05_ويل_ويل_اترس": "ome_zarr_models.v05.well.WellAttrs",
    "وم_زار_موديلس_ف_05_ويل_ويل_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v05.well.WellAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_05_ويل_ويل_فروم_زار": "ome_zarr_models.v05.well.Well.from_zarr",
    "وم_زار_موديلس_ف_05_يماج_أساس_جراوبف_05_يماج_اترس": "ome_zarr_models.v05.image.BaseGroupv05[ImageAttrs]",
    "وم_زار_موديلس_ف_05_يماج_لابيل_أساس_جراوبف_05_يماج_لابيل_اترس": "ome_zarr_models.v05.image_label.BaseGroupv05[ImageLabelAttrs]",
    "وم_زار_موديلس_ف_05_يماج_لابيل_أنواع_لابيل": "ome_zarr_models.v05.image_label_types.Label",
    "وم_زار_موديلس_ف_05_يماج_لابيل_يماج_لابيل": "ome_zarr_models.v05.image_label.ImageLabel",
    "وم_زار_موديلس_ف_05_يماج_لابيل_يماج_لابيل_اترس": "ome_zarr_models.v05.image_label.ImageLabelAttrs",
    "وم_زار_موديلس_ف_05_يماج_لابيل_يماج_لابيل_فروم_زار": "ome_zarr_models.v05.image_label.ImageLabel.from_zarr",
    "وم_زار_موديلس_ف_05_يماج_يماج": "ome_zarr_models.v05.image.Image",
    "وم_زار_موديلس_ف_05_يماج_يماج_اترس": "ome_zarr_models.v05.image.ImageAttrs",
    "وم_زار_موديلس_ف_05_يماج_يماج_اترس_جلب_اري_باثس": "ome_zarr_models.v05.image.ImageAttrs.get_array_paths",
    "وم_زار_موديلس_ف_05_يماج_يماج_اترس_جلب_وبتيونال_جمّع_باثس": "ome_zarr_models.v05.image.ImageAttrs.get_optional_group_paths",
    "وم_زار_موديلس_ف_05_يماج_يماج_جديد": "ome_zarr_models.v05.image.Image.new",
    "وم_زار_موديلس_ف_05_يماج_يماج_فروم_زار": "ome_zarr_models.v05.image.Image.from_zarr",
    "وم_زار_موديلس_كومون_بلات_اكويسيتيون": "ome_zarr_models.common.plate.Acquisition",
    "وم_زار_موديلس_كومون_بلات_بلات_أساس": "ome_zarr_models.common.plate.PlateBase",
    "وم_زار_موديلس_كومون_بلات_رو": "ome_zarr_models.common.plate.Row",
    "وم_زار_موديلس_كومون_بلات_كولومن": "ome_zarr_models.common.plate.Column",
    "وم_زار_موديلس_كومون_بلات_ويل_ين_بلات": "ome_zarr_models.common.plate.WellInPlate",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_اري_سبيك": "ome_zarr_models.common.validation.check_array_spec",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_اري_مسار": "ome_zarr_models.common.validation.check_array_path",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_جمّع_سبيك": "ome_zarr_models.common.validation.check_group_spec",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_جمّع_مسار": "ome_zarr_models.common.validation.check_group_path",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_طول": "ome_zarr_models.common.validation.check_length",
    "وم_زار_موديلس_كومون_فاليداتيون_تشيك_ورديريد_سكاليس": "ome_zarr_models.common.validation.check_ordered_scales",
    "وم_زار_موديلس_كومون_فاليداتيون_فريد_عناصر_فاليداتور": "ome_zarr_models.common.validation.unique_items_validator",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_ترانسفورم": "ome_zarr_models.common.coordinate_transformations.Transform",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_فيكتور_ترجمة": "ome_zarr_models.common.coordinate_transformations.VectorTranslation",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_فيكتور_ترجمة_بويلد": "ome_zarr_models.common.coordinate_transformations.VectorTranslation.build",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_فيكتور_سكال": "ome_zarr_models.common.coordinate_transformations.VectorScale",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_فيكتور_سكال_بويلد": "ome_zarr_models.common.coordinate_transformations.VectorScale.build",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_مسار_ترجمة": "ome_zarr_models.common.coordinate_transformations.PathTranslation",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_مسار_سكال": "ome_zarr_models.common.coordinate_transformations.PathScale",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_يدينتيتي": "ome_zarr_models.common.coordinate_transformations.Identity",
    "وم_زار_موديلس_كومون_وميرو_تشانيل": "ome_zarr_models.common.omero.Channel",
    "وم_زار_موديلس_كومون_وميرو_نافذة": "ome_zarr_models.common.omero.Window",
    "وم_زار_موديلس_كومون_وميرو_وميرو": "ome_zarr_models.common.omero.Omero",
    "وم_زار_موديلس_كومون_ويل_أنواع_ويل_ميتا": "ome_zarr_models.common.well_types.WellMeta",
    "وم_زار_موديلس_كومون_ويل_أنواع_ويل_ميتا_جلب_اكويسيتيون_باثس": "ome_zarr_models.common.well_types.WellMeta.get_acquisition_paths",
    "وم_زار_موديلس_كومون_ويل_أنواع_ويل_يماج": "ome_zarr_models.common.well_types.WellImage",
    "وم_زار_موديلس_كومون_ويل_ويل_جمّع_نوت_فاوند_خطأ": "ome_zarr_models.common.well.WellGroupNotFoundError",
    "وم_زار_موديلس_كومون_يماج_لابيل_أنواع_بروبيرتي": "ome_zarr_models.common.image_label_types.Property",
    "وم_زار_موديلس_كومون_يماج_لابيل_أنواع_ساورك": "ome_zarr_models.common.image_label_types.Source",
    "وم_زار_موديلس_كومون_يماج_لابيل_أنواع_كولور": "ome_zarr_models.common.image_label_types.Color",
    "وم_زار_موديلس_كومون_يماج_لابيل_أنواع_لابيل_أساس": "ome_zarr_models.common.image_label_types.LabelBase",
    "وم_زار_موديلس_يكسيبتيونس_فاليداتيون_وارنينج": "ome_zarr_models.exceptions.ValidationWarning",
}

OME_ZARR_MODELS_CONSTS = {
    "وم_زار_موديلس_TYPE_تشيكينج": "ome_zarr_models.TYPE_CHECKING",
    "وم_زار_موديلس_أساس_TYPE_تشيكينج": "ome_zarr_models.base.TYPE_CHECKING",
    "وم_زار_موديلس_ف_04_لابيلس_TYPE_تشيكينج": "ome_zarr_models.v04.labels.TYPE_CHECKING",
    "وم_زار_موديلس_ف_04_مولتيسكاليس_TYPE_تشيكينج": "ome_zarr_models.v04.multiscales.TYPE_CHECKING",
    "وم_زار_موديلس_ف_04_يماج_TYPE_تشيكينج": "ome_zarr_models.v04.image.TYPE_CHECKING",
    "وم_زار_موديلس_ف_05_أساس_TYPE_تشيكينج": "ome_zarr_models.v05.base.TYPE_CHECKING",
    "وم_زار_موديلس_ف_05_لابيلس_TYPE_تشيكينج": "ome_zarr_models.v05.labels.TYPE_CHECKING",
    "وم_زار_موديلس_ف_05_مولتيسكاليس_TYPE_تشيكينج": "ome_zarr_models.v05.multiscales.TYPE_CHECKING",
    "وم_زار_موديلس_ف_05_هكس_TYPE_تشيكينج": "ome_zarr_models.v05.hcs.TYPE_CHECKING",
    "وم_زار_موديلس_كومون_فاليداتيون_TYPE_تشيكينج": "ome_zarr_models.common.validation.TYPE_CHECKING",
    "وم_زار_موديلس_كومون_كوردينات_ترانسفورماتيونس_TYPE_تشيكينج": "ome_zarr_models.common.coordinate_transformations.TYPE_CHECKING",
}

IMPORT_MODULES = ['ome_zarr_models', 'ome_zarr_models.base', 'ome_zarr_models.common.coordinate_transformations', 'ome_zarr_models.common.image_label_types', 'ome_zarr_models.common.omero', 'ome_zarr_models.common.plate', 'ome_zarr_models.common.validation', 'ome_zarr_models.common.well', 'ome_zarr_models.common.well_types', 'ome_zarr_models.exceptions', 'ome_zarr_models.v04.axes', 'ome_zarr_models.v04.base', 'ome_zarr_models.v04.bioformats2raw', 'ome_zarr_models.v04.hcs', 'ome_zarr_models.v04.image', 'ome_zarr_models.v04.image_label', 'ome_zarr_models.v04.image_label_types', 'ome_zarr_models.v04.labels', 'ome_zarr_models.v04.multiscales', 'ome_zarr_models.v04.plate', 'ome_zarr_models.v04.well', 'ome_zarr_models.v04.well_types', 'ome_zarr_models.v05.axes', 'ome_zarr_models.v05.base', 'ome_zarr_models.v05.bioformats2raw', 'ome_zarr_models.v05.hcs', 'ome_zarr_models.v05.image', 'ome_zarr_models.v05.image_label', 'ome_zarr_models.v05.image_label_types', 'ome_zarr_models.v05.labels', 'ome_zarr_models.v05.multiscales', 'ome_zarr_models.v05.plate', 'ome_zarr_models.v05.well', 'ome_zarr_models.v05.well_types']
IMPORT_CHECK = r"(?<![\w.])(?:ome_zarr_models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OME_ZARR_MODELS_HELP = [
    "# ome_zarr_models - مكتبة ome_zarr_models للغة APL",
]

_OME_ZARR_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ome_zarr_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OME_ZARR_MODELS_CONSTS:
        return OME_ZARR_MODELS_CONSTS[word]
    if word in OME_ZARR_MODELS_FUNCS:
        return OME_ZARR_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OME_ZARR_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OME_ZARR_MODELS_TOKEN.sub(_ome_zarr_models_replace, text)
