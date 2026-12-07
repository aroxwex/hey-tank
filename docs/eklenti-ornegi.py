import random


def zar_at(core, args):
    yuz = int(args.get("yuz") or 6)
    return {"ok": True, "sonuc": random.randint(1, yuz), "message": "Zar atıldı."}


TOOLS = [
    {
        "name": "zar_at",
        "label": "Zar at",
        "desc": "İstenen yüz sayısında bir zar atar.",
        "params": {"yuz": {"type": "INTEGER", "description": "Zarın yüz sayısı"}},
        "req": [],
        "fn": zar_at,
    }
]
