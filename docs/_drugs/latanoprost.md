---
layout: default
title: Latanoprost
parent: 僅模型預測 (L5)
nav_order: 513
evidence_level: L5
indication_count: 9
monitor_inn: "LATANOPROST"
predicted_indications: ["visceral calciphylaxis", "hypotrichosis simplex of the scalp", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "congenital hypotrichosis milia", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis"]
last_modified_at: 2027-01-01
description: "Latanoprost：預測新適應症為內臟鈣化防禦症 (Visceral Calciphylaxis)（證據等級 L5）。原適應症：開角型青光眼、高眼壓症"
---

# Latanoprost
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Latanoprost：從開角型青光眼到內臟鈣化防禦症（Visceral Calciphylaxis）
{: .text-alpha }

## 一句話總結

Latanoprost 是前列腺素 F2α 類似物，知識圖譜中記錄的原適應症為開角型青光眼與高眼壓症。
TxGNN 模型預測它可能對**內臟鈣化防禦症 (Visceral Calciphylaxis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 開角型青光眼、高眼壓症（來自知識圖譜記錄的關聯；香港許可證資料未提供適應症文字） |
| 預測新適應症 | 內臟鈣化防禦症 (Visceral Calciphylaxis) |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 20 張／共 22 張） |
| 許可證數 | 22 張（有效 20 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Latanoprost 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Latanoprost是一種前列腺素F 2α類似物，據信透過增加房水流出以降低眼內壓（IOP）。動物及人體研究顯示，其主要作用機轉為增加葡萄膜鞏膜流出。」英文原文："Latanoprost is a prostaglandin F 2α analogue that is believed to reduce the intraocular pressure (IOP) by increasing the outflow of aqueous humor. Studies in animals and man suggest that the main mechanism of action is increased uveoscleral outflow."（[DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded)，版本日期 2025-12-18；查閱日期 2026-11-19）。根據已知資訊，Latanoprost 屬於前列腺素 F2α 類似物，作用於 FP 受體，可促進葡萄膜鞏膜途徑的房水流出，進而降低眼壓。

在機轉上，FP 受體活化可能影響血管張力或血管重塑，因此理論上可與血管相關疾病產生連結。然而，鈣化防禦症的核心病理是血管鈣化與微血管血栓，目前沒有已建立的機轉依據說明 Latanoprost 能改善此狀況。

此外，Latanoprost 為眼用滴劑，全身暴露量極低。高分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。這是一個未經驗證的計算預測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。僅列出主要 5 張單方製劑：

<!-- review:begin hk-lic-20261117-latanoprost-1 -->

> **查核更正（2026-11-24）**：原文為「以下為已列出的 20 張許可證（總數至少 20 張，清單可能不完整）。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-latanoprost-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42158 | XALATAN EYE DROPS 50UG/ML | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-64160 | XALAPRO EYE DROPS 0.005% W/V | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 已註銷 |
| HK-61876 | LATANOPROST OPHTHALMIC SOLUTION 0.005% W/V (BAUSCH & LOMB) | 單一成分 | BAUSCH & LOMB (HK) LTD | 有效 |
| HK-65985 | MONOPOST EYE DROPS 50MCG/ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-68041 | LATANOPROST I&C PRESERVATIVE FREE EYE DROPS SOLUTION 50MCG/ML | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-latanoprost-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Latanoprost 在資料中有 22 項註冊，其中 20 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | latanoprost | 10 |
| 有效成分組合（註冊名單原文） | latanoprost; timolol (as maleate) | 8 |
| 有效成分組合（註冊名單原文） | latanoprost; netarsudil (as mesilate) | 1 |
| 有效成分組合（註冊名單原文） | latanoprost; timolol maleate | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | PRIMAL CHEMICAL CO LTD | 2 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 2 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 6 項 | 9 |
| 製劑類別 | 單一成分 | 10 |
| 製劑類別 | 複方 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 20 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2027-01-01

<!-- review:end hk-lf-20261225-latanoprost-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：葡萄膜炎、虹膜疾病、睫狀體疾病、全葡萄膜炎、黃斑部視網膜水腫、囊樣黃斑水腫、虹膜炎、結膜炎、急性傳染性結膜炎。
- **藥物交互作用**：資料庫查詢共 100 筆，已列出的項目包括 Calcitriol、Glimepiride、Doxycycline、Atropine、Metformin、Prednisone、Triamcinolone 等，但交互作用等級皆為未知，臨床意義需另行評估。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 Latanoprost 於內臟鈣化防禦症，證據等級為 L5，僅有模型預測。
- 機轉上缺乏合理連結，且眼用劑型的全身暴露量低。

**若要推進需要：**
- 系統性檢索 PubMed 與試驗登記資料庫，確認是否有直接證據。
- 取得完整作用機轉資料，並分析 FP 受體與血管鈣化的關聯。
- 取得香港仿單的警語與禁忌資料。
- 評估給藥途徑是否可行（目前為眼用劑型，全身性使用的可行性未知）。
- 若要探索此藥物的新用途，可優先評估機轉上較合理的候選（如毛髮生長相關疾病），但同樣需要先取得外部證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為已列出的 20 張許可證（總數至少 20 張，清單可能不完整）。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded) |
| 2027-01-01 | 香港註冊資料的事實摘要（以仍在名單的 20 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

