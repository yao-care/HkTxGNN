---
layout: default
title: Cetirizine
parent: 僅模型預測 (L5)
nav_order: 180
drugbank_id: DB00341
evidence_level: L5
indication_count: 3
monitor_inn: "Cetirizine"
predicted_indications: ["nasal cavity disease", "rosacea conjunctivitis", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-11-24
description: "Cetirizine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：80 張（有效 77 張）"
---

# Cetirizine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Cetirizine：H1 抗組織胺藥 → 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Cetirizine 是一種抗組織胺藥物，常見於過敏性症狀的治療。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
目前**沒有臨床試驗**，僅有 **5 篇文獻**（多為綜述與不直接針對本藥的研究）作為背景參考。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 77 張／共 80 張） |
| 許可證數 | 80 張（有效 77 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cetirizine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Cetirizine hydrochloride 是 hydroxyzine 在人體內的代謝物，屬於抗組織胺藥；其主要作用是經由選擇性抑制周邊 H 1 -受體所介導。Cetirizine hydrochloride 的抗組織胺活性已在多種動物及人體模型中獲得明確證實。」英文原文："Cetirizine hydrochloride, a human metabolite of hydroxyzine, is an antihistamine; its principal effects are mediated via selective inhibition of peripheral H 1 -receptors. The antihistaminic activity of cetirizine hydrochloride has been clearly documented in a variety of animal and human models."（[DailyMed: Quzyttir (cetirizine hydrochloride) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=573770f6-b76e-f6ba-e063-6294a90aa54d)，版本日期 2026-09-22；查閱日期 2026-11-19）。根據已知資訊，Cetirizine 屬於 H1 受體拮抗劑（抗組織胺藥），而 H1 受體存在於神經末梢、平滑肌與腺體細胞，競爭性阻斷組織胺結合是此類藥物的主要作用方式。

鼻腔黏膜的充血、腫脹與黏液分泌，部分由組織胺介導，因此 H1 阻斷在機轉上可能減輕鼻腔發炎與症狀。文獻中的綜述也討論了 H1 抗組織胺藥在過敏性鼻炎及相關上呼吸道發炎的角色。

不過，「鼻腔疾病」是範圍很廣的類別，所蒐集的文獻多為一般性綜述、其他藥物的前臨床研究，以及一篇中藥動物實驗，並沒有針對 Cetirizine 與特定鼻腔疾病的直接研究。因此這項預測目前只能視為模型提示，需要先縮小到更具體的疾病。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11291777](https://pubmed.ncbi.nlm.nih.gov/11291777/) | 2000 | Review | Allergy | H1 抗組織胺藥的主要作用為競爭性阻斷 H1 受體，並討論其在過敏性鼻炎中的其他抗過敏機轉 |
| [37970776](https://pubmed.ncbi.nlm.nih.gov/37970776/) | 2023 | Review | Vestnik otorinolaringologii | 從發病機轉角度探討鼻與鼻竇發炎性疾病的治療選擇 |
| [35818943](https://pubmed.ncbi.nlm.nih.gov/35818943/) | 2022 | Review | Vestnik otorinolaringologii | 現代 H1 抗組織胺藥用於合併急性呼吸道感染的過敏性鼻炎患者 |
| [9301130](https://pubmed.ncbi.nlm.nih.gov/9301130/) | 1997 | 前臨床（其他藥物） | Arerugi | 研究 betotastine 於實驗性過敏性鼻炎的效果，Cetirizine 與 terfenadine 作為比較藥物，呈劑量依賴性抑制 |
| [36116201](https://pubmed.ncbi.nlm.nih.gov/36116201/) | 2022 | 前臨床（動物，無關介入） | Phytomedicine | 疏風解毒膠囊透過 AMPK/mTOR 自噬路徑改善過敏性鼻炎小鼠的嗅覺功能 |

## 香港上市資訊

目前香港有 Cetirizine 單方製劑登記，以下為部分許可證：

<!-- review:begin hk-lic-20261117-cetirizine-1 -->

> **查核更正（2026-11-24）**：原文為「目前香港有 Cetirizine 單方製劑登記，以下為部分許可證（資料可能不完整）：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-cetirizine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44760 | CETZIE TAB 10MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-66054 | CETIRIZINE DIHYDROCHLORIDE SANDOZ TABLETS 10MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68223 | CETIRIZINE DIHYDROCHLORIDE TABLETS 10MG | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-68344 | HOVID CETIRIZINE TABLETS 10MG | 單一成分 | HOVID LIMITED | 有效 |
| HK-53013 | CETIRIZINE F.C. TAB 10MG | 單一成分 | VAST RESOURCES PHARMACEUTICAL LTD | 有效 |

上表列出其中 5 張（共 80 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cetirizine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cetirizine 在資料中有 80 項註冊，其中 77 項仍在現行名單，3 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cetirizine hydrochloride | 74 |
| 有效成分組合（註冊名單原文） | cetirizine hydrochloride; pseudoephedrine hydrochloride | 3 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 6 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 6 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 6 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 4 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 3 |
| 註冊證持有商 | 其餘 40 項 | 52 |
| 製劑類別 | 單一成分 | 74 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 77 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cetirizine-1 -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料顯示共有 100 筆交互作用紀錄，其中列出的中度等級包括 Bupropion、Dronabinol、Loperamide、Metoclopramide、Morphine、Nabilone、Opium、Sibutramine、Difenoxin、Diphenoxylate 等，多與中樞神經抑制或鎮靜加成效應相關，合併使用時需留意。
- 其他警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究 Cetirizine 用於鼻腔疾病的臨床試驗或文獻，現有文獻多為綜述與其他藥物的前臨床研究，證據僅達 L5（模型預測）。
- 「鼻腔疾病」範圍過廣，無法據此設計具體的評估方向。

**若要推進需要：**
- 將預測縮小為具體且非現有標示的鼻腔疾病亞型
- 取得詳細的作用機轉資料
- 針對該亞型的 Cetirizine 臨床或觀察性研究
- 香港仿單的警語與禁忌症資料，以完成安全性篩選

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前香港有 Cetirizine 單方製劑登記，以下為部分許可證（資料可能不完整」→「目前香港有 Cetirizine 單方製劑登記，以下為部分許」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Quzyttir (cetirizine hydrochloride) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=573770f6-b76e-f6ba-e063-6294a90aa54d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 77 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

