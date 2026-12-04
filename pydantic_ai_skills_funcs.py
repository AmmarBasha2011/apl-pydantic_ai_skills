"""مولّد تلقائياً — مكتبة pydantic_ai_skills لـ APL.

مكتبة pydantic_ai_skills للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_ai_skills، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_AI_SKILLS_FUNCS = {
    "بيدانتيك_ي_سكيلس_أنواع_سكيل": "pydantic_ai_skills.types.Skill",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_2": "pydantic_ai_skills.types.skill",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_ريساورك": "pydantic_ai_skills.types.Skill.resource",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_ريساورك_2": "pydantic_ai_skills.types.SkillResource",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_ريساورك_حمّل": "pydantic_ai_skills.types.SkillResource.load",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_سكريبت": "pydantic_ai_skills.types.Skill.script",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_سكريبت_2": "pydantic_ai_skills.types.SkillScript",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_سكريبت_شغّل": "pydantic_ai_skills.types.SkillScript.run",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_غلاف": "pydantic_ai_skills.types.SkillWrapper",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_غلاف_إلى_سكيل": "pydantic_ai_skills.types.SkillWrapper.to_skill",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_غلاف_ريساورك": "pydantic_ai_skills.types.SkillWrapper.resource",
    "بيدانتيك_ي_سكيلس_أنواع_سكيل_غلاف_سكريبت": "pydantic_ai_skills.types.SkillWrapper.script",
    "بيدانتيك_ي_سكيلس_أنواع_نورماليز_سكيل_اسم": "pydantic_ai_skills.types.normalize_skill_name",
    "بيدانتيك_ي_سكيلس_باكاجيس_سكيل_باكاج": "pydantic_ai_skills.packages.SkillPackage",
    "بيدانتيك_ي_سكيلس_باكاجيس_فهرس_ليبراريس": "pydantic_ai_skills.packages.index_libraries",
    "بيدانتيك_ي_سكيلس_ريجيستريس_بريفيكسيد_بريفيكسيد_ريجيستري": "pydantic_ai_skills.registries.prefixed.PrefixedRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_بريفيكسيد_بريفيكسيد_ريجيستري_تزامن": "pydantic_ai_skills.registries.prefixed.PrefixedRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_جيت_جيت_سكيلس_ريجيستري": "pydantic_ai_skills.registries.git.GitSkillsRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_جيت_جيت_سكيلس_ريجيستري_تزامن": "pydantic_ai_skills.registries.git.GitSkillsRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_جيت_جيت_سكيلس_ريجيستري_ريفيسيون": "pydantic_ai_skills.registries.git.GitSkillsRegistry.revision",
    "بيدانتيك_ي_سكيلس_ريجيستريس_جيت_جيت_كلون_خيارات": "pydantic_ai_skills.registries.git.GitCloneOptions",
    "بيدانتيك_ي_سكيلس_ريجيستريس_ريناميد_ريناميد_ريجيستري": "pydantic_ai_skills.registries.renamed.RenamedRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_ريناميد_ريناميد_ريجيستري_تزامن": "pydantic_ai_skills.registries.renamed.RenamedRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_س_3_S_3_سكيلس_ريجيستري": "pydantic_ai_skills.registries.s3.S3SkillsRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_س_3_S_3_سكيلس_ريجيستري_تزامن": "pydantic_ai_skills.registries.s3.S3SkillsRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_س_3_S_3_سكيلس_ريجيستري_ريفيسيون": "pydantic_ai_skills.registries.s3.S3SkillsRegistry.revision",
    "بيدانتيك_ي_سكيلس_ريجيستريس_غلاف_غلاف_ريجيستري": "pydantic_ai_skills.registries.wrapper.WrapperRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_غلاف_غلاف_ريجيستري_تزامن": "pydantic_ai_skills.registries.wrapper.WrapperRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_فيلتيريد_فيلتيريد_ريجيستري": "pydantic_ai_skills.registries.filtered.FilteredRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_فيلتيريد_فيلتيريد_ريجيستري_تزامن": "pydantic_ai_skills.registries.filtered.FilteredRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_كومبينيد_كومبينيد_ريجيستري": "pydantic_ai_skills.registries.combined.CombinedRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_كومبينيد_كومبينيد_ريجيستري_تزامن": "pydantic_ai_skills.registries.combined.CombinedRegistry.sync",
    "بيدانتيك_ي_سكيلس_ريجيستريس_لوكال_لوكال_سكيلس_ريجيستري": "pydantic_ai_skills.registries.local.LocalSkillsRegistry",
    "بيدانتيك_ي_سكيلس_ريجيستريس_لوكال_لوكال_سكيلس_ريجيستري_تزامن": "pydantic_ai_skills.registries.local.LocalSkillsRegistry.sync",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_لوكالساندبوكس_لوكال_ساندبوكس_سكريبت_يكسيكوتور": "pydantic_ai_skills.sandboxes.localsandbox.LocalSandboxScriptExecutor",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_لوكالساندبوكس_لوكال_ساندبوكس_سكريبت_يكسيكوتور_أغلق": "pydantic_ai_skills.sandboxes.localsandbox.LocalSandboxScriptExecutor.close",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_لوكالساندبوكس_لوكال_ساندبوكس_سكريبت_يكسيكوتور_شغّل": "pydantic_ai_skills.sandboxes.localsandbox.LocalSandboxScriptExecutor.run",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_وبينساندبوكس_افتح_ساندبوكس_سكريبت_يكسيكوتور": "pydantic_ai_skills.sandboxes.opensandbox.OpenSandboxScriptExecutor",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_وبينساندبوكس_افتح_ساندبوكس_سكريبت_يكسيكوتور_اكلوس": "pydantic_ai_skills.sandboxes.opensandbox.OpenSandboxScriptExecutor.aclose",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_وبينساندبوكس_افتح_ساندبوكس_سكريبت_يكسيكوتور_شغّل": "pydantic_ai_skills.sandboxes.opensandbox.OpenSandboxScriptExecutor.run",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي": "pydantic_ai_skills.capability.SkillsCapability",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_ابلي": "pydantic_ai_skills.capability.SkillsCapability.apply",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_جلب_تولسيت": "pydantic_ai_skills.capability.SkillsCapability.get_toolset",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_جلب_سيرياليزاتيون_اسم": "pydantic_ai_skills.capability.SkillsCapability.get_serialization_name",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_فروم_سبيك": "pydantic_ai_skills.capability.SkillsCapability.from_spec",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_فور_شغّل": "pydantic_ai_skills.capability.SkillsCapability.for_run",
    "بيدانتيك_ي_سكيلس_كابابيليتي_سكيلس_كابابيليتي_فيسيت_اند_ريبلاك": "pydantic_ai_skills.capability.SkillsCapability.visit_and_replace",
    "بيدانتيك_ي_سكيلس_لوكال_إنشاء_ملف_باسيد_ريساورك": "pydantic_ai_skills.local.create_file_based_resource",
    "بيدانتيك_ي_سكيلس_لوكال_إنشاء_ملف_باسيد_سكريبت": "pydantic_ai_skills.local.create_file_based_script",
    "بيدانتيك_ي_سكيلس_لوكال_كالابل_سكيل_سكريبت_يكسيكوتور": "pydantic_ai_skills.local.CallableSkillScriptExecutor",
    "بيدانتيك_ي_سكيلس_لوكال_كالابل_سكيل_سكريبت_يكسيكوتور_شغّل": "pydantic_ai_skills.local.CallableSkillScriptExecutor.run",
    "بيدانتيك_ي_سكيلس_لوكال_لوكال_سكيل_سكريبت_يكسيكوتور": "pydantic_ai_skills.local.LocalSkillScriptExecutor",
    "بيدانتيك_ي_سكيلس_لوكال_لوكال_سكيل_سكريبت_يكسيكوتور_شغّل": "pydantic_ai_skills.local.LocalSkillScriptExecutor.run",
    "بيدانتيك_ي_سكيلس_لوكال_ملف_باسيد_سكيل_ريساورك": "pydantic_ai_skills.local.FileBasedSkillResource",
    "بيدانتيك_ي_سكيلس_لوكال_ملف_باسيد_سكيل_ريساورك_حمّل": "pydantic_ai_skills.local.FileBasedSkillResource.load",
    "بيدانتيك_ي_سكيلس_لوكال_ملف_باسيد_سكيل_سكريبت": "pydantic_ai_skills.local.FileBasedSkillScript",
    "بيدانتيك_ي_سكيلس_لوكال_ملف_باسيد_سكيل_سكريبت_شغّل": "pydantic_ai_skills.local.FileBasedSkillScript.run",
    "بيدانتيك_ي_سكيلس_يكسيكوتورس_سكيل_سكريبت_يكسيكوتور": "pydantic_ai_skills.executors.SkillScriptExecutor",
    "بيدانتيك_ي_سكيلس_يكسيكوتورس_سكيل_سكريبت_يكسيكوتور_شغّل": "pydantic_ai_skills.executors.SkillScriptExecutor.run",
}

PYDANTIC_AI_SKILLS_CONSTS = {
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_لوكالساندبوكس_TYPE_تشيكينج": "pydantic_ai_skills.sandboxes.localsandbox.TYPE_CHECKING",
    "بيدانتيك_ي_سكيلس_ساندبوكسيس_وبينساندبوكس_TYPE_تشيكينج": "pydantic_ai_skills.sandboxes.opensandbox.TYPE_CHECKING",
    "بيدانتيك_ي_سكيلس_يكسيكوتورس_TYPE_تشيكينج": "pydantic_ai_skills.executors.TYPE_CHECKING",
}

IMPORT_MODULES = ['pydantic_ai_skills', 'pydantic_ai_skills.capability', 'pydantic_ai_skills.executors', 'pydantic_ai_skills.local', 'pydantic_ai_skills.packages', 'pydantic_ai_skills.registries.combined', 'pydantic_ai_skills.registries.filtered', 'pydantic_ai_skills.registries.git', 'pydantic_ai_skills.registries.local', 'pydantic_ai_skills.registries.prefixed', 'pydantic_ai_skills.registries.renamed', 'pydantic_ai_skills.registries.s3', 'pydantic_ai_skills.registries.wrapper', 'pydantic_ai_skills.sandboxes.localsandbox', 'pydantic_ai_skills.sandboxes.opensandbox', 'pydantic_ai_skills.types']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_ai_skills)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_AI_SKILLS_HELP = [
    "# pydantic_ai_skills - مكتبة pydantic_ai_skills للغة APL",
]

_PYDANTIC_AI_SKILLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_ai_skills_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_AI_SKILLS_CONSTS:
        return PYDANTIC_AI_SKILLS_CONSTS[word]
    if word in PYDANTIC_AI_SKILLS_FUNCS:
        return PYDANTIC_AI_SKILLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_AI_SKILLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_AI_SKILLS_TOKEN.sub(_pydantic_ai_skills_replace, text)
