---
layout: default
title: Chlortetracycline
parent: 僅模型預測 (L5)
nav_order: 189
drugbank_id: DB09093
evidence_level: L5
indication_count: 8
monitor_inn: "Chlortetracycline"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "otitis externa", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
last_modified_at: 2026-11-24
description: "Chlortetracycline：預測新適應症為感染後血管炎 (postinfectious vasculitis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Chlortetracycline
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Chlortetracycline：四環素類抗生素 → 感染後血管炎 (postinfectious vasculitis)
{: .text-alpha }

## 一句話總結

Chlortetracycline 是四環素類抗生素。
TxGNN 模型預測它可能對**感染後血管炎 (postinfectious vasculitis)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 感染後血管炎 (postinfectious vasculitis) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Chlortetracycline 作用機轉（非官方翻譯）：「細菌 70S 核糖體抑制劑」。英文原文："Bacterial 70S ribosome inhibitor"（[ChEMBL CHEMBL2146063 (chlortetracycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063)，CC BY-SA 3.0；查閱日期 2026-12-01）。Chlortetracycline 屬於四環素類抗生素，一般認為此類藥物除抗菌外，還可能具有抗發炎作用，例如抑制基質金屬蛋白酶（MMP）、減少嗜中性白血球趨化。

感染後血管炎屬於免疫介導的血管損傷。從理論上看，四環素類的抗發炎作用可能作用於這類病變，但這只是推測的關聯。作用機轉已連同出處引用於上文（[ChEMBL](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063)）。

整體而言，0.9982 的分數僅代表模型預測，並無臨床或文獻證據驗證。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-06476 | CHLORTRALIM EYE OINT 1% | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |

<!-- licenses:end -->

此許可證為眼用軟膏（依品名判斷），為單一成分製劑，狀態見上表。

<!-- review:begin hk-lic-20261201s-chlortetracycline-1 -->

> **查核更正（2026-12-01）**：原文為「此許可證為眼用軟膏（依品名判斷），為單一成分製劑，目前有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-chlortetracycline-1 -->

<!-- review:begin hk-lf-20261225-chlortetracycline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Chlortetracycline 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlortetracycline hydrochloride | 1 |
| 註冊證持有商 | ATLANTIC PHARMACEUTICAL LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-chlortetracycline-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測，沒有針對感染後血管炎的臨床試驗或文獻，證據等級為 L5。
- 作用機轉資料缺漏，無法確認藥理上的連結。

**若要推進需要：**
- 補充 chlortetracycline 的作用機轉資料
- 搜尋並評估針對感染後血管炎的臨床前或臨床研究
- 取得香港原廠仿單，完成警語與禁忌症的安全性篩查
- 評估給藥途徑是否適合（目前本地許可證為眼用製劑，全身性疾病可能不適用）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前有效」→「狀態見上表」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2146063 (chlortetracycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2146063 (chlortetracycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

