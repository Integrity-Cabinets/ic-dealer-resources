"""One-time move of Google Drive downloads into files/ (served by GitHub Pages).

Runs inside GitHub Actions (which can reach Google Drive). For every resource
whose link is a Google Drive file listed below, it downloads the file, checks
it is the real file (right type, same size as in Drive), saves it under files/
and points the resource at the new address. Anything that fails is left on
its Drive link and reported.
"""
import json, re, sys, unicodedata, urllib.parse, urllib.request, pathlib

PAGES = "https://integrity-cabinets.github.io/ic-dealer-resources/files/"
# Drive file id -> (file name in Drive, size in bytes from Drive)
FILES = {
    "1TS6sPqPMPKGiTYpsfTpcds_c_tiSWvT2": ("IMPACT_Series_SpecBook - 2027.zip", 4296211),
    "1O86EJRzohe0Eih2QiCvc3JZGOu108Qkn": ("Integrity_Cabinets_Price_Book_2025_LINKED.zip", 14932090),
    "1OeIoxXXTsM_pLhvam-cgykDT83n2Q4Yw": ("Order_Form_2026_V1_1_Interactive.pdf", 1335536),
    "1S_IRc7SSaO1sTSPyXqDA3xtQSMLqdey0": ("Stanisci - Information Package.zip", 14325116),
    "15JEUN9RJvckPpSRcdGs5POjR_3fIY2Vw": ("Rev-A-Shelf_Pilaster_System_Instructions.pdf", 1075306),
    "1t7D34oCxYwjLaZqFGFCTo5bxIi2IWxmI": ("Blum_Soft_Close_Hinges_Adjustments_Information.zip", 715097),
    "1LsfFPIfcCb7nk6tBJ1L6wHfWLup1vb1O": ("IC_Blind_Corner_Specifications.pdf", 244872),
    "1e4tafpZGal_rHsVR7tbUhR6cQhW4Vfio": ("Removable_Access_Range_Hood_installation_instructions.pdf", 157054),
    "1ztCaNihkYsR31zdqHr585AuElKiETTDi": ("Integrity_Cabinets_Pro_1_Warranty_2026.pdf", 36542),
    "1zo1mQzH8x7-cSmwkaXzhat7Z4GkuAyde": ("Integrity_Cabinets_Pro_Warranty_2026.pdf", 36492),
    "180mZThkKkRGRPUiQEilJfrpgV9eBAQP0": ("Integrity_Cabinets_Classic_Warranty_2026.pdf", 38078),
    "1pcu0cKbusJWgeGxCPmR46bBPqbjDEO0h": ("Integrity_Cabinets_Elite_Warranty_2026.pdf", 35423),
    "1cPMfnMACN37YVilxcfBmhHQAWGfouuoB": ("Templates.zip", 4119855),
    "1uOuc-X5C8GkI9rrZfqiD6Mn2ULIhYXkj": ("IC_Matching_Paper_For_Pro_Box.pdf", 269539),
    "1vzCwSI7bYcZPt8T3aC_rqhXNHYDeoU8J": ("IC_2020_ReleaseNotes_INTG265A_260908.pdf", 244089),
    "1k99SRz_izlwdUbtjwHYmwPT13gWyl7Bf": ("Shiplap_Chimney_Hood_Mounting_Instructions.pdf", 80031),
    "1a8_8EKCkQemSiwVk5K6oZUYKAdBz47NP": ("BEP_REP+Instructions.pdf", 150979),
    "1I6OsS_lO_ozQyv7NvzAqbmKne7CT0Hl0": ("IC 2027 Dealer Product Guide.pdf", 12135356),
    "1Av7g1vMojDJX3RI4SWsYa14IYgWO9EYS": ("IC-Door-Styles_Finish-Brochure-Digital-2026.pdf", 3639885),
    "1P8V6uraJpgIm88eyM2uri0RTaXNqTBHl": ("IC_Elite_Series_Brochure_2025.pdf", 1669136),
    "1dKEQK-aYi_jOUsIMUyxzbUpJ_nfqfsaB": ("IC_Corbels_BarBrackets_&_Countertops.pdf", 659885),
    "19FgUSg3xO6eelkMYayV74XNTpvi7ZO09": ("IC_Posts_Legs_2026.pdf", 629417),
    "17R3Jd5XC0RGgZtS6es92pVX6tXWjNb_4": ("IC_Hoods_Vents_Liners_2026.pdf", 3368583),
    "124JRQvja6mUyPuBpR8ZH-zLqbIzVRn0V": ("IC_Decorative_Mullions_Inserts_2026.pdf", 904600),
    "1UZsIct0_3qGdl2r3QFLxLrLJkF0s9wOI": ("Integrity_Cabinets_Logos.zip", 1948523),
}
MAGIC = {"pdf": b"%PDF", "zip": b"PK"}


def safe_name(name):
    """Same naming rule as the admin's Upload button."""
    base, dot, ext = name.rpartition(".")
    if not dot:
        base, ext = name, ""
    base = base.replace("+", " ").replace("&", " ")
    base = unicodedata.normalize("NFKD", base)
    base = re.sub(r"[^\w\s.-]", "", base).strip()
    base = re.sub(r"[\s_]+", "-", base)
    base = re.sub(r"-+", "-", base) or "file"
    ext = re.sub(r"[^a-z0-9]", "", ext.lower())
    return f"{base}.{ext}" if ext else base


def download(file_id):
    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (resources migration)"})
    with urllib.request.urlopen(req, timeout=120) as res:
        return res.read()


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    data_path = root / "resources.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    out_dir = root / "files"
    out_dir.mkdir(exist_ok=True)
    moved, failed = [], []
    for r in data["resources"]:
        m = re.search(r"drive\.google\.com/.*?id=([\w-]+)", r.get("url", ""))
        if not m:
            continue
        fid = m.group(1)
        if fid not in FILES:
            failed.append(f"{r['title']}: not in the list of files to move")
            continue
        drive_name, size = FILES[fid]
        name = safe_name(drive_name)
        ext = name.rsplit(".", 1)[-1]
        try:
            body = download(fid)
        except Exception as e:  # noqa: BLE001
            failed.append(f"{r['title']}: download failed ({e})")
            continue
        if len(body) != size or not body.startswith(MAGIC.get(ext, b"")):
            failed.append(f"{r['title']}: got {len(body)} bytes starting {body[:8]!r}, expected {size} bytes of {ext}")
            continue
        (out_dir / name).write_bytes(body)
        r["url"] = PAGES + urllib.parse.quote(name)
        r["type"] = ext if ext in ("pdf", "zip") else "file"
        moved.append(f"{r['title']} -> files/{name} ({size:,} bytes)")
    data_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    report = ["Moved:"] + ["  " + x for x in moved] + ["Not moved:"] + ["  " + x for x in failed or ["(none)"]]
    print("\n".join(report))
    (root / "files" / "MIGRATION-REPORT.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
