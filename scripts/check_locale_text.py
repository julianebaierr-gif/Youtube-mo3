"""Check every scripts/locale_text/<lang>.py against en_reference.py:
same keys, same {placeholders}, 6 features and 8 FAQs per page, no em dash."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import locale_pages as lp

ref = lp.load_text("en_reference")
ok = True
for lang in (sys.argv[1:] or lp.LANGS):
    try:
        t = lp.load_text(lang)
    except FileNotFoundError:
        print(lang, "missing file"); ok = False; continue
    errs = []
    missing = set(ref.T) - set(t.T); extra = set(t.T) - set(ref.T)
    if missing: errs.append(f"missing keys {sorted(missing)}")
    if extra: errs.append(f"extra keys {sorted(extra)}")
    for k, v in ref.T.items():
        if k in t.T and sorted(re.findall(r"\{\w+\}", v)) != sorted(re.findall(r"\{\w+\}", t.T[k])):
            errs.append(f"placeholder mismatch {k}")
    for page in lp.PAGE_KEYS:
        if len(t.FEATURES[page]) != 6: errs.append(f"{page} features {len(t.FEATURES[page])}")
        if len(t.FAQ[page]) != 8: errs.append(f"{page} faq {len(t.FAQ[page])}")
    blob = repr(t.T) + repr(t.FEATURES) + repr(t.FAQ)
    if "\u2014" in blob: errs.append("em dash")
    print(lang, "OK" if not errs else errs)
    ok &= not errs
sys.exit(0 if ok else 1)
