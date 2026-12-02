from __future__ import annotations

import functools
from typing import List

# noinspection SpellCheckingInspection
roles = {
    2011: ["哲", "Wise", "wise", "哲"],
    2021: ["铃", "Belle", "belle", "铃"],
    1011: ["安比", "Anby", "anbi", "安比·德玛拉"],
    1021: ["猫又", "Nekomata", "tsubaki", "猫宫 又奈"],
    1031: ["妮可", "Nicole", "nicole", "妮可·德玛拉"],
    1041: ["「11号」", "Soldier 11", "longinus", "「11号」", "11号"],
    1051: ["伊德海莉", "Yidhari", "yidhari", "章鱼妹"],
    1061: ["可琳", "Corin", "corin", "可琳·威克斯"],
    1071: ["凯撒", "Caesar", "caesar", "凯撒·金"],
    1081: ["比利", "Billy", "billy", "比利·奇德"],
    1091: ["雅", "Miyabi", "unagi", "星见雅", "星见 雅"],
    1101: ["珂蕾妲", "Koleda", "koleda", "珂蕾妲·贝洛伯格"],
    1111: ["安东", "Anton", "anton", "安东·伊万诺夫"],
    1121: ["本", "Ben", "ben", "本·比格"],
    1131: ["苍角", "Soukaku", "aokaku", "苍角"],
    1141: ["莱卡恩", "Lycaon", "lycaon", "冯·莱卡恩"],
    1151: ["露西", "Lucy", "lucy", "露西亚娜·德·蒙特夫"],
    1161: ["莱特", "Lighter", "lighter", "莱特"],
    1171: ["柏妮思", "Burnice", "burnice", "柏妮思·怀特"],
    1181: ["格莉丝", "Grace", "lisa", "格莉丝·霍华德"],
    1191: ["艾莲", "Ellen", "ellen", "艾莲·乔"],
    1201: ["悠真", "Harumasa", "harumasa", "浅羽悠真", "浅羽 悠真", "闪现哥", "义兄"],
    1211: ["丽娜", "Rina", "rina", "亚历山德丽娜·莎芭丝缇安"],
    1221: ["柳", "Yanagi", "yanagi", "月城柳", "月城 柳"],
    1241: ["朱鸢", "Zhu Yuan", "zhuyuan", "朱鸢"],
    1251: ["青衣", "QingYi", "qingyi", "青衣"],
    1261: ["简", "Jane", "jane", "简"],
    1271: ["赛斯", "Seth", "seth", "赛斯·洛威尔", "公子哥"],
    1281: ["派派", "Piper", "clara", "派派·韦尔"],
    1291: ["雨果", "Hugo", "hugo"],
    1301: ["奥菲丝&「鬼火」", "Orphie & Magus", "orphie & magus"],
    1311: ["耀嘉音", "Astra Yao", "astrayao", "yaojiayin"],
    1321: ["伊芙琳", "Evelyn", "evelyn"],
    1331: ["薇薇安", "Vivian", "vivian"],
    1341: ["照", "Zhao", "zhao"],
    1351: ["波可娜", "Pulchra", "pulchra"],
    1361: ["「扳机」", "Trigger", "trigger"],
    1371: ["仪玄", "Yixuan", "yixuan"],
    1381: ["零号·安比", "Soldier 0 - Anby"],
    1391: ["橘福福", "Ju Fufu", "ju fufu"],
    1401: ["爱丽丝", "Alice", "alice"],
    1411: ["柚叶", "Yuzuha", "yuzuha"],
    1421: ["潘引壶", "Pan Yinhu", "pan yinhu"],
    1431: ["叶瞬光", "Ye Shunguang", "ye shunguang"],
    1441: ["狛野真斗", "Manato", "manato", "真斗"],
    1451: ["卢西娅", "Lucia", "lucia"],
    1461: ["「席德」", "Seed", "seed"],
    1471: ["般岳", "Banyue", "banyue"],
    1481: ["琉音", "Dialyn", "dialyn"],
    1491: ["千夏", "Sunna", "sunna"],
    1501: ["爱芮", "Aria", "aria"],
    1511: ["南宫羽", "Nangong Yu", "nangong yu"],
    1521: ["希希芙", "Cissia", "cissia"],
    1531: ["星徽·比利", "Starlight - Billy", "starlight - billy", "billy - starlight"],
    1541: ["普罗米娅", "Promeia", "promeia"],
    1551: ["佩洛伊斯", "Pyrois", "pyrois"],
    1561: ["维琳娜", "Velina", "velina"],
    1571: ["诺姆", "Norma", "norma"],
    1581: ["蕾米埃尔", "Remielle", "remielle"],
    1591: ["希格莉德", "Sigrid", "sigrid"],
    1601: ["挽昼", "Sunbringer", "sunbringer"],
    1611: ["克拉蕾", "Claret", "claret"],
    1621: ["洛克茜", "Roxy", "roxy"],
    1631: ["赛维里安", "Severian", "severian", "赛斯哥"],
    1641: ["菲欧妮", "Phoenix", "phoenix"],
    1651: ["卡芙卡", "Kafka", "kafka"],
    1661: ["知更鸟", "Robin", "robin", "鸟"],
}
not_real_roles = [2011, 2021, 1551]
not_real_roles.extend([1651])
weapons = {
    12001: ["「月相」-望"],
    12002: ["「月相」-晦"],
    12003: ["「月相」-朔"],
    12004: ["「残响」-Ⅰ型"],
    12005: ["「残响」-Ⅱ型"],
    12006: ["「残响」-Ⅲ型"],
    12007: ["「湍流」-铳型"],
    12008: ["「湍流」-矢型"],
    12009: ["「湍流」-斧型"],
    12010: ["「电磁暴」-壹式"],
    12011: ["「电磁暴」-贰式"],
    12012: ["「电磁暴」-叁式"],
    12013: ["「恒等式」-本格"],
    12014: ["「恒等式」-变格"],
    12015: ["「灰烬」-钴蓝"],
    12016: ["「月相」-弦"],
    13001: ["街头巨星"],
    13002: ["时光切片"],
    13003: ["雨林饕客"],
    13004: ["星徽引擎"],
    13005: ["人为刀俎"],
    13006: ["贵重骨核"],
    13007: ["正版变身器"],
    13008: ["双生泣星"],
    13009: ["触电唇彩"],
    13010: ["兔能环"],
    13011: ["春日融融"],
    13012: ["幻变魔方"],
    13013: ["鎏金花信"],
    13014: ["电波漫步"],
    13016: ["光影刻刀"],
    13017: ["喵运当头"],
    13018: ["咚哒回声"],
    13019: ["青漪灵鼎"],
    13020: ["炎炙沸釜"],
    13021: ["血髓秘匣"],
    13022: ["烛光诡计"],
    13101: ["德玛拉电池Ⅱ型"],
    13103: ["聚宝箱"],
    13106: ["家政员"],
    13108: ["仿制星徽引擎"],
    13111: ["旋钻机-赤轴"],
    13112: ["比格气缸"],
    13113: ["含羞恶面"],
    13115: ["好斗的阿炮"],
    13127: ["维序者-特化型", "维序者·特化型"],
    13128: ["轰鸣座驾"],
    13135: ["裁纸刀"],
    13142: ["震元奇枢"],
    13144: ["燔火胧夜"],
    14001: ["加农转子"],
    14002: ["逍遥游球"],
    14003: ["左轮转子"],
    14102: ["钢铁肉垫"],
    14104: ["硫磺石"],
    14105: ["海妖摇篮"],
    14107: ["奔袭獠牙"],
    14109: ["霰落星殿"],
    14110: ["燃狱齿轮"],
    14114: ["拘缚者"],
    14116: ["焰心桂冠"],
    14117: ["灼心摇壶"],
    14118: ["嵌合编译器"],
    14119: ["深海访客"],
    14120: ["残心青囊"],
    14121: ["啜泣摇篮"],
    14122: ["时流贤者"],
    14124: ["防暴者Ⅵ型", "防暴者VI型"],
    14125: ["玉壶青冰"],
    14126: ["淬锋钳刺"],
    14129: ["千面日陨"],
    14130: ["嚣枪喧焰"],
    14131: ["玲珑妆匣"],
    14132: ["心弦夜响"],
    14133: ["飞鸟星梦"],
    14134: ["半糖雪兔"],
    14136: ["索魂影眸"],
    14137: ["青溟笼舍"],
    14138: ["牺牲洁纯"],
    14139: ["福虓炉炉"],
    14140: ["十方锻星"],
    14141: ["狸法七变化"],
    14143: ["云霓孤光"],
    14145: ["铸梦炉歌"],
    14146: ["机巧心种"],
    14147: ["怒目金刚"],
    14148: ["昨夜来电"],
    14149: ["思络成歌"],
    14150: ["壳中之灵"],
    14151: ["霓虹妄想"],
    14152: ["鳞齿寻踪"],
    14153: ["辉骑面铠"],
    14154: ["朔月裁霜"],
    14155: ["日冕遗蜕"],
    14156: ["琳琅鎏心"],
    14157: ["首席跟班"],
    14158: ["空羽复归之诗"],
    14159: ["骁骑礼赞"],
    14160: ["蜃炎梦火"],
    14161: ["猩红渴望"],
    14162: ["绯月银棺"],
    14163: ["禁罪囚笼"],
    14164: ["涅槃初翎"],
    14165: ["蛛蜕遗歌"],
    14166: ["星韵流彩"],
}
buddy = {
    50001: ["伊埃斯"],
    53001: ["企鹅布"],
    53002: ["招财布"],
    53003: ["寻宝布"],
    53004: ["扑击布"],
    53005: ["纸壳布"],
    53006: ["纸袋布"],
    53007: ["泪眼布"],
    53008: ["果核布"],
    53009: ["飞靶布"],
    53010: ["电击布"],
    53011: ["磁力布"],
    53012: ["气压布"],
    53013: ["不良布"],
    53014: ["加班布"],
    53015: ["格斗布"],
    53016: ["圣剑布"],
    53017: ["骑士布"],
    53019: ["乐玩布"],
    53021: ["幽浮布"],
    54001: ["鲨牙布"],
    54002: ["阿全"],
    54003: ["恶魔布"],
    54004: ["巴特勒"],
    54005: ["艾米莉安"],
    54006: ["飚速布"],
    54008: ["插头布"],
    54009: ["共鸣布"],
    54010: ["阿饭"],
    54011: ["赤红莫库斯"],
    54012: ["阿崔巡查"],
    54013: ["左轮布"],
    54014: ["格列佛探员"],
    54015: ["咔嚓仔"],
    54016: ["罗宾"],
    54017: ["狮耶"],
    54018: ["艾丝弥小姐"],
    54019: ["「墨丘利」"],
    54020: ["比克布利克"],
    54021: ["芽芽"],
    54022: ["超极杰克"],
    54023: ["艾瑞儿"],
    54024: ["梦游布"],
    54025: ["「帕姆」"],
}


# noinspection PyPep8Naming
@functools.lru_cache()
def roleToName(shortname: str) -> str:
    """将角色昵称转为正式名"""
    shortname = str.casefold(shortname)  # 忽略大小写
    return next((value[0] for value in roles.values() for name in value if name == shortname), shortname)


# noinspection PyPep8Naming
@functools.lru_cache()
def roleToId(name: str) -> int | None:
    """获取角色ID"""
    name = str.casefold(name)
    return next((key for key, value in roles.items() for n in value if n == name), None)


# noinspection PyPep8Naming
@functools.lru_cache()
def idToRole(aid: int) -> str | None:
    """获取角色名"""
    return roles.get(aid, [None])[0]


# noinspection PyPep8Naming
@functools.lru_cache()
def weaponToName(shortname: str) -> str:
    """将武器昵称转为正式名"""
    shortname = str.casefold(shortname)  # 忽略大小写
    return next((value[0] for value in weapons.values() for name in value if name.lower() == shortname), shortname)


# noinspection PyPep8Naming
@functools.lru_cache()
def weaponToId(name: str) -> int | None:
    """获取武器ID"""
    new_name = str.casefold(name)
    f1 = next((key for key, value in weapons.items() for n in value if n.lower() == new_name), None)
    return f1 or next((key for key, value in weapons.items() for n in value if n == name), None)


# noinspection PyPep8Naming
@functools.lru_cache()
def idToWeapon(wid: int) -> str | None:
    """获取武器名"""
    return weapons.get(wid, [None])[0]


# noinspection PyPep8Naming
@functools.lru_cache()
def buddyToName(shortname: str) -> str:
    """将邦布昵称转为正式名"""
    shortname = str.casefold(shortname)  # 忽略大小写
    return next((value[0] for value in buddy.values() for name in value if name == shortname), shortname)


# noinspection PyPep8Naming
@functools.lru_cache()
def buddyToId(name: str) -> int | None:
    """获取邦布ID"""
    name = str.casefold(name)
    return next((key for key, value in buddy.items() for n in value if n == name), None)


# noinspection PyPep8Naming
@functools.lru_cache()
def idToBuddy(wid: int) -> str | None:
    """获取邦布名"""
    return buddy.get(wid, [None])[0]


# noinspection PyPep8Naming
@functools.lru_cache()
def roleToTag(role_name: str) -> List[str]:
    """通过角色名获取TAG"""
    role_name = str.casefold(role_name)
    return next((value for value in roles.values() if value[0] == role_name), [role_name])


@functools.lru_cache()
def weaponToTag(name: str) -> List[str]:
    """通过光锥名获取TAG"""
    name = str.casefold(name)
    return next((value for value in weapons.values() if value[0] == name), [name])


@functools.lru_cache()
def buddyToTag(name: str) -> List[str]:
    """通过邦布名获取TAG"""
    name = str.casefold(name)
    return next((value for value in buddy.values() if value[0] == name), [name])
