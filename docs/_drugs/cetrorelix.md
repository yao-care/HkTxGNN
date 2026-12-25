---
layout: default
title: Cetrorelix
parent: 僅模型預測 (L5)
nav_order: 181
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cetrorelix：預測新適應症為多毛症 (Hypertrichosis)（證據等級 L5）。原適應症：抑制接受控制性卵巢刺激之女性的早發性 LH 高峰"
monitor_inn: "CETRORELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Cetrorelix：從控制性卵巢刺激（抑制早發性 LH 高峰）到毛髮過多症（Hypertrichosis）
{: .text-alpha }

## 一句話總結

Cetrorelix 是一種 GnRH 受體拮抗劑，臨床上用於接受控制性卵巢刺激的女性，以抑制過早出現的 LH 高峰。
TxGNN 模型預測它可能對**多毛症 (Hypertrichosis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測（證據等級 L5）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 抑制接受控制性卵巢刺激之女性的早發性 LH 高峰（依藥理資料；香港許可證未載明適應症文字） |
| 預測新適應症 | 多毛症 (Hypertrichosis) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cetrorelix 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「GnRH 誘導腦下垂體前葉的促性腺細胞產生並釋放黃體生成素（LH）及濾泡刺激素（FSH）。由於週期中期雌二醇（E2）的正回饋，GnRH 的釋放增強，導致 LH 激增。」英文原文："GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge."（[DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79)，版本日期 2025-09-22；查閱日期 2026-11-19）。根據藥理資料，Cetrorelix 是作用於人類 GnRH₁ 受體（GNRHR）的拮抗劑，可抑制 LH／FSH 分泌，進而降低性腺的雄性素生成。

理論上，雄性素訊號下降可能影響依賴雄性素的毛髮生長。但多數多毛症（先天性、藥物誘發或代謝性）並非雄性素依賴型，因此機轉連結薄弱且屬推測。

TxGNN 的高分來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，並非生物學證據，亦無臨床或文獻佐證。排名前五的預測（毛髮過多症 0.9998、安布拉斯型全身性先天多毛症 0.9997、牙齒／牙周畸形症候群 0.9997、Dandy-Walker 畸形相關症候群 0.9996、遺傳性毛幹異常 0.9996）多屬發育或結構性疾病，GnRH 拮抗並無明確的藥理依據。

在其他預測中，機轉上最合理的是**中樞性性早熟**（GnRH 軸提前活化，抑制 GnRH 軸在機轉上說得通）。目前標準治療為長效 GnRH 促效劑，Cetrorelix 屬短效劑型且缺乏兒童資料，實用性受限，且同樣僅為預測。**家族性男性限定性性早熟**的缺陷位於 GnRH／LH 下游，單用 GnRH 拮抗劑預期無效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-46953 | CETROTIDE FOR INJ 0.25MG | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |
| HK-67739 | CETROTIDE POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 0.25MG | 單一成分 | MERCK PHARMACEUTICAL (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單方，持有人為 Merck Pharmaceutical (HK) Limited。

<!-- review:begin hk-lic-20261201s-cetrorelix-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單方、有效，持有人為 Merck Pharmaceutical (HK) Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-cetrorelix-1 -->

<!-- review:begin hk-lf-20261225-cetrorelix-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cetrorelix 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | -; cetrorelix (as acetate) | 2 |
| 註冊證持有商 | MERCK PHARMACEUTICAL (HK) LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cetrorelix-1 -->

## 安全性考量

- **藥物交互作用**：目前僅有藥理層面的資料，顯示作用標的為 GnRH₁ 受體，未有具體藥物間交互作用的分級資訊。

其餘安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測均無臨床試驗或文獻支持，僅有模型預測。排名第一的多毛症機轉連結薄弱，不建議推進。
- 香港許可證缺少適應症與仿單安全性資料，無法進入安全性初篩。

**若要推進需要：**
- 取得香港衛生署仿單，補齊適應症、警語與禁忌症
- 補充 DrugBank 的作用機轉資料
- 若要探索，建議優先評估**中樞性性早熟**：進行文獻回顧，並確認短效劑型與兒童用藥的可行性
- 多毛症需先釐清是否為雄性素依賴型，再決定是否有研究價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-01 | 「兩張皆單方、有效」→「上表所列皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

