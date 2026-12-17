"""CLI Python penghitung sisa hari menuju acara penting dan statusnya."""
import argparse
from datetime import date
def sisa_hari(tanggal,hari_ini=None):
    hari_ini=hari_ini or date.today(); sisa=(tanggal-hari_ini).days
    status="hari ini" if sisa==0 else f"{sisa} hari lagi" if sisa>0 else f"sudah lewat {-sisa} hari"
    return sisa,status
def main():
    p=argparse.ArgumentParser(description="Sisa hari acara"); p.add_argument("tanggal",help="YYYY-MM-DD"); a=p.parse_args()
    print(sisa_hari(date.fromisoformat(a.tanggal))[1])
if __name__=="__main__": main()
