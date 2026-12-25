---
layout: default
title: Cefoperazone
parent: 僅模型預測 (L5)
nav_order: 171
evidence_level: L5
indication_count: 9
monitor_inn: "CEFOPERAZONE"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "gout", "bronchitis", "meningococcal infection", "infectious otitis media", "IgG4-related sclerosing cholangitis"]
last_modified_at: 2026-11-24
description: "Cefoperazone：預測新適應症為硬化性膽管炎 (sclerosing cholangitis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Cefoperazone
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

## Cefoperazone：第三代頭孢菌素類抗生素 → 硬化性膽管炎 (sclerosing cholangitis)
{: .text-alpha }

## 一句話總結

Cefoperazone 是一種注射用第三代頭孢菌素類抗生素，在香港已有上市許可證。
TxGNN 模型預測它可能對**硬化性膽管炎 (sclerosing cholangitis)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬電腦模型的預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 硬化性膽管炎 (sclerosing cholangitis) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Cefoperazone 作用機轉（非官方翻譯）：「細菌青黴素結合蛋白抑制劑」。英文原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482)，CC BY-SA 3.0；查閱日期 2026-12-01）。Cefoperazone 屬於頭孢菌素類抗生素，一般作用於細菌細胞壁合成，用於細菌感染。

理論上，Cefoperazone 主要經膽汁排泄，因此可能影響與膽管炎相關的細菌感染。但這只是推測：沒有證據顯示它能治療硬化性膽管炎本身的病程（一種慢性、纖維化性的膽管疾病）。

因此，這個高分預測目前只能視為電腦運算所得的假說，尚無臨床或文獻佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61003 | CEFOPERAZONE AND SULBACTAM FOR INJECTION 1G (SHENZHEN LIJIAN) | 複方 | CEUTICAL TRADING COMPANY LIMITED | 有效 |
| HK-63480 | SITANDING POWDER FOR SOLUTION FOR INJECTION 1G | 複方 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-56893 | NASPALUN FOR INTRAVENOUS INJ | 複方 | MAIN LIFE CORP LTD | 有效 |
| HK-32893 | SULPERAZON FOR INJ 500MG/500MG | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cefoperazone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cefoperazone 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cefoperazone (as sodium); sulbactam (as sodium) | 4 |
| 註冊證持有商 | CEUTICAL TRADING COMPANY LIMITED | 1 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cefoperazone-1 -->

## 安全性考量

- **藥物交互作用**：共查得 14 項中度交互作用，主要包括：
  - 胺基糖苷類抗生素（Kanamycin、Neomycin、Streptomycin、Amikacin、Gentamicin）
  - 抗凝血藥物（Warfarin、Heparin）
  - Ethanol、Chloramphenicol、Ethinylestradiol、Mycophenolic acid、Pemetrexed、Picosulfuric acid
- **需留意的相關疾病**：藥物資料庫顯示，在下列情況需特別謹慎：肝病、膽囊疾病、凝血異常、困難梭菌結腸炎、新生兒壞死性腸炎、先天性凝血酶原缺乏、維生素 K 缺乏出血症、消化系統及腸道疾病。這些資訊並非來自仿單內容。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 硬化性膽管炎沒有任何臨床試驗或文獻支持，證據等級為 L5，高分僅為模型預測。
- 抗生素缺乏針對此慢性纖維化性疾病的已知機轉，不建議推進。

**若要推進需要：**
- 補充詳細的作用機轉資料，並釐清與硬化性膽管炎病理的關聯
- 先進行文獻與臨床試驗的系統性檢索，確認是否有直接針對該疾病的研究
- 取得香港仿單的警語與禁忌症，完成安全性初步篩選
- 若要探討，宜限定為膽道細菌感染的輔助角度，並設計前臨床或小型探索性研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

