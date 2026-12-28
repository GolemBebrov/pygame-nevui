from . import ColorPair, ColorSubTheme, ColorTheme
from nevu_ui.presentation import color

material3_light = ColorTheme(
    name="Material3 Light",
    primary=ColorSubTheme(
        (103, 80, 164), color.White,
        (234, 221, 255), (33, 0, 93),
    ),
    secondary=ColorSubTheme(
        (98, 91, 113), color.White,
        (232, 222, 248), (29, 25, 43),
    ),
    tertiary=ColorSubTheme(
        (125, 82, 96), color.White,
        (255, 216, 228), (49, 17, 29),
    ),
    error=ColorSubTheme(
        (179, 38, 30), color.White,
        (249, 222, 220), (65, 14, 11),
    ),
    background=ColorPair((255, 251, 254), (28, 27, 31)),
    surface=ColorPair((255, 251, 254), (28, 27, 31)),
    surface_variant=ColorPair((231, 224, 236), (73, 69, 79)),
    outline=(121, 116, 126),
    inverse_surface=ColorPair((49, 48, 51), (244, 239, 244)),
    inverse_primary=(208, 188, 255),
)
programmer_art_dark = ColorTheme(
    name="Programmer Art Dark",
    primary=ColorSubTheme(
        (85, 136, 255), color.Blank,
        color.Navy, (166, 202, 240),
    ),
    secondary=ColorSubTheme(
        (0, 192, 192), color.Blank,
        (0, 64, 64), (184, 228, 228),
    ),
    tertiary=ColorSubTheme(
        (204, 102, 204), color.Blank,
        (64, 0, 64), (248, 224, 248),
    ),
    error=ColorSubTheme(
        (255, 85, 85), color.Blank,
        (80, 0, 0), (255, 204, 204),
    ),
    background=ColorPair((16, 16, 16), (240, 240, 240)),
    surface=ColorPair((32, 32, 32), (240, 240, 240)),
    surface_variant=ColorPair((64, 64, 64), (240, 240, 240)),
    outline=color.Gray,
    inverse_surface=ColorPair((240, 240, 240), color.Blank),
    inverse_primary=(0, 112, 232),
)
material3_dark = ColorTheme(
    name="Material3 Dark",
    primary=ColorSubTheme(
        (208, 188, 255), (56, 30, 114),
        (79, 55, 139), (234, 221, 255),
    ),
    secondary=ColorSubTheme(
        (204, 194, 220), (51, 45, 65),
        (74, 68, 88), (232, 222, 248),
    ),
    tertiary=ColorSubTheme(
        (239, 184, 200), (75, 34, 52),
        (100, 57, 72), (255, 216, 228),
    ),
    error=ColorSubTheme(
        (242, 184, 181), (96, 20, 16),
        (140, 29, 24), (249, 222, 220),
    ),
    background=ColorPair((28, 27, 31), (230, 225, 229)),
    surface=ColorPair((28, 27, 31), (230, 225, 229)),
    surface_variant=ColorPair((73, 69, 79), (202, 196, 208)),
    outline=(147, 143, 153),
    inverse_surface=ColorPair((230, 225, 229), (49, 48, 51)),
    inverse_primary=(103, 80, 164),
)
programmer_art = ColorTheme(
    name="Programmer Art",
    primary=ColorSubTheme(
        color.Navy, color.White,
        (166, 202, 240), color.White,
    ),
    secondary=ColorSubTheme(
        color.Teal, color.White,
        (184, 228, 228), color.Black,
    ),
    tertiary=ColorSubTheme(
        (128, 0, 128), color.White,
        (232, 204, 232), color.Black,
    ),
    error=ColorSubTheme(
        (192, 0, 0), color.White,
        (255, 204, 204), color.Black,
    ),
    background=ColorPair((240, 240, 240), color.Black),
    surface=ColorPair(color.Silver, color.Black),
    surface_variant=ColorPair((223, 223, 223), color.Black),
    outline=(102, 102, 102),
    inverse_surface=ColorPair(color.Black, color.White),
    inverse_primary=(166, 202, 240),
)
material3_blue = ColorTheme(
    name="Material3 Blue Dark",
    primary=ColorSubTheme(
        (168, 199, 250), (15, 48, 84),
        (30, 73, 118), (215, 227, 255),
    ),
    secondary=ColorSubTheme(
        (164, 203, 221), (14, 50, 64),
        (36, 75, 91), (194, 232, 250),
    ),
    tertiary=ColorSubTheme(
        (208, 188, 255), (56, 30, 114),
        (79, 55, 139), (234, 221, 255),
    ),
    error=ColorSubTheme(
        (255, 180, 171), (105, 0, 5),
        (147, 0, 10), (255, 218, 214),
    ),
    background=ColorPair((26, 28, 30), (227, 226, 230)),
    surface=ColorPair((26, 28, 30), (227, 226, 230)),
    surface_variant=ColorPair((67, 71, 78), (195, 198, 207)),
    outline=(141, 145, 153),
    inverse_surface=ColorPair((227, 226, 230), (47, 48, 51)),
    inverse_primary=(10, 85, 168),
)
material3_green = ColorTheme(
    name="Material3 Green Dark",
    primary=ColorSubTheme(
        (138, 216, 176), (0, 56, 34),
        (0, 81, 51), (165, 245, 204),
    ),
    secondary=ColorSubTheme(
        (181, 204, 186), (33, 53, 38),
        (55, 75, 59), (209, 232, 213),
    ),
    tertiary=ColorSubTheme(
        (164, 205, 219), (7, 53, 64),
        (36, 76, 88), (191, 233, 248),
    ),
    error=ColorSubTheme(
        (255, 180, 171), (105, 0, 5),
        (147, 0, 10), (255, 218, 214),
    ),
    background=ColorPair((26, 28, 27), (226, 227, 223)),
    surface=ColorPair((26, 28, 27), (226, 227, 223)),
    surface_variant=ColorPair((66, 73, 64), (194, 200, 189)),
    outline=(140, 147, 136),
    inverse_surface=ColorPair((226, 227, 223), (47, 49, 47)),
    inverse_primary=(0, 108, 70),
)
material3_orange = ColorTheme(
    name="Material3 Orange Dark",
    primary=ColorSubTheme(
        (255, 183, 124), (80, 43, 0),
        (112, 59, 0), (255, 220, 190),
    ),
    secondary=ColorSubTheme(
        (227, 193, 165), (66, 44, 25),
        (90, 66, 45), (255, 221, 191),
    ),
    tertiary=ColorSubTheme(
        (205, 206, 165), (51, 51, 19),
        (74, 74, 39), (232, 234, 191),
    ),
    error=ColorSubTheme(
        (255, 180, 171), (105, 0, 5),
        (147, 0, 10), (255, 218, 214),
    ),
    background=ColorPair((31, 27, 24), (234, 225, 221)),
    surface=ColorPair((31, 27, 24), (234, 225, 221)),
    surface_variant=ColorPair((82, 68, 59), (215, 194, 182)),
    outline=(159, 141, 130),
    inverse_surface=ColorPair((234, 225, 221), (50, 47, 44)),
    inverse_primary=(143, 78, 0),
)
material3_teal = ColorTheme(
    name="Material3 Teal Dark",
    primary=ColorSubTheme(
        (128, 213, 219), (0, 55, 58),
        (0, 79, 83), (158, 240, 247),
    ),
    secondary=ColorSubTheme(
        (177, 203, 206), (27, 52, 55),
        (50, 75, 78), (204, 232, 235),
    ),
    tertiary=ColorSubTheme(
        (189, 199, 236), (39, 49, 82),
        (62, 71, 106), (218, 227, 255),
    ),
    error=ColorSubTheme(
        (255, 180, 171), (105, 0, 5),
        (147, 0, 10), (255, 218, 214),
    ),
    background=ColorPair((25, 28, 29), (225, 227, 227)),
    surface=ColorPair((25, 28, 29), (225, 227, 227)),
    surface_variant=ColorPair((63, 72, 74), (191, 200, 202)),
    outline=(137, 146, 148),
    inverse_surface=ColorPair((225, 227, 227), (46, 49, 49)),
    inverse_primary=(0, 106, 111),
)
one_dark = ColorTheme(
    name="Atom One Dark",
    primary=ColorSubTheme(
        (97, 175, 239), (40, 44, 52),
        (33, 56, 77), (209, 233, 255),
    ),
    secondary=ColorSubTheme(
        (198, 120, 221), (40, 44, 52),
        (65, 40, 73), (243, 218, 251),
    ),
    tertiary=ColorSubTheme(
        (152, 195, 121), (40, 44, 52),
        (42, 60, 33), (224, 245, 209),
    ),
    error=ColorSubTheme(
        (224, 108, 117), (30, 20, 22),
        (80, 30, 35), (255, 214, 218),
    ),
    background=ColorPair((40, 44, 52), (171, 178, 191)),
    surface=ColorPair((33, 37, 43), (171, 178, 191)),
    surface_variant=ColorPair((44, 50, 60), (171, 178, 191)),
    outline=(92, 99, 112),
    inverse_surface=ColorPair((171, 178, 191), (40, 44, 52)),
    inverse_primary=(97, 175, 239),
)
one_light = ColorTheme(
    name="Atom One Light",
    primary=ColorSubTheme(
        (44, 98, 216), color.White,
        (220, 234, 255), (16, 48, 128),
    ),
    secondary=ColorSubTheme(
        (148, 28, 146), color.White,
        (248, 220, 248), (68, 10, 67),
    ),
    tertiary=ColorSubTheme(
        (46, 125, 45), color.White,
        (220, 245, 220), (15, 60, 15),
    ),
    error=ColorSubTheme(
        (205, 52, 40), color.White,
        (255, 225, 222), (92, 16, 10),
    ),
    background=ColorPair((250, 250, 250), (56, 58, 66)),
    surface=ColorPair((240, 240, 241), (56, 58, 66)),
    surface_variant=ColorPair((229, 230, 232), (105, 108, 117)),
    outline=(160, 161, 167),
    inverse_surface=ColorPair((56, 58, 66), (250, 250, 250)),
    inverse_primary=(44, 98, 216),
)
monokai_pro = ColorTheme(
    name="Monokai Pro",
    primary=ColorSubTheme(
        (255, 216, 102), (45, 42, 46),
        (80, 65, 25), (255, 236, 179),
    ),
    secondary=ColorSubTheme(
        (120, 220, 232), (45, 42, 46),
        (30, 65, 70), (205, 245, 250),
    ),
    tertiary=ColorSubTheme(
        (171, 157, 242), (45, 42, 46),
        (55, 48, 85), (230, 222, 255),
    ),
    error=ColorSubTheme(
        (255, 97, 136), (45, 42, 46),
        (85, 25, 40), (255, 205, 218),
    ),
    background=ColorPair((45, 42, 46), (252, 252, 250)),
    surface=ColorPair((34, 31, 34), (252, 252, 250)),
    surface_variant=ColorPair((64, 60, 65), (193, 192, 192)),
    outline=(114, 112, 114),
    inverse_surface=ColorPair((252, 252, 250), (45, 42, 46)),
    inverse_primary=(255, 216, 102),
)
rose_pine = ColorTheme(
    name="Rosé Pine",
    primary=ColorSubTheme(
        (196, 167, 231), (25, 23, 36),
        (65, 52, 82), (235, 220, 252),
    ),
    secondary=ColorSubTheme(
        (235, 188, 186), (25, 23, 36),
        (75, 50, 50), (250, 225, 224),
    ),
    tertiary=ColorSubTheme(
        (156, 207, 216), (25, 23, 36),
        (42, 65, 70), (215, 242, 247),
    ),
    error=ColorSubTheme(
        (235, 111, 146), (25, 23, 36),
        (80, 28, 45), (255, 205, 220),
    ),
    background=ColorPair((25, 23, 36), (224, 222, 244)),
    surface=ColorPair((31, 29, 46), (224, 222, 244)),
    surface_variant=ColorPair((38, 35, 58), (144, 140, 170)),
    outline=(110, 106, 134),
    inverse_surface=ColorPair((224, 222, 244), (25, 23, 36)),
    inverse_primary=(196, 167, 231),
)
rose_pine_dawn = ColorTheme(
    name="Rosé Pine Dawn",
    primary=ColorSubTheme(
        (118, 93, 145), color.White,
        (235, 225, 248), (55, 38, 75),
    ),
    secondary=ColorSubTheme(
        (165, 80, 104), color.White,
        (250, 225, 232), (75, 25, 40),
    ),
    tertiary=ColorSubTheme(
        (46, 116, 128), color.White,
        (215, 240, 245), (15, 50, 58),
    ),
    error=ColorSubTheme(
        (170, 55, 85), color.White,
        (250, 220, 225), (80, 20, 35),
    ),
    background=ColorPair((250, 244, 237), (87, 82, 121)),
    surface=ColorPair((255, 253, 251), (87, 82, 121)),
    surface_variant=ColorPair((242, 233, 222), (121, 117, 147)),
    outline=(152, 147, 165),
    inverse_surface=ColorPair((87, 82, 121), (250, 244, 237)),
    inverse_primary=(118, 93, 145),
)
kanagawa_wave = ColorTheme(
    name="Kanagawa Wave",
    primary=ColorSubTheme(
        (126, 156, 216), (31, 31, 40),
        (42, 58, 88), (210, 226, 255),
    ),
    secondary=ColorSubTheme(
        (149, 127, 184), (31, 31, 40),
        (52, 45, 68), (225, 212, 245),
    ),
    tertiary=ColorSubTheme(
        (118, 148, 106), (31, 31, 40),
        (40, 58, 38), (205, 235, 195),
    ),
    error=ColorSubTheme(
        (195, 64, 67), (255, 252, 245),
        (78, 28, 30), (255, 200, 202),
    ),
    background=ColorPair((31, 31, 40), (220, 215, 186)),
    surface=ColorPair((22, 22, 29), (220, 215, 186)),
    surface_variant=ColorPair((42, 42, 55), (197, 194, 174)),
    outline=(114, 113, 105),
    inverse_surface=ColorPair((220, 215, 186), (31, 31, 40)),
    inverse_primary=(126, 156, 216),
)
kanagawa_lotus = ColorTheme(
    name="Kanagawa Lotus",
    primary=ColorSubTheme(
        (77, 105, 155), color.White,
        (220, 232, 252), (25, 42, 75),
    ),
    secondary=ColorSubTheme(
        (98, 94, 122), color.White,
        (230, 228, 240), (35, 32, 50),
    ),
    tertiary=ColorSubTheme(
        (65, 105, 62), color.White,
        (222, 240, 220), (24, 48, 22),
    ),
    error=ColorSubTheme(
        (185, 45, 65), color.White,
        (255, 220, 225), (80, 15, 25),
    ),
    background=ColorPair((242, 236, 222), (84, 84, 109)),
    surface=ColorPair((248, 244, 233), (84, 84, 109)),
    surface_variant=ColorPair((229, 222, 206), (113, 110, 131)),
    outline=(160, 154, 142),
    inverse_surface=ColorPair((84, 84, 109), (242, 236, 222)),
    inverse_primary=(77, 105, 155),
)
everforest_dark = ColorTheme(
    name="Everforest Dark",
    primary=ColorSubTheme(
        (167, 192, 128), (45, 53, 59),
        (55, 75, 48), (215, 238, 185),
    ),
    secondary=ColorSubTheme(
        (127, 187, 179), (45, 53, 59),
        (45, 72, 70), (195, 238, 232),
    ),
    tertiary=ColorSubTheme(
        (219, 188, 127), (45, 53, 59),
        (78, 65, 40), (248, 228, 185),
    ),
    error=ColorSubTheme(
        (230, 126, 128), (45, 53, 59),
        (85, 38, 40), (255, 210, 212),
    ),
    background=ColorPair((45, 53, 59), (211, 198, 170)),
    surface=ColorPair((52, 63, 68), (211, 198, 170)),
    surface_variant=ColorPair((61, 72, 77), (180, 170, 145)),
    outline=(122, 132, 120),
    inverse_surface=ColorPair((211, 198, 170), (45, 53, 59)),
    inverse_primary=(167, 192, 128),
)
everforest_light = ColorTheme(
    name="Everforest Light",
    primary=ColorSubTheme(
        (102, 122, 0), color.White,
        (235, 245, 205), (45, 55, 0),
    ),
    secondary=ColorSubTheme(
        (42, 120, 160), color.White,
        (215, 240, 252), (10, 48, 70),
    ),
    tertiary=ColorSubTheme(
        (145, 98, 0), color.White,
        (255, 240, 200), (75, 50, 0),
    ),
    error=ColorSubTheme(
        (205, 50, 45), color.White,
        (255, 225, 224), (95, 18, 16),
    ),
    background=ColorPair((253, 246, 227), (92, 106, 114)),
    surface=ColorPair((244, 240, 217), (92, 106, 114)),
    surface_variant=ColorPair((230, 225, 200), (92, 106, 114)),
    outline=(165, 160, 140),
    inverse_surface=ColorPair((92, 106, 114), (253, 246, 227)),
    inverse_primary=(102, 122, 0),
)
ayu_mirage = ColorTheme(
    name="Ayu Mirage",
    primary=ColorSubTheme(
        (255, 204, 102), (31, 36, 48),
        (75, 60, 32), (255, 232, 175),
    ),
    secondary=ColorSubTheme(
        (92, 207, 230), (31, 36, 48),
        (28, 62, 70), (195, 242, 250),
    ),
    tertiary=ColorSubTheme(
        (212, 191, 255), (31, 36, 48),
        (65, 55, 85), (238, 228, 255),
    ),
    error=ColorSubTheme(
        (242, 135, 121), (31, 36, 48),
        (80, 35, 32), (255, 215, 210),
    ),
    background=ColorPair((31, 36, 48), (204, 202, 194)),
    surface=ColorPair((36, 41, 54), (204, 202, 194)),
    surface_variant=ColorPair((47, 53, 69), (190, 190, 190)),
    outline=(108, 115, 130),
    inverse_surface=ColorPair((204, 202, 194), (31, 36, 48)),
    inverse_primary=(255, 204, 102),
)
ayu_light = ColorTheme(
    name="Ayu Light",
    primary=ColorSubTheme(
        (195, 85, 15), color.White,
        (255, 230, 212), (90, 42, 10),
    ),
    secondary=ColorSubTheme(
        (22, 115, 180), color.White,
        (218, 238, 255), (12, 52, 85),
    ),
    tertiary=ColorSubTheme(
        (82, 120, 0), color.White,
        (232, 248, 190), (42, 60, 0),
    ),
    error=ColorSubTheme(
        (210, 45, 35), color.White,
        (255, 224, 222), (92, 20, 16),
    ),
    background=ColorPair((250, 250, 250), (92, 97, 102)),
    surface=ColorPair((243, 244, 245), (92, 97, 102)),
    surface_variant=ColorPair((230, 232, 235), (92, 97, 102)),
    outline=(175, 180, 185),
    inverse_surface=ColorPair((92, 97, 102), (250, 250, 250)),
    inverse_primary=(195, 85, 15),
)
catppuccin_latte = ColorTheme(
    name="Catppuccin Latte",
    primary=ColorSubTheme(
        (136, 57, 239), color.White,
        (234, 221, 255), (28, 0, 80),
    ),
    secondary=ColorSubTheme(
        (234, 118, 203), (76, 79, 105),
        (255, 216, 240), (76, 79, 105),
    ),
    tertiary=ColorSubTheme(
        (30, 102, 245), color.White,
        (218, 230, 255), (0, 37, 105),
    ),
    error=ColorSubTheme(
        (210, 15, 57), color.White,
        (249, 222, 220), (65, 0, 10),
    ),
    background=ColorPair((239, 241, 245), (76, 79, 105)),
    surface=ColorPair((204, 208, 218), (76, 79, 105)),
    surface_variant=ColorPair((220, 224, 232), (92, 95, 119)),
    outline=(156, 160, 176),
    inverse_surface=ColorPair((49, 50, 68), (239, 241, 245)),
    inverse_primary=(186, 187, 241),
)
catppuccin_mocha = ColorTheme(
    name="Catppuccin Mocha",
    primary=ColorSubTheme(
        (203, 166, 247), (30, 30, 46),
        (70, 48, 119), (220, 189, 255),
    ),
    secondary=ColorSubTheme(
        (245, 194, 231), (49, 50, 68),
        (90, 60, 80), (248, 208, 238),
    ),
    tertiary=ColorSubTheme(
        (137, 220, 235), (30, 30, 46),
        (40, 90, 100), (180, 240, 250),
    ),
    error=ColorSubTheme(
        (243, 139, 168), (49, 50, 68),
        (140, 27, 23), (249, 222, 220),
    ),
    background=ColorPair((30, 30, 46), (205, 214, 244)),
    surface=ColorPair((49, 50, 68), (205, 214, 244)),
    surface_variant=ColorPair((88, 91, 112), (205, 214, 244)),
    outline=(147, 153, 178),
    inverse_surface=ColorPair((205, 214, 244), (49, 50, 68)),
    inverse_primary=(137, 180, 250),
)
github_light = ColorTheme(
    name="GitHub Light",
    primary=ColorSubTheme(
        (9, 105, 218), color.White,
        (221, 235, 252), (0, 28, 58),
    ),
    secondary=ColorSubTheme(
        (110, 118, 129), color.White,
        (232, 234, 237), (36, 41, 47),
    ),
    tertiary=ColorSubTheme(
        (47, 129, 34), color.White,
        (216, 243, 212), (0, 33, 4),
    ),
    error=ColorSubTheme(
        (207, 34, 46), color.White,
        (255, 218, 220), (65, 0, 5),
    ),
    background=ColorPair(color.White, (31, 35, 40)),
    surface=ColorPair((246, 248, 250), (31, 35, 40)),
    surface_variant=ColorPair((234, 238, 242), (87, 96, 106)),
    outline=(208, 215, 222),
    inverse_surface=ColorPair((31, 35, 40), (240, 246, 252)),
    inverse_primary=(88, 166, 255),
)
github_dark = ColorTheme(
    name="GitHub Dark",
    primary=ColorSubTheme(
        (88, 166, 255), (13, 17, 23),
        (21, 53, 94), (221, 235, 252),
    ),
    secondary=ColorSubTheme(
        (139, 148, 158), (13, 17, 23),
        (52, 58, 67), (232, 234, 237),
    ),
    tertiary=ColorSubTheme(
        (63, 185, 80), (13, 17, 23),
        (15, 61, 23), (216, 243, 212),
    ),
    error=ColorSubTheme(
        (248, 131, 131), (13, 17, 23),
        (114, 21, 24), (255, 218, 220),
    ),
    background=ColorPair((13, 17, 23), (201, 209, 217)),
    surface=ColorPair((22, 27, 34), (201, 209, 217)),
    surface_variant=ColorPair((33, 38, 45), (139, 148, 158)),
    outline=(48, 54, 61),
    inverse_surface=ColorPair((201, 209, 217), (13, 17, 23)),
    inverse_primary=(9, 105, 218),
)
github_dimmed = ColorTheme(
    name="GitHub Dimmed",
    primary=ColorSubTheme(
        (83, 155, 245), (28, 33, 40),
        (33, 51, 71), (205, 217, 229),
    ),
    secondary=ColorSubTheme(
        (87, 171, 90), (28, 33, 40),
        (28, 61, 35), (205, 217, 229),
    ),
    tertiary=ColorSubTheme(
        (118, 131, 144), (28, 33, 40),
        (45, 51, 59), (173, 186, 199),
    ),
    error=ColorSubTheme(
        (244, 112, 103), (28, 33, 40),
        (76, 35, 33), (255, 219, 218),
    ),
    background=ColorPair((34, 39, 46), (173, 186, 199)),
    surface=ColorPair((28, 33, 40), (173, 186, 199)),
    surface_variant=ColorPair((45, 51, 59), (173, 186, 199)),
    outline=(68, 76, 86),
    inverse_surface=ColorPair((173, 186, 199), (28, 33, 40)),
    inverse_primary=(83, 155, 245),
)
github_high_contrast = ColorTheme(
    name="GitHub High Contrast",
    primary=ColorSubTheme(
        (64, 158, 255), (1, 4, 9),
        (10, 40, 80), (220, 240, 255),
    ),
    secondary=ColorSubTheme(
        (63, 185, 80), (1, 4, 9),
        (20, 70, 30), (220, 255, 220),
    ),
    tertiary=ColorSubTheme(
        (240, 246, 252), (1, 4, 9),
        (48, 54, 61), color.White,
    ),
    error=ColorSubTheme(
        (255, 107, 107), (1, 4, 9),
        (100, 10, 10), (255, 200, 200),
    ),
    background=ColorPair((1, 4, 9), color.White),
    surface=ColorPair((10, 12, 16), color.White),
    surface_variant=ColorPair((33, 38, 45), (240, 246, 252)),
    outline=(126, 134, 144),
    inverse_surface=ColorPair(color.White, (1, 4, 9)),
    inverse_primary=(9, 105, 218),
)
tokyo_night = ColorTheme(
    name="Tokyo Night",
    primary=ColorSubTheme(
        (122, 162, 247), (26, 27, 38),
        (61, 89, 161), (192, 202, 245),
    ),
    secondary=ColorSubTheme(
        (187, 154, 247), (26, 27, 38),
        (52, 59, 88), (219, 203, 245),
    ),
    tertiary=ColorSubTheme(
        (115, 218, 202), (26, 27, 38),
        (36, 68, 84), (167, 254, 235),
    ),
    error=ColorSubTheme(
        (247, 118, 142), (26, 27, 38),
        (90, 30, 45), (255, 189, 189),
    ),
    background=ColorPair((26, 27, 38), (192, 202, 245)),
    surface=ColorPair((36, 40, 59), (192, 202, 245)),
    surface_variant=ColorPair((52, 59, 88), (169, 177, 214)),
    outline=(68, 75, 106),
    inverse_surface=ColorPair((192, 202, 245), (26, 27, 38)),
    inverse_primary=(122, 162, 247),
)
dracula = ColorTheme(
    name="Dracula",
    primary=ColorSubTheme(
        (189, 147, 249), (40, 42, 54),
        (74, 55, 106), (216, 189, 255),
    ),
    secondary=ColorSubTheme(
        (255, 121, 198), (40, 42, 54),
        (90, 42, 70), (255, 184, 225),
    ),
    tertiary=ColorSubTheme(
        (139, 233, 253), (40, 42, 54),
        (45, 85, 95), (165, 245, 255),
    ),
    error=ColorSubTheme(
        (255, 85, 85), (40, 42, 54),
        (90, 35, 35), (255, 180, 180),
    ),
    background=ColorPair((40, 42, 54), (248, 248, 242)),
    surface=ColorPair((68, 71, 90), (248, 248, 242)),
    surface_variant=ColorPair((57, 59, 73), (189, 147, 249)),
    outline=(98, 114, 164),
    inverse_surface=ColorPair((248, 248, 242), (40, 42, 54)),
    inverse_primary=(189, 147, 249),
)
nord_dark = ColorTheme(
    name="Nord",
    primary=ColorSubTheme(
        (136, 192, 208), (46, 52, 64),
        (46, 75, 105), (236, 239, 244),
    ),
    secondary=ColorSubTheme(
        (129, 161, 193), (46, 52, 64),
        (67, 76, 94), (216, 222, 233),
    ),
    tertiary=ColorSubTheme(
        (143, 188, 187), (46, 52, 64),
        (59, 66, 82), (229, 233, 240),
    ),
    error=ColorSubTheme(
        (191, 97, 106), (46, 52, 64),
        (110, 52, 58), (236, 239, 244),
    ),
    background=ColorPair((46, 52, 64), (216, 222, 233)),
    surface=ColorPair((59, 66, 82), (229, 233, 240)),
    surface_variant=ColorPair((67, 76, 94), (216, 222, 233)),
    outline=(76, 86, 106),
    inverse_surface=ColorPair((216, 222, 233), (46, 52, 64)),
    inverse_primary=(136, 192, 208),
)
gruvbox_dark = ColorTheme(
    name="Gruvbox Dark",
    primary=ColorSubTheme(
        (131, 165, 152), (40, 40, 40),
        (50, 75, 76), (235, 219, 178),
    ),
    secondary=ColorSubTheme(
        (250, 189, 47), (40, 40, 40),
        (102, 92, 84), (251, 241, 199),
    ),
    tertiary=ColorSubTheme(
        (211, 134, 155), (40, 40, 40),
        (80, 55, 68), (235, 219, 178),
    ),
    error=ColorSubTheme(
        (251, 73, 52), (40, 40, 40),
        (100, 30, 25), (251, 241, 199),
    ),
    background=ColorPair((40, 40, 40), (235, 219, 178)),
    surface=ColorPair((60, 56, 54), (235, 219, 178)),
    surface_variant=ColorPair((80, 73, 69), (189, 174, 147)),
    outline=(124, 111, 100),
    inverse_surface=ColorPair((235, 219, 178), (40, 40, 40)),
    inverse_primary=(131, 165, 152),
)
gruvbox_light = ColorTheme(
    name="Gruvbox Light",
    primary=ColorSubTheme(
        (7, 102, 120), (251, 241, 199),
        (211, 222, 194), (40, 40, 40),
    ),
    secondary=ColorSubTheme(
        (181, 118, 20), (251, 241, 199),
        (254, 225, 168), (40, 40, 40),
    ),
    tertiary=ColorSubTheme(
        (143, 63, 113), (251, 241, 199),
        (241, 203, 216), (40, 40, 40),
    ),
    error=ColorSubTheme(
        (157, 0, 6), (251, 241, 199),
        (252, 195, 193), (40, 40, 40),
    ),
    background=ColorPair((251, 241, 199), (60, 56, 54)),
    surface=ColorPair((235, 219, 178), (60, 56, 54)),
    surface_variant=ColorPair((213, 196, 161), (60, 56, 54)),
    outline=(168, 153, 132),
    inverse_surface=ColorPair((60, 56, 54), (251, 241, 199)),
    inverse_primary=(7, 102, 120),
)
solarized_dark = ColorTheme(
    name="Solarized Dark",
    primary=ColorSubTheme(
        (38, 139, 210), (0, 43, 54),
        (7, 54, 66), (147, 161, 161),
    ),
    secondary=ColorSubTheme(
        (42, 161, 152), (0, 43, 54),
        (7, 54, 66), (131, 148, 150),
    ),
    tertiary=ColorSubTheme(
        (181, 137, 0), (0, 43, 54),
        (7, 54, 66), (147, 161, 161),
    ),
    error=ColorSubTheme(
        (220, 50, 47), (0, 43, 54),
        (50, 20, 20), (253, 246, 227),
    ),
    background=ColorPair((0, 43, 54), (131, 148, 150)),
    surface=ColorPair((7, 54, 66), (147, 161, 161)),
    surface_variant=ColorPair((88, 110, 117), (238, 232, 213)),
    outline=(101, 123, 131),
    inverse_surface=ColorPair((253, 246, 227), (0, 43, 54)),
    inverse_primary=(38, 139, 210),
)
ocean_light = ColorTheme(
    name="Ocean Light",
    primary=ColorSubTheme(
        (30, 95, 145), color.White,
        (205, 230, 245), (10, 45, 75),
    ),
    secondary=ColorSubTheme(
        (32, 138, 122), color.White,
        (195, 235, 225), (5, 55, 45),
    ),
    tertiary=ColorSubTheme(
        (140, 80, 25), color.White,
        (250, 225, 195), (65, 30, 5),
    ),
    error=ColorSubTheme(
        (195, 40, 30), color.White,
        (255, 220, 215), (80, 10, 5),
    ),
    background=ColorPair(color.AliceBlue, (30, 50, 60)),
    surface=ColorPair(color.White, (30, 50, 60)),
    surface_variant=ColorPair((215, 230, 240), (60, 80, 95)),
    outline=(120, 145, 160),
    inverse_surface=ColorPair((30, 50, 60), color.AliceBlue),
    inverse_primary=(80, 165, 225),
)
synthwave_dark = ColorTheme(
    name="Synthwave Dark",
    primary=ColorSubTheme(
        (255, 42, 162), (21, 2, 53),
        (99, 0, 57), (255, 192, 220),
    ),
    secondary=ColorSubTheme(
        color.Cyan, (21, 2, 53),
        (0, 77, 77), color.Aquamarine,
    ),
    tertiary=ColorSubTheme(
        (255, 230, 0), (21, 2, 53),
        (85, 75, 0), (255, 245, 180),
    ),
    error=ColorSubTheme(
        (255, 80, 40), (21, 2, 53),
        (120, 30, 10), (255, 210, 200),
    ),
    background=ColorPair((21, 2, 53), color.Lavender),
    surface=ColorPair((36, 17, 68), color.Lavender),
    surface_variant=ColorPair(color.DarkSlateBlue, color.Thistle),
    outline=color.SlateBlue,
    inverse_surface=ColorPair(color.Lavender, (21, 2, 53)),
    inverse_primary=color.Magenta,
)
neon_cyber_dark = ColorTheme(
    name="Neon Cyber Dark",
    primary=ColorSubTheme(
        (191, 0, 255), color.White,
        (70, 0, 110), (235, 180, 255),
    ),
    secondary=ColorSubTheme(
        (0, 240, 255), (12, 12, 12),
        (0, 70, 90), (170, 245, 255),
    ),
    tertiary=ColorSubTheme(
        (255, 0, 180), (12, 12, 12),
        (80, 0, 50), (255, 190, 230),
    ),
    error=ColorSubTheme(
        (255, 50, 70), (12, 12, 12),
        (90, 15, 25), (255, 190, 195),
    ),
    background=ColorPair((12, 12, 12), (235, 235, 245)),
    surface=ColorPair((25, 25, 30), (235, 235, 245)),
    surface_variant=ColorPair((45, 45, 55), (200, 200, 220)),
    outline=(90, 80, 130),
    inverse_surface=ColorPair((235, 235, 245), (12, 12, 12)),
    inverse_primary=(191, 0, 255),
)

__all__ = [
    "material3_light",
    "programmer_art_dark",
    "material3_dark",
    "programmer_art",
    "material3_blue",
    "material3_green",
    "material3_orange",
    "material3_teal",
    "one_dark",
    "one_light",
    "monokai_pro",
    "rose_pine",
    "rose_pine_dawn",
    "kanagawa_wave",
    "kanagawa_lotus",
    "everforest_dark",
    "everforest_light",
    "ayu_mirage",
    "ayu_light",
    "catppuccin_latte",
    "catppuccin_mocha",
    "github_light",
    "github_dark",
    "github_dimmed",
    "github_high_contrast",
    "tokyo_night",
    "dracula",
    "nord_dark",
    "gruvbox_dark",
    "gruvbox_light",
    "solarized_dark",
    "ocean_light",
    "synthwave_dark",
    "neon_cyber_dark",
]
