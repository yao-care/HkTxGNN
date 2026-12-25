---
layout: default
title: Ciclesonide
parent: 僅模型預測 (L5)
nav_order: 195
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Ciclesonide：預測新適應症為異位性皮膚炎 (Atopic Eczema)（證據等級 L5）。原適應症：氣喘、內因性氣喘、過敏性氣喘、過敏性鼻炎、血管運動性鼻炎"
monitor_inn: "CICLESONIDE"
predicted_indications: ["atopic eczema", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "bronchitis", "contact dermatitis"]
---

# Ciclesonide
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

## Ciclesonide：從氣喘與過敏性鼻炎到異位性皮膚炎
{: .text-alpha }

## 一句話總結

Ciclesonide 是一種吸入型皮質類固醇前驅藥，原本用於氣喘與過敏性鼻炎。
TxGNN 模型預測它可能對**異位性皮膚炎 (Atopic Eczema)** 有效，
但目前**沒有臨床試驗**，也**沒有直接相關文獻**支持，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 氣喘、內因性氣喘、過敏性氣喘、過敏性鼻炎、血管運動性鼻炎 |
| 預測新適應症 | 異位性皮膚炎 (Atopic Eczema) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ciclesonide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ciclesonide 是一種前驅藥，經口吸入後會被酵素水解為具藥理活性的代謝物 C21-desisobutyryl-ciclesonide（des-ciclesonide 或 RM1）。Des-ciclesonide 具有抗發炎活性，其對糖皮質素受體的親和力為母化合物的 120 倍，為 dexamethasone 的 12 倍。」英文原文："Ciclesonide is a prodrug that is enzymatically hydrolyzed to a pharmacologically active metabolite, C21-desisobutyryl-ciclesonide (des-ciclesonide or RM1) following oral inhalation. Des-ciclesonide has anti-inflammatory activity with affinity for glucocorticoid receptors that is 120 times greater than the parent compound and 12 times greater than dexamethasone."（[DailyMed: Alvesco (ciclesonide) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6112fb-78ef-43cf-8ae3-36370eb45468)，版本日期 2025-02-28；查閱日期 2026-11-19）。根據已知資訊，Ciclesonide 是吸入型皮質類固醇，進入體內後經酯酶活化為 des-ciclesonide，作用於糖皮質素受體，產生抗發炎效果。

異位性皮膚炎的核心是皮膚的過敏性發炎，局部皮質類固醇本身就是標準治療。因此從抗發炎機轉來看，此預測具有合理性。

不過這屬於類別層級的推論。Ciclesonide 目前的劑型是吸入與鼻用，資料中沒有確立的皮膚外用劑型，也沒有針對此適應症的研究。其他排名較高的預測還包括異位性皮膚炎的重複條目（dermatitis, atopic，分數 0.9973）、支氣管炎（0.9970）與接觸性皮膚炎（0.9925），同樣缺乏直接證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

（補充：在其他預測適應症中，支氣管炎有一篇芬蘭 COPD 指引 [PMID 25515181](https://pubmed.ncbi.nlm.nih.gov/25515181/)，僅為吸入型類固醇的間接證據；接觸性皮膚炎有一篇病例報告 [PMID 22957490](https://pubmed.ncbi.nlm.nih.gov/22957490/)，指出吸入型 budesonide 引起全身過敏性皮膚炎，並與 ciclesonide 在貼膚試驗中有交叉反應，屬於安全性訊號，並非療效證據。）

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53034 | ALVESCO 80 INHALER 80MCG/ACTUATION | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-59322 | OMNARIS NASAL SPRAY 50MCG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-53035 | ALVESCO 160 INHALER 160MCG/ACTUATION | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ciclesonide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ciclesonide 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ciclesonide | 3 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ciclesonide-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜關聯，非仿單文字）：單純疱疹病毒角膜炎、腎上腺皮質功能不全、愛迪生氏症、骨質疏鬆（含停經後骨質疏鬆）、黴菌感染、皮癬菌病、高眼壓、青光眼、寄生蟲感染。
- **藥物交互作用**：共查得 63 筆，以下為主要項目：
  - 重度：Cladribine
  - 中度：Clarithromycin、Miconazole、Cobicistat、Atazanavir、Fosamprenavir、Amprenavir、Boceprevir、Ceritinib、Conivaptan、Fostamatinib、Insulin human（吸入型速效）、Abametapir（外用）
  - 輕度：Formoterol、Salbutamol、Arformoterol
  - 其中多個中度交互作用屬於 CYP3A4 抑制劑類，使用時需留意。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9996），但沒有任何臨床試驗或文獻，證據等級僅為 L5。
- 現有劑型為吸入與鼻用，缺乏皮膚外用的劑型依據，且有皮質類固醇交叉過敏的安全性訊號。

**若要推進需要：**
- 補充作用機轉資料，並釐清 ciclesonide 在皮膚局部的活化與藥效。
- 評估是否有外用劑型或給藥途徑的可行性。
- 進行文獻與臨床試驗的系統性檢索，並與現有局部類固醇做比較。
- 取得香港衛生署仿單，完成警語與禁忌症的安全性審查。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Alvesco (ciclesonide) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6112fb-78ef-43cf-8ae3-36370eb45468) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

