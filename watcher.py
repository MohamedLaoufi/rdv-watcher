import urllib.request
import time
from datetime import datetime

URL = "https://www.rdv-prefecture.interieur.gouv.fr/rdvpref/reservation/demarche/4419/creneau/"
NTFY_TOPIC = "rdv_pref_bibichat"
INTERVAL = 65

COOKIES = "_cfuvid=OttVNfoWFY_np2h8iHX6bq0Nix6yxQg.yFSdt7o_wBs-1776437354145-0.0.1.1-604800000; cf_clearance=Ncy7bn.JuASXJW77wfLlfTBxNpP96YCzP8MCFFTtLSI-1776458968-1.2.1.1-6.aLF3wqrDTOedE2yrbM0TzTEMhE2Gi3Jlh_d5GefPTA1pHlR5PnBh1YpLpmDRr.fU8d5qc17Rhis8PFeqsDRrj8EW7Ykten8bnGUmm4LRDwWVUNhW.z1kgNoOINJQvFuWRHwGnj62QmnkX1j6vohgnQ7tMBo6jYaTTchGJxZ0BunZdEpVSXNaJWJPwhAN4hsINRz_dXSo0a2xKdCeNMofr7rtJh.9Vdl.K69Cl9RHOb84LFHtPvvpyYbjhDutK1VZqOfDjeL8jczeZR4TQGvT2GzSN8W1yBG7AbZ4w9K7pz5IDTY.3B2B9SKzk1Is1R.FKsl2Od_3xwM4SBvaIXSQ; etuix=o1KQsa58.By.4KeVgCbBCP66fYta4fvOEXu1KIJFhpiCBj9b_HAFew--; JSESSIONID=VM-01-48-02-004~VM-01-48-02-00471r1grrmhny936izl6c2b2ky178516.VM-01-48-02-004"

def send_notif():
    try:
        req = urllib.request.Request(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data="CRENEAU DISPO ! Va vite sur RDV Prefecture Marseille !".encode("utf-8"),
            method="POST"
        )
        req.add_header("Title", "RDV Prefecture - CRENEAU DISPONIBLE !")
        req.add_header("Priority", "urgent")
        req.add_header("Tags", "rotating_light,calendar")
        req.add_header("Click", "https://www.rdv-prefecture.interieur.gouv.fr/rdvpref/reservation/demarche/4419/cgu/")
        urllib.request.urlopen(req, timeout=10)
        print(">>> NOTIFICATION ENVOYEE !")
    except Exception as e:
        print(f"Erreur notification: {e}")

def check():
    req = urllib.request.Request(URL)
    req.add_header("Cookie", COOKIES)
    req.add_header("User-Agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")
    req.add_header("Accept", "text/html,application/xhtml+xml")
    req.add_header("Referer", "https://www.rdv-prefecture.interieur.gouv.fr/")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            html = r.read().decode("utf-8", errors="ignore")
            if "429" in html or "consultations" in html:
                print("Rate limit - attente 60s...")
                time.sleep(60)
                return None
            elif "Aucun cr" in html and "neau disponible" in html:
                return False
            else:
                return True
    except Exception as e:
        print(f"Erreur: {e}")
        return None

check_count = 0
while True:
    check_count += 1
    now = datetime.now().strftime("%H:%M:%S")
    result = check()
    if result is True:
        print(f"[{now}] *** CRENEAU TROUVE !!! ***")
        send_notif()
        send_notif()
        send_notif()
        break
    elif result is False:
        print(f"[{now}] #{check_count} - Aucun creneau. Dans {INTERVAL}s...")
    time.sleep(INTERVAL)
