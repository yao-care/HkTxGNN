---
layout: default
title: Atenolol
parent: 僅模型預測 (L5)
nav_order: 78
evidence_level: L5
indication_count: 5
monitor_inn: "ATENOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Atenolol：預測新適應症為惡性高血壓腎病變（證據等級 L5）。原適應症：知識圖譜記錄：高血壓、心肌梗塞等"
---

# Atenolol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Atenolol：從高血壓到惡性高血壓腎病變
{: .text-alpha }

## 一句話總結

Atenolol 是 β1 選擇性受體阻斷劑，知識圖譜中記錄的使用範圍包含高血壓與心肌梗塞。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (malignant hypertensive renal disease)** 有效，
但目前**沒有臨床試驗，也沒有直接研究此疾病的文獻**，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄：高血壓、心肌梗塞等（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 惡性高血壓腎病變 |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 40 張／共 42 張） |
| 許可證數 | 42 張（有效 40 張） |
| 核准數 | 見上列「許可證數」（包括單一成分與複方） |
| 建議決策 | Hold |

<!-- review:begin hk-lic-20261117-atenolol-1 -->

> **查核更正（2026-11-24）**：原文為「核准數／至少 20 張單方許可證（清單可能不完整）」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-atenolol-1 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atenolol 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「TENORMIN為一種β1選擇性（心臟選擇性）β-腎上腺素受體阻斷劑，不具膜穩定作用或內在擬交感神經（部分致效劑）活性。然而，此優先作用並非絕對，在較高劑量下，TENORMIN會抑制主要位於支氣管及血管肌肉組織的β2-腎上腺素受體。」英文原文："TENORMIN is a beta 1 -selective (cardioselective) beta-adrenergic receptor blocking agent without membrane stabilizing or intrinsic sympathomimetic (partial agonist) activities. This preferential effect is not absolute, however, and at higher doses, TENORMIN inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature."（[DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a)，版本日期 2025-09-18；查閱日期 2026-11-19）。Atenolol 屬於 β1 選擇性阻斷劑，一般認為可降低血壓並減少腎素釋放，這在機轉上與高血壓造成的腎臟損傷有一定關聯。

惡性高血壓腎病變與高血壓本身高度相關，因此模型給出高分並不意外。這個預測較可能是既有高血壓用途的延伸，而不是獨立的新用途訊號。

需要留意的是，惡性高血壓屬於緊急狀況，臨床上通常使用可精準調整劑量的靜脈藥物處理，而不是口服 atenolol。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，此處列出部分許可證。資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-atenolol-2 -->

> **查核更正（2026-11-24）**：原文為「下列為資料中列出的 20 張單方許可證（總數至少 20 張，清單可能不完整），此處列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-atenolol-2 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-17873 | TENORMIN TAB 50MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-06812 | TENORMIN TAB 100MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-45490 | NORMATEN TAB 50MG | 單一成分 | FP HEALTHCARE LIMITED | 有效 |
| HK-34859 | NOTEN TAB 50MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-61154 | DEMITENS ORAL SOLUTION 25MG/5ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 42 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-atenolol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Atenolol 在資料中有 42 項註冊，其中 40 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | atenolol | 38 |
| 有效成分組合（註冊名單原文） | atenolol; chlorthalidone | 2 |
| 註冊證持有商 | PRUDENTLINK LIMITED | 4 |
| 註冊證持有商 | LUEN CHEONG HONG LTD | 3 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 2 |
| 註冊證持有商 | CHRISTO PHARM LTD | 2 |
| 註冊證持有商 | 其餘 16 項 | 26 |
| 製劑類別 | 單一成分 | 38 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 40 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-atenolol-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：氣喘（含內因性、過敏性）、房室傳導阻滯、雷諾氏病、第 1 型與第 2 型糖尿病及糖尿病酮酸中毒、肝衰竭、胰臟炎、全身性紅斑性狼瘡、乾癬、痛風、過敏性休克、無尿等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 中度：Epinephrine、Hydrocortisone、Bupropion、Morphine、Atropine、Triamcinolone、Betamethasone、Budesonide、多種鈣鹽
  - 輕度：Acetylsalicylic acid、Aluminum hydroxide、Attapulgite

正式的警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測沒有任何臨床試驗或直接研究的文獻支持，僅為模型預測，證據等級為 L5。
- Atenolol 本身已用於高血壓，此預測更像既有用途的延伸；且惡性高血壓屬緊急狀況，通常不以口服藥物處理。

**若要推進需要：**
- 取得直接研究 atenolol 用於惡性高血壓腎病變的臨床或觀察性資料
- 取得詳細的作用機轉資料（MOA）
- 取得香港仿單的核准適應症、警語與禁忌
- 釐清與現行急性降壓標準治療的定位差異

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「&#124; 核准數 &#124; 至少 20 張單方許可證（清單可能不完整） &#124;」→「&#124; 核准數 &#124; 見上列「許可證數」（包括單一成分與複方） &#124;」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「下列為資料中列出的 20 張單方許可證（總數至少 20 張，清單可能不完整），此」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 40 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

