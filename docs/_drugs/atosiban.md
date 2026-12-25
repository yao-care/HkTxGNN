---
layout: default
title: Atosiban
parent: 僅模型預測 (L5)
nav_order: 82
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Atosiban：預測新適應症為原發性遺傳性青光眼 (Primary Hereditary Glaucoma)（證據等級 L5）。原適應症：許可證未列適應症文字"
monitor_inn: "ATOSIBAN"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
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

## Atosiban：從早產宮縮抑制到原發性遺傳性青光眼
{: .text-alpha }

## 一句話總結

Atosiban 是催產素／血管加壓素受體拮抗劑，在香港已有多張注射劑許可證，臨床上用於抑制早產宮縮（此用途出自藥理資料，香港許可證本身未列適應症文字）。
TxGNN 模型預測它可能對**原發性遺傳性青光眼 (Primary Hereditary Glaucoma)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證未列適應症文字；藥理資料顯示為抑制早產宮縮（妊娠 24–33 週） |
| 預測新適應症 | 原發性遺傳性青光眼 (Primary Hereditary Glaucoma) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Atosiban 作用機轉（非官方翻譯）：「催產素受體拮抗劑」。英文原文："Oxytocin receptor antagonist"（[ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據藥理資料，atosiban 是催產素受體（OXTR）與血管加壓素 V1A 受體的拮抗劑，並與 V1B、V2 受體有交互作用。

目前沒有任何資料把這條路徑與遺傳性青光眼連結起來。高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，不代表生物學證據，也不代表已證實的機轉。催產素／血管加壓素受體影響房水動力或眼壓的說法，目前屬推測，缺乏資料支持。

其他高分預測（開角型青光眼、脫髮相關疾病等）同樣沒有試驗或文獻。唯一有文獻的是「血管疾病」（第 6 名），但內容多為催產素的心臟保護前臨床研究，並非測試 atosiban 本身。這類研究甚至提示，拮抗催產素可能抵消其保護作用。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前沒有針對原發性遺傳性青光眼的文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64913 | ATOSIBAN SOLUTION FOR INJECTION 6.75MG/0.9ML | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-66350 | ATOSIBAN CONCENTRATE FOR SOLUTION FOR INFUSION 37.5MG/5ML | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-64911 | ATOSIBAN CONCENTRATE FOR SOLUTION FOR INFUSION 37.5MG/5ML | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-48228 | TRACTOCILE SOLN FOR INJ 7.5MG/ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |
| HK-48229 | TRACTOCILE CONC FOR SOL FOR INF 7.5MG/ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-atosiban-1 -->

> **查核更正（2026-12-01）**：原文為「（共 7 張有效許可證，以上列出 5 張；劑型欄位依品名推斷。）」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-atosiban-1 -->

<!-- review:begin hk-lf-20261225-atosiban-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Atosiban 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | atosiban (as acetate) | 7 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 2 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 2 |
| 註冊證持有商 | FERRING PHARMACEUTICALS LTD | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-atosiban-1 -->

## 安全性考量

- **藥物交互作用（藥理標靶）**：資料顯示 atosiban 作用於血管加壓素 V1A、V1B、V2 受體及催產素受體，目前未提供具體的藥物間交互作用分級。
- **相關安全訊號**：一項新生兒世代研究（PMID 30646165）探討早產兒暴露於抑制宮縮藥物與腦室內出血、死亡之關聯。這是需留意的安全訊號，並非 atosiban 專屬結論。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 青光眼相關預測僅有模型分數，沒有臨床試驗、文獻或可成立的機轉連結（證據等級 L5）。
- 作用機轉資料與仿單安全資訊也尚未取得。

**若要推進需要：**
- 補齊 DrugBank 的作用機轉資料，並取得香港衛生署仿單的警語與禁忌症。
- 針對催產素／血管加壓素受體與眼壓、房水動力的關聯，做系統性文獻回顧與前臨床驗證。
- 評估給藥途徑的可行性：目前香港許可證皆為注射或輸注劑型，眼科用藥可能需要另行開發劑型。
- 另可考慮優先研究證據相對較多的「血管疾病」方向，但需先釐清拮抗劑與催產素心臟保護作用可能相反的問題。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301) |
| 2026-12-01 | 「（共 7 張有效…劑型欄依品名推斷）」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

