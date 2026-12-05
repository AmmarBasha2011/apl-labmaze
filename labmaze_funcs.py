"""مولّد تلقائياً — مكتبة labmaze لـ APL.

مكتبة labmaze للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية labmaze، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LABMAZE_FUNCS = {
    "لابماز_أساس_أساس_ماز": "labmaze.base.BaseMaze",
    "لابماز_أساس_أساس_ماز_ريجينيرات": "labmaze.base.BaseMaze.regenerate",
    "لابماز_اسيتس_اسيتس_تيست_اسيتس_تيست": "labmaze.assets.assets_test.AssetsTest",
    "لابماز_اسيتس_اسيتس_تيست_اسيتس_تيست_تيست_يملك_سكي_تيكستوريس": "labmaze.assets.assets_test.AssetsTest.testHasSkyTextures",
    "لابماز_اسيتس_اسيتس_تيست_اسيتس_تيست_تيست_يملك_فلور_تيكستوريس": "labmaze.assets.assets_test.AssetsTest.testHasFloorTextures",
    "لابماز_اسيتس_اسيتس_تيست_اسيتس_تيست_تيست_يملك_وال_تيكستوريس": "labmaze.assets.assets_test.AssetsTest.testHasWallTextures",
    "لابماز_اسيتس_اسيتس_تيست_جلب_ملف_كونتينتس": "labmaze.assets.assets_test.get_file_contents",
    "لابماز_اسيتس_جلب_سكي_تيكستور_باثس": "labmaze.assets.get_sky_texture_paths",
    "لابماز_اسيتس_جلب_فلور_تيكستور_باثس": "labmaze.assets.get_floor_texture_paths",
    "لابماز_اسيتس_جلب_وال_تيكستور_باثس": "labmaze.assets.get_wall_texture_paths",
    "لابماز_اسيتس_سكي_بوكس": "labmaze.assets.SkyBox",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_اسيرت_كونسيستينت_ماز": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.assert_consistent_maze",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_تيست_كوريكت_حجم": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.testCorrectSize",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_تيست_كوريكت_ينتيتي_لير": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.testCorrectEntityLayer",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_تيست_كونسيستينت_ماز_كونسترينيدوفيركونسترينيد": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.testConsistentMazeConstrainedoverconstrained",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_تيست_كونسيستينت_ماز_كونسترينيدونديركونسترينيد": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.testConsistentMazeConstrainedunderconstrained",
    "لابماز_ثابت_ماز_تيست_ثابت_ماز_ويث_عشوائي_جولس_تيست_تيست_كونسيستينت_ماز_ونكونسترينيد": "labmaze.fixed_maze_test.FixedMazeWithRandomGoalsTest.testConsistentMazeUnconstrained",
    "لابماز_ثابت_ماز_ثابت_ماز_ويث_عشوائي_جولس": "labmaze.fixed_maze.FixedMazeWithRandomGoals",
    "لابماز_ثابت_ماز_ثابت_ماز_ويث_عشوائي_جولس_ريجينيرات": "labmaze.fixed_maze.FixedMazeWithRandomGoals.regenerate",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست": "labmaze.random_maze_test.RandomMazeTest",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست_تيست_جولدين_7_كس_9_ماز": "labmaze.random_maze_test.RandomMazeTest.testGolden7x9Maze",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست_تيست_جولدين_تو_روم_9_كس_11_ماز": "labmaze.random_maze_test.RandomMazeTest.testGoldenTwoRoom9x11Maze",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست_تيست_جولدين_ماز_ريجينيراتيون": "labmaze.random_maze_test.RandomMazeTest.testGoldenMazeRegeneration",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست_تيست_ريجينيرات": "labmaze.random_maze_test.RandomMazeTest.testRegenerate",
    "لابماز_عشوائي_ماز_تيست_عشوائي_ماز_تيست_تيست_ينفاليد_ارجومينتس": "labmaze.random_maze_test.RandomMazeTest.testInvalidArguments",
    "لابماز_عشوائي_ماز_عشوائي_ماز": "labmaze.random_maze.RandomMaze",
    "لابماز_عشوائي_ماز_عشوائي_ماز_ريجينيرات": "labmaze.random_maze.RandomMaze.regenerate",
    "لابماز_نص_جريد_تيست_نص_جريد_تيست": "labmaze.text_grid_test.TextGridTest",
    "لابماز_نص_جريد_تيست_نص_جريد_تيست_تيست_اسيجنمينت": "labmaze.text_grid_test.TextGridTest.testAssignment",
    "لابماز_نص_جريد_تيست_نص_جريد_تيست_تيست_كوبينج": "labmaze.text_grid_test.TextGridTest.testCopying",
    "لابماز_نص_جريد_تيست_نص_جريد_تيست_تيست_كونستروكتيون": "labmaze.text_grid_test.TextGridTest.testConstruction",
    "لابماز_نص_جريد_نص_جريد": "labmaze.text_grid.TextGrid",
}

LABMAZE_CONSTS = {
    "لابماز_اسيتس_ROOT_DIR": "labmaze.assets.ROOT_DIR",
    "لابماز_ديفاولتس_EXTRA_كونيكتيون_بروبابيليتي": "labmaze.defaults.EXTRA_CONNECTION_PROBABILITY",
    "لابماز_ديفاولتس_HAS_DOORS": "labmaze.defaults.HAS_DOORS",
    "لابماز_ديفاولتس_MAX_ROOMS": "labmaze.defaults.MAX_ROOMS",
    "لابماز_ديفاولتس_MAX_فارياتيونس": "labmaze.defaults.MAX_VARIATIONS",
    "لابماز_ديفاولتس_RETRY_COUNT": "labmaze.defaults.RETRY_COUNT",
    "لابماز_ديفاولتس_ROOM_MAX_SIZE": "labmaze.defaults.ROOM_MAX_SIZE",
    "لابماز_ديفاولتس_ROOM_MIN_SIZE": "labmaze.defaults.ROOM_MIN_SIZE",
    "لابماز_ديفاولتس_SPAWN_COUNT": "labmaze.defaults.SPAWN_COUNT",
    "لابماز_ديفاولتس_SPAWN_TOKEN": "labmaze.defaults.SPAWN_TOKEN",
    "لابماز_ديفاولتس_سيمبليفي": "labmaze.defaults.SIMPLIFY",
    "لابماز_ديفاولتس_وبجيكت_COUNT": "labmaze.defaults.OBJECT_COUNT",
    "لابماز_ديفاولتس_وبجيكت_TOKEN": "labmaze.defaults.OBJECT_TOKEN",
}

IMPORT_MODULES = ['labmaze', 'labmaze.assets', 'labmaze.assets.assets_test', 'labmaze.base', 'labmaze.defaults', 'labmaze.fixed_maze', 'labmaze.fixed_maze_test', 'labmaze.random_maze', 'labmaze.random_maze_test', 'labmaze.text_grid', 'labmaze.text_grid_test']
IMPORT_CHECK = r"(?<![\w.])(?:labmaze)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LABMAZE_HELP = [
    "# labmaze - مكتبة labmaze للغة APL",
]

_LABMAZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _labmaze_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LABMAZE_CONSTS:
        return LABMAZE_CONSTS[word]
    if word in LABMAZE_FUNCS:
        return LABMAZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LABMAZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LABMAZE_TOKEN.sub(_labmaze_replace, text)
