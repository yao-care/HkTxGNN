---
layout: default
title: Efmoroctocog Alfa
parent: 僅模型預測 (L5)
nav_order: 310
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Efmoroctocog Alfa：預測新適應症為偽性血管性血友病 (pseudo-von Willebrand disease)（證據等級 L5）。原適應症：血友病（hemophilia）"
monitor_inn: "EFMOROCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Efmoroctocog Alfa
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

## Efmoroctocog alfa：從 A 型血友病到偽性血管性血友病（pseudo-von Willebrand disease）
{: .text-alpha }

## 一句話總結

Efmoroctocog alfa 是重組 Fc 融合第八凝血因子（rFVIIIFc），原本用於血友病治療。
TxGNN 模型預測它可能對**偽性血管性血友病 (pseudo-von Willebrand disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅屬於模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 血友病（hemophilia）；女性帶因者的症狀性血友病 |
| 預測新適應症 | 偽性血管性血友病 (pseudo-von Willebrand disease) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Efmoroctocog Alfa 作用機轉（非官方翻譯）：「凝血因子 VIII 外源性蛋白質」。英文原文："Coagulation factor VIII exogenous protein"（[ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，efmoroctocog alfa 是重組 Fc 融合第八凝血因子，作用是補充缺乏的 FVIII 活性，其在血友病中的療效已被確立。

不過，偽性血管性血友病（血小板型 VWD）的成因是血小板 GPIbα 功能增強突變，使血小板與 VWF 過度結合，並加速高分子量 VWF 多聚體的清除。主要缺陷在血小板，而非 FVIII 缺乏，因此補充 FVIII 在機轉上沒有明確的直接依據；即使有 FVIII 的次發性下降，也只是間接影響。

高預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，不是生物學證據，也不代表實際療效。

### 其他預測適應症的機轉評估

TxGNN 另外預測了 9 個適應症，皆無臨床試驗或文獻佐證：

| 排名 | 預測適應症 | 分數 | 機轉合理性 |
|------|-----------|------|-----------|
| 2 | 血小板原發性釋放障礙 | 1.0000 | 缺陷在血小板顆粒釋放，FVIII 無法矯正 |
| 3 | Glanzmann 血小板無力症 | 1.0000 | 缺陷在 αIIbβ3 整合素，標準治療為血小板輸注與重組 FVIIa，依據薄弱 |
| 4 | Scott 症候群 | 0.9997 | FVIII 為 tenase 複合物輔因子，有鬆散關聯；但限制因素是缺乏促凝表面，僅屬推測 |
| 5 | 後天性凝血因子缺乏症 | 0.9995 | 機轉上最合理，但類別過於廣泛；後天性血友病 A 因抗體中和 FVIII，替代療法常無效 |
| 6 | 膠原蛋白受體缺陷所致出血傾向 | 0.9992 | 原發性血小板缺陷，與 FVIII 無關 |
| 7 | 先天性血小板減少所致出血性疾病 | 0.9992 | 出血源於血小板數量或功能，非 FVIII 缺乏 |
| 8 | 胎兒與新生兒同種免疫性血小板減少症 | 0.9984 | 免疫性血小板破壞，FVIII 不相關 |
| 10 | 血栓性血小板減少性紫斑症 (TTP) | 0.9972 | 屬高血栓風險疾病，補充 FVIII 理論上可能增加血栓風險，安全疑慮大於預期效益 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66996 | ELOCTATE POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 250IU | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-66994 | ELOCTATE POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 1000IU | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-66995 | ELOCTATE POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 2000IU | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-66997 | ELOCTATE POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 500IU | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分製劑，持證商為 SANOFI HONG KONG LIMITED。

<!-- review:begin hk-lic-20261201s-efmoroctocog_alfa-1 -->

> **查核更正（2026-12-01）**：原文為「以上 4 張許可證均為單一成分、現行有效，持證商為 SANOFI HONG KONG LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-efmoroctocog_alfa-1 -->

---

<!-- review:begin hk-lf-20261225-efmoroctocog_alfa-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Efmoroctocog Alfa 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | -; efmoroctocog alfa | 4 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 4 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-efmoroctocog_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，在藥物交互作用資料庫中查無相關紀錄。針對 TTP 這個預測適應症，需特別留意補充 FVIII 可能增加血栓風險。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都僅有模型預測（L5，唯一例外的「合併血管異常的 A 型血友病」為 L4，但屬於既有適應症的亞群），無任何臨床試驗或文獻佐證。
- 首要預測的偽性血管性血友病，其缺陷在血小板而非 FVIII，機轉上缺乏支持；TTP 還有潛在血栓風險。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，並完成機轉關聯分析。
- 取得香港衛生署仿單的警語與禁忌症，完成安全性初篩。
- 若要繼續探索，建議聚焦於機轉上較合理的「後天性凝血因子缺乏症」中的明確亞型，或「合併血管異常的 A 型血友病」，並先進行系統性文獻回顧。
- 對血小板功能障礙類疾病，除非有新的機轉證據，不建議投入進一步資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945) |
| 2026-12-01 | 「以上 4 張均單一成分、現行有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

