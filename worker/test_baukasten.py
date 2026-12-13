# -*- coding: utf-8 -*-
"""D-276/D-277: Anbieter-Impressum auf Berufs-Baukästen zählt nicht. Ohne Netz: python3 worker/test_baukasten.py"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baukasten import BERUFS_BAUKASTEN, anbieter_seite, berufs_baukasten, ohne_anbieter  # noqa: E402

RF = re.compile(r"\bgmbh\b|hrb\s?\d")

assert berufs_baukasten("https://anna-muster.hebamio.de/") == "hebamio.de"
assert berufs_baukasten("anna-muster.hebamio.de") == "hebamio.de"
for w in ("https://hebamio.de/", "https://www.hebamio.de/", "https://hebamme-muster.de/", "https://xhebamio.de/", ""):
    assert berufs_baukasten(w) is None, w

anbieter = " hebamio impressum somedio software gmbh musterstrasse 1 12345 musterstadt"
assert anbieter_seite(anbieter, "https://anna.hebamio.de/")
assert not anbieter_seite(anbieter, "https://hebamme-muster.de/")
eigen = "impressum anna muster, hebamme, musterweg 2 " + "x " * 200 + "erstellt mit hebamio (somedio software gmbh)"
assert not anbieter_seite(eigen, "https://anna.hebamio.de/")

def treffer(text, w):
    return [m.group(0) for m in ohne_anbieter(list(RF.finditer(text)), text, w)]

assert treffer(anbieter, "https://anna.hebamio.de/") == []
assert treffer(anbieter, "https://hebamme-muster.de/") == ["gmbh"]
assert treffer("startseite ... © 2026 hebamio gmbh", "https://anna.hebamio.de/") == []
assert treffer("hebammenpraxis muster gmbh, hrb 1234" + " " * 200 + "© hebamio gmbh",
               "https://anna.hebamio.de/") == ["gmbh", "hrb 1"]
print("ok")

# D-277: agtcm-therapeut.de (Heilpraktiker, eigenes Impressum je Praxis)
assert berufs_baukasten("https://praxis-muster.agtcm-therapeut.de/") == "agtcm-therapeut.de"
assert berufs_baukasten("https://www.agtcm-therapeut.de/") is None
assert BERUFS_BAUKASTEN["agtcm-therapeut.de"] == "Heilpraktiker"
assert anbieter_seite("impressum agtcm e.v. arbeitsgemeinschaft fuer klassische akupunktur und tcm",
                      "https://praxis.agtcm-therapeut.de/")
praxis = "impressum anna muster, heilpraktikerin, kontakt: anna@agtcm-therapeut.de " + "x " * 200
assert not anbieter_seite(praxis, "https://praxis.agtcm-therapeut.de/")
assert treffer("praxis muster" + " " * 200 + "webdesign triple-i gmbh", "https://praxis.agtcm-therapeut.de/") == []
print("ok agtcm")

# D-350: fotograf.de (Kita- und Familienfotografen, eigenes Impressum je Fotograf)
FD = "https://anna-muster.fotograf.de/"
assert berufs_baukasten(FD) == "fotograf.de"
assert berufs_baukasten("anna-muster.fotograf.de") == "fotograf.de"
for w in ("https://fotograf.de/", "https://www.fotograf.de/", "https://kita-fotograf.de/", "https://xfotograf.de/"):
    assert berufs_baukasten(w) is None, w
assert BERUFS_BAUKASTEN["fotograf.de"] == "Familienfotograf"
shop = "impressum fotografen online service gmbh hausvogteiplatz 12 10117 berlin geschaeftsfuehrer: max muster hrb 123456 b"
assert anbieter_seite(shop, FD)
assert anbieter_seite("impressum gotphoto " + shop, FD)
assert not anbieter_seite(shop, "https://fotografin-muster.de/")
fotografin = "impressum anna muster fotografie, inh. anna muster, musterweg 2, 12345 musterstadt " + "x " * 200
assert not anbieter_seite(fotografin + "shop: fotografen online service gmbh", FD)
assert treffer(shop, FD) == []
assert treffer(shop, "https://fotografin-muster.de/") == ["gmbh", "hrb 1"]
assert treffer("anna muster fotografie gmbh" + " " * 200 + "shop betrieben von gotphoto (fotografen online service gmbh)", FD) == ["gmbh"]
print("ok fotograf.de")
