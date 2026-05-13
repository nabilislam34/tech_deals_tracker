SUBREDDITS = [
    "buildapcsales",
    "techdeals",
    "hardwareswap",
    "homelabsales",
    "GameDeals",
    "deals",
]

WEB_SOURCES = {
    "slickdeals": True,
    "serverpartdeals": True,
    "ebay": True,
}

HOT_THRESHOLD = 500
SCRAPE_INTERVAL_MIN = 30
DASHBOARD_PORT = 5000
DB_PATH = "deals.db"
MAX_DEAL_AGE_DAYS = 7

CATEGORIES = {
    "laptop": [
        "laptop", "notebook",
        "macbook", "macbook pro", "macbook air",
        "thinkpad", "ideapad", "yoga book", "legion slim",
        "xps 13", "xps 15", "xps 17", "latitude ", "inspiron ",
        "elitebook", "probook", "spectre x360", "envy 13", "envy 15",
        "hp pavilion laptop", "hp stream",
        "zenbook", "vivobook", "rog flow", "rog zephyrus", "rog strix g",
        "rog ally", "asus tuf gaming",
        "aspire ", "swift ", "spin ", "nitro 5", "predator helios",
        "surface pro", "surface laptop", "surface book",
        "chromebook", "steam deck", "gaming handheld",
    ],
    "monitor": [
        "monitor", " oled monitor", "gaming monitor", "curved monitor",
        "ultrawide", "144hz", "165hz", "240hz", "360hz",
        " ips monitor", " va monitor",
    ],
    "server": [
        "nas ", " nas\t", "rackmount", "rack server", "supermicro",
        "dell poweredge", "dell r620", "dell r630", "dell r640", "dell r650",
        "dell r710", "dell r720", "dell r730", "dell r740", "dell r750",
        "hp proliant", "hp dl380", "hp dl360",
        "10gbe", "sfp+", "pdu ", "idrac", "ilo ", "raid card", "hba ",
        "fiber channel",
    ],
    "peripherals": [
        "mechanical keyboard", "gaming keyboard", "wireless keyboard",
        "gaming mouse", "wireless mouse", "optical mouse",
        "gaming headset", "wireless headset",
        "headphone", "earbuds", "earphone", "iem ", "in-ear",
        "webcam", "microphone", " mic ", "stream deck",
        "gamepad", "controller", "joystick",
        "keyboard", "mouse ",
    ],
    "gpu": [
        "graphics card", "video card",
        "rtx 5090", "rtx 5080", "rtx 5070", "rtx 5060",
        "rtx 4090", "rtx 4080", "rtx 4070", "rtx 4060",
        "rtx 3090", "rtx 3080", "rtx 3070", "rtx 3060",
        "rtx ", "gtx 1080", "gtx 1070", "gtx 1060", "gtx ",
        "rx 9070", "rx 9060", "rx 7900", "rx 7800", "rx 7700", "rx 7600",
        "rx 6950", "rx 6900", "rx 6800", "rx 6700", "rx 6600",
        "rx 580", "rx 590", "radeon", "geforce",
        "[gpu]", "(gpu)",
    ],
    "cpu": [
        "[cpu]", "(cpu)", " cpu ", "processor",
        "ryzen 9", "ryzen 7", "ryzen 5", "ryzen 3",
        "core i9", "core i7", "core i5", "core i3",
        "core ultra", " i9-", " i7-", " i5-", " i3-",
        "threadripper", "amd cpu",
    ],
    "ram": [
        "[ram]", "(ram)", " ram ", "memory kit",
        "ddr5 ", "ddr4 ", " dimm",
        "g.skill trident", "g.skill ripjaws", "corsair vengeance",
        "corsair dominator", "kingston fury", "teamgroup",
        "32gb ddr", "64gb ddr", "16gb ddr", "96gb ddr",
        "cl30 ", "cl36 ", "cl32 ", "cl16 ",
    ],
    "storage": [
        "[ssd]", "(ssd)", "[hdd]", "(hdd)", "[nvme]",
        "hard drive", "hard disk",
        "internal ssd", "external ssd", "portable ssd",
        "nvme ssd", "m.2 ssd", "2.5\" ssd", "2.5in ssd",
        "3.5\" hdd", "3.5in hdd",
        "tb ssd", "tb hdd", "tb nvme",
        " gb ssd", " gb hdd",
        "seagate barracuda", "seagate ironwolf", "seagate exos",
        "western digital blue", "western digital red", "western digital black",
        "wd blue", "wd red", "wd black", "wd green",
        "sandisk ssd", "crucial mx", "crucial p",
        "samsung 870", "samsung 860", "samsung 990", "samsung 980",
        "sabrent rocket", "sk hynix gold", "kingston nv",
    ],
}
