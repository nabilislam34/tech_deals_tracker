_FLAIR_MAP = {
    "ssd": "storage", "hdd": "storage", "storage": "storage",
    "nvme": "storage", "flash storage": "storage", "hard drive": "storage",
    "gpu": "gpu", "graphics card": "gpu", "video card": "gpu",
    "cpu": "cpu", "processor": "cpu",
    "ram": "ram", "memory": "ram", "dram": "ram",
    "monitor": "monitor", "display": "monitor",
    "laptop": "laptop", "notebook": "laptop",
    "keyboard": "peripherals", "mouse": "peripherals",
    "headset": "peripherals", "headphone": "peripherals",
    "peripherals": "peripherals", "controller": "peripherals",
    "nas": "server", "server": "server", "networking": "server",
    "prebuilt": "other", "desktop": "other", "mini pc": "other",
}

_SERVER = [
    "synology", "qnap", "terramaster", "asustor", "ugreen nas",
    "nasync", "nasbook",
    "2-bay nas", "4-bay nas", "5-bay nas", "6-bay nas", "8-bay nas",
    " nas ", "nas intel", "nas amd", "desktop nas",
    "network attached storage",
    "rack server", "rackmount", "1u server", "2u server", "4u server",
    "supermicro", "dell poweredge", "hp proliant",
    "dell r6", "dell r7", "dell r8", "dell r9",
    "10gbe", "10gbe switch", "sfp+", "managed switch",
    "idrac", "ilo ", "raid controller", "raid card", "hba ",
    "fiber channel",
]

_LAPTOP = [
    "laptop", "notebook", "gaming laptop",
    "macbook pro", "macbook air", "macbook",
    "thinkpad", "ideapad", "yoga book",
    "legion 5", "legion 7", "legion 9", "legion slim", "legion pro",
    "xps 13", "xps 15", "xps 16", "xps 17",
    "latitude ", "inspiron 1", "inspiron 3", "inspiron 5", "inspiron 7",
    "elitebook", "probook",
    "spectre x360", "envy 13", "envy 14", "envy 15", "envy 16",
    "hp pavilion 1", "omen 16", "omen 17",
    "zenbook", "vivobook",
    "rog zephyrus", "rog flow", "rog strix g",
    "rog g14", "rog g15", "rog g16", "rog g18",
    "rog ally",
    "tuf gaming a", "tuf gaming f",
    "aspire 3", "aspire 5", "aspire 7",
    "swift go", "swift x", "swift edge",
    "nitro v", "nitro 5", "nitro 16", "nitro 17",
    "predator helios", "predator triton",
    "surface pro", "surface laptop", "surface book",
    "chromebook", "steam deck",
    "framework laptop",
    "msi katana", "msi raider", "msi stealth", "msi vector",
    "gigabyte aorus 1", "gigabyte aorus 5", "gigabyte aero",
]

_PREBUILT = [
    "gaming desktop", "gaming pc", "prebuilt", "pre-built",
    "ibuypower", "cyberpowerpc", "cyberpower pc",
    "omen 25l", "omen 40l", "omen 45l", "omen desktop",
    "legion tower", "legion t5", "legion t7",
    "thinkcentre", "ideacentre",
    "optiplex", "alienware aurora", "alienware r", "xps desktop", "xps tower",
    "mac mini", "mac pro", "mac studio", "imac",
    "mini pc", "nuc ", "beelink", "minisforum",
    "all-in-one", "all in one", " aio ",
    "desktop pc", "desktop build",
    "desktop: ryzen", "desktop: intel", "desktop: amd",
]

_MONITOR = [
    "monitor", "gaming monitor", "curved monitor", "oled monitor",
    "ultrawide", "144hz monitor", "165hz monitor", "240hz monitor",
    "27\" ips", "27\" va", "27\" oled", "32\" ips", "32\" oled",
    "34\" ultrawide", "49\" ultrawide",
]

_PERIPH = [
    "mechanical keyboard", "gaming keyboard", "wireless keyboard", "tkl keyboard",
    "gaming mouse", "wireless mouse", "ergonomic mouse",
    "gaming headset", "wireless headset",
    "headphone", "earbuds", "iem ", "in-ear monitor",
    "webcam", "microphone", " mic ",
    "stream deck", "capture card",
    "gamepad", "controller",
    "keyboard", "mouse ",
]

_GPU = [
    "graphics card", "video card",
    "[gpu]", "(gpu)",
    "radeon rx 9070", "radeon rx 9060",
    "radeon rx 7900", "radeon rx 7800", "radeon rx 7700", "radeon rx 7600",
    "radeon rx 6950", "radeon rx 6900", "radeon rx 6800",
    "radeon rx 6700", "radeon rx 6600",
    "radeon rx 580", "radeon rx 590",
    "rx 9070", "rx 9060",
    "rx 7900", "rx 7800", "rx 7700", "rx 7600",
    "rx 6950", "rx 6900", "rx 6800", "rx 6700", "rx 6600",
    "rx 580", "rx 590",
    "geforce rtx", "geforce gtx",
    "rtx 5090", "rtx 5080", "rtx 5070", "rtx 5060",
    "rtx 4090", "rtx 4080", "rtx 4070", "rtx 4060",
    "rtx 3090", "rtx 3080", "rtx 3070", "rtx 3060",
    "gtx 1080 ti", "gtx 1080", "gtx 1070", "gtx 1060",
]

_CPU = [
    "[cpu]", "(cpu)", " cpu ", "processor",
    "ryzen 9 9", "ryzen 9 7", "ryzen 9 5",
    "ryzen 7 9", "ryzen 7 7", "ryzen 7 5",
    "ryzen 5 9", "ryzen 5 7", "ryzen 5 5",
    "ryzen 3 ",
    "threadripper", "epyc ",
    "core i9-", "core i7-", "core i5-", "core i3-",
    "core ultra 9", "core ultra 7", "core ultra 5",
]

_RAM = [
    "[ram]", "(ram)", "memory kit",
    "ddr5 ", "ddr4 ", " dimm",
    "g.skill trident", "g.skill ripjaws", "g.skill flare",
    "corsair vengeance", "corsair dominator",
    "kingston fury", "teamgroup t-force",
    "crucial pro", "crucial ram",
    "cl30 ", "cl36 ", "cl32 ", "cl16 ", "cl14 ",
    "32gb ddr", "64gb ddr", "16gb ddr", "96gb ddr", "48gb ddr",
]

_STORAGE = [
    "[ssd]", "(ssd)", "[hdd]", "(hdd)", "[nvme]",
    "hard drive", "hard disk",
    "internal ssd", "external ssd", "portable ssd",
    "nvme ssd", "m.2 ssd", "2.5\" ssd", "2.5in ssd",
    "3.5\" hdd", "3.5in hdd",
    "seagate barracuda", "seagate ironwolf", "seagate exos",
    "wd blue", "wd red", "wd black", "wd green", "wd purple",
    "sandisk ssd", "sandisk extreme",
    "crucial mx", "crucial p3", "crucial p5",
    "samsung 870", "samsung 860", "samsung 990", "samsung 980",
    "sabrent rocket",
    "sk hynix gold", "kingston nv",
    "tb ssd", "tb hdd", "tb nvme",
    " gb ssd", " gb hdd",
]


def _match(text: str, keywords: list) -> bool:
    return any(kw in text for kw in keywords)


def categorize(title: str, flair: str = "") -> str:
    text = (title + " " + (flair or "")).lower()
    fl = (flair or "").lower().strip()

    for flair_kw, cat in _FLAIR_MAP.items():
        if flair_kw in fl:
            return cat

    if _match(text, _SERVER):   return "server"
    if _match(text, _LAPTOP):   return "laptop"
    if _match(text, _PREBUILT): return "other"
    if _match(text, _MONITOR):  return "monitor"
    if _match(text, _PERIPH):   return "peripherals"
    if _match(text, _GPU):      return "gpu"
    if _match(text, _CPU):      return "cpu"
    if _match(text, _RAM):      return "ram"
    if _match(text, _STORAGE):  return "storage"

    return "other"
