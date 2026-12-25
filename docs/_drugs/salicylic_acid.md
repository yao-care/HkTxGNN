---
layout: default
title: Salicylic Acid
parent: 僅模型預測 (L5)
nav_order: 799
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Salicylic acid"
predicted_indications: ["papillary conjunctivitis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "rosacea conjunctivitis", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "myosclerosis", "brachyolmia"]
description: "Salicylic Acid：預測新適應症為乳頭狀結膜炎 (papillary conjunctivitis)（證據等級 L5）。香港藥劑製品註冊：100 張（有效 100 張）"
---

# Salicylic Acid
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

## Salicylic Acid: 乳頭狀結膜炎 (papillary conjunctivitis)
{: .text-alpha }

## 一句話總結

Salicylic acid（水楊酸）是常見的外用角質溶解劑與抗發炎成分，原本用於足癬、痤瘡、脂漏性皮膚炎、類風濕性關節炎、過敏性鼻炎等多種疾病。
TxGNN 模型預測它可能對**乳頭狀結膜炎 (Papillary Conjunctivitis)** 有效，
但目前**沒有臨床試驗也沒有文獻**支持，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 乳頭狀結膜炎 (papillary conjunctivitis) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 100 張／共 100 張） |
| 許可證數 | 100 張（有效 100 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Salicylic Acid 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「雖然 salicylic acid 治療疣的確切作用方式尚不明確，但其活性似乎與其角質溶解作用有關，此作用可機械性地去除受疣病毒感染的表皮細胞。」英文原文："Although the exact mode of action for salicylic acid in the treatment of warts is unknown, its activity appears to be associated with its keratolytic action, which results in mechanical removal of epidermal cells infected with wart viruses."（[DailyMed: Xalix (salicylic acid) prescribing information, Cintex Services, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41369b38-7f15-b597-e063-6394a90a614b)，版本日期 2025-10-15；查閱日期 2026-11-19）。一般認為水楊酸可能透過抑制 COX 酵素、減少前列腺素合成而發揮抗發炎作用，但這一點尚缺乏公開的生物活性數據佐證，也未能確認其主要分子標的。

乳頭狀結膜炎帶有過敏性／異位性發炎成分，而水楊酸已被用於過敏性鼻炎，因此模型的預測在概念上有一點關聯。

不過，現有資料並不支持眼部使用。外用水楊酸具有角質溶解作用且刺激性強，一般不適合用於眼睛。這個關聯屬於推測，僅建立在 TxGNN 預測分數上。

**其他高分預測的說明：** 排名前十的預測中，大多數是罕見遺傳性骨骼或發育異常疾病（如 brachyolmia、pseudoachondroplasia、acromesomelic dysplasia 等），並未找到合理的機轉關聯。這些分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分許可證：

<!-- review:begin hk-lic-20261117-salicylic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分許可證，以下列出 5 張：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-salicylic_acid-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61139 | TAWA CORN PLASTERS 32MG/STRIP | 單一成分 | BEST UNITED MARKETING LIMITED | 有效 |
| HK-59855 | MANNINGS CORN PLASTERS 50% | 單一成分 | MANNINGS O/B THE DAIRY FARM COMPANY, LIMITED | 有效 |
| HK-62936 | HC-SALICYLIC ACID OINTMENT 2%W/W | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-58293 | DECADOID CORN PLASTER 10% | 單一成分 | MING TAI PHARMACEUTICALS COMPANY O/B SURE BRILLIANT INDUSTRIAL LIMITED | 有效 |
| HK-61132 | EASTONECORN CORN PLASTERS 32MG/STRIP | 單一成分 | BEST UNITED MARKETING LIMITED | 有效 |

上表列出其中 5 張（共 100 張）。

<!-- licenses:end -->

從品名來看，多數產品為雞眼貼片（Corn Plasters）及軟膏，皆為外用製劑。

---

<!-- review:begin hk-lf-20261225-salicylic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Salicylic Acid 在資料中有 100 項註冊，其中 100 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | salicylic acid | 37 |
| 有效成分組合（註冊名單原文） | benzoic acid; boric acid; salicylic acid | 13 |
| 有效成分組合（註冊名單原文） | benzoic acid; salicylic acid | 8 |
| 有效成分組合（註冊名單原文） | camphor; menthol; phenol; salicylic acid | 5 |
| 有效成分組合（註冊名單原文） | lactic acid; salicylic acid | 5 |
| 有效成分組合（註冊名單原文） | betamethasone (as dipropionate); salicylic acid | 4 |
| 有效成分組合（註冊名單原文） | 其餘 19 項 | 28 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 13 |
| 註冊證持有商 | BEST UNITED MARKETING LIMITED | 12 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 10 |
| 註冊證持有商 | MING TAI PHARMACEUTICALS COMPANY O/B SURE BRILLIANT INDUSTRIAL LIMITED | 7 |
| 註冊證持有商 | EEC MARKETING | 6 |
| 註冊證持有商 | 其餘 30 項 | 52 |
| 製劑類別 | 複方 | 63 |
| 製劑類別 | 單一成分 | 37 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 100 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-salicylic_acid-1 -->

## 安全性考量

- **藥物交互作用**：藥理資料庫顯示水楊酸與 ASIC3（酸感應離子通道 3）有藥理關聯，但這是標的層級的資料，並非臨床上的藥物間交互作用，且未標示嚴重程度。

其餘安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻佐證，證據等級僅為 L5。
- 外用水楊酸具刺激性與角質溶解作用，不適合眼部使用，且機轉與安全性資料均不足。

**若要推進需要：**
- 取得並確認作用機轉（MOA）資料
- 取得香港仿單的警語與禁忌症資訊
- 針對水楊酸類藥物用於軸性脊椎關節炎進行文獻回顧，這是最合理的替代方向
- 若仍要探討眼部適應症，需先評估眼部耐受性與給藥途徑的可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分許可證，以下列出 5 張：」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xalix (salicylic acid) prescribing information, Cintex Services, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41369b38-7f15-b597-e063-6394a90a614b) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 100 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

