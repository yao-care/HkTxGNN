#!/usr/bin/env python3
"""藥物頁「## 香港註冊資料的事實摘要」（程式產生的在地事實表）的薄殼（HkTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/hk_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 數出來的分布）。

本站放哪些欄（2026-12-25 量測證據包 29,627 筆現行有效紀錄的「非空筆數／相異值數」後才決定，只放快照真的有的）：
  ingredients     有效成分組合（衞生署註冊名單 activeIng 原文，2,147 種寫法，100% 非空；複方以「;」分隔）
  license_holder  註冊證持有商（名單原文，343 種，100% 非空）
  kind            單一成分／複方（依 scripts/sync_license_tables.py 的 is_combo：activeIng 的有效成分個數，
                  「-」不算一個成分；跟本站許可證表、正文張數改寫同一條規則。證據包沒有這個欄位，在這裡算出來再存進快照）
沒有放的欄：dosage_form、indication、approval_date、expiry_date（註冊名單沒有，證據包全空）。

「現行有效」的判定照本站 scripts/sync_license_tables.py 的 is_cancelled：license_status 不是 cancelled 就是有效
（現行名單已不列的才標 cancelled；沒寫＝有效）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("hk_slt_for_lf", ROOT / "scripts" / "sync_license_tables.py")
SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(SLT)

SOURCE_RECORDS = None       # 證據包 tfda.records 全收（本站只有衞生署註冊名單一個來源）
HEADING = "## 香港註冊資料的事實摘要"
BEFORE = [r"^## 細胞毒性\b", r"^## 安全性考量\b", r"^## 結論與下一步\b",
          r"^## 查核紀錄\b", r"^## 免責聲明\b"]
FIELDS = [("ingredients", "有效成分組合（註冊名單原文）", 6),
          ("license_holder", "註冊證持有商", 5),
          ("kind", "製劑類別", 2)]


def is_valid(r):
    """照 scripts/sync_license_tables.py 的 is_cancelled：license_status 不是 cancelled 就算現行有效。"""
    return str(r.get("license_status") or "").lower() != "cancelled"


def local(records):
    """給 scripts/build_license_snapshot.py 用：證據包紀錄 → 快照的 local 區塊（類別由本站 is_combo 算出）。"""
    recs = [dict(r, kind=("combo" if SLT.is_combo(r) else "single")) for r in records or []]
    return L.local_block(recs, FIELDS, source=SOURCE_RECORDS, valid=is_valid)


TEXT = {
    "country": "香港",
    "cols": ["分類", "項目（衞生署註冊名單原文）", "現行註冊數目"],
    "lead": ("下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。{drug} 在資料中有 {total} 項註冊，其中 {valid} 項仍在現行名單，"
             "{cancelled} 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。"),
    "other": "其餘 {n} 項",
    "names": {"single": "單一成分", "combo": "複方"},
    "tail": ("資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 {valid} 項註冊統計。"
             "註冊資料每次更新，程式都會重新統計。查核日期：{accessed}"),
    "summary": "{country}註冊資料的事實摘要（以仍在名單的 {valid} 項註冊統計）",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（有效成分組合、註冊證持有商、單一成分／複方的分布，只數現行有效的註冊），"
                "不需要新來源。模型預測、證據等級與其他正文不動。"),
    "note": "表中的數目由本報告採用的註冊資料數出來，資料每次改變，程式都會重新統計。",
    "source": {"title": "衞生署藥物辦公室：香港註冊藥劑製品",
               "url": "https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html"},
}

CFG = L.Cfg(ROOT, "hk", HEADING, BEFORE, TEXT, FIELDS, source=SOURCE_RECORDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
