---
layout: default
title: Iloprost
parent: 僅模型預測 (L5)
nav_order: 458
evidence_level: L5
indication_count: 4
monitor_inn: "ILOPROST"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "pulmonary arteriovenous malformation (disease)", "diffuse alopecia areata"]
last_modified_at: 2026-11-24
description: "Iloprost：預測新適應症為單純性頭皮毛髮稀少症 (hypotrichosis simplex of the scalp)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Iloprost
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Iloprost: 單純性頭皮毛髮稀少症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Iloprost 是一種前列環素（prostacyclin）類似物，知識圖譜中記錄的原適應症為肺動脈高壓。
TxGNN 模型預測它可能對**單純性頭皮毛髮稀少症 (hypotrichosis simplex of the scalp)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 單純性頭皮毛髮稀少症 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Iloprost 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Iloprost是前列環素PGI 2的合成類似物。Iloprost是一種血管擴張劑，並可抑制血小板凝集。」英文原文："Iloprost is a synthetic analog of prostacyclin PGI 2. Iloprost is a vasodilator and inhibits platelet aggregation."（[DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4)，版本日期 2026-08-13；查閱日期 2026-11-19）。根據已知資訊，Iloprost 是穩定的前列環素 (PGI2) 類似物，作用於 IP 受體，可使血管擴張並抑制血小板凝集。

理論上，血管擴張可能改善毛囊周圍微循環，而前列腺素訊號確實會影響毛髮週期（PGF2α、PGE2 類似物促進生長，PGD2 則抑制）。但 PGI2 對毛髮的作用尚未被證實。

此外，單純性毛髮稀少症是遺傳性疾病（如 CDSN、APCDD1、RPL21 等基因變異），血管擴張劑不太可能矯正根本缺陷。0.995 的高分只是模型預測，不等於有實際療效。

其他排名較前的預測同樣僅為模型輸出，且皆無試驗或文獻佐證：

| 排名 | 預測疾病 | TxGNN 分數 | 評語 |
|------|---------|-----------|------|
| 2 | 先天性毛髮稀少伴粟丘疹 (congenital hypotrichosis milia) | 0.9933 | 罕見遺傳性毛髮與皮膚疾病，無明確機轉依據 |
| 3 | 肺動靜脈畸形 (pulmonary arteriovenous malformation) | 0.9931 | 屬結構性血管分流，通常以栓塞治療；血管擴張甚至可能惡化分流或低血氧 |
| 4 | 瀰漫性圓禿 (diffuse alopecia areata) | 0.9910 | 屬自體免疫疾病，僅有鬆散的理論關聯，目前研發focus在 JAK 抑制劑 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50560 | ILOMEDIN 20 INJ 20MCG/ML | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |

<!-- licenses:end -->

廠商為 BAYER HEALTHCARE LIMITED，屬單一成分製劑，狀態見上表。

<!-- review:begin hk-lic-20261201s-iloprost-1 -->

> **查核更正（2026-12-01）**：原文為「屬單一成分製劑，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-iloprost-1 -->

<!-- review:begin hk-lf-20261225-iloprost-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Iloprost 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | iloprost (as trometamol) | 1 |
| 註冊證持有商 | BAYER HEALTHCARE LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-iloprost-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單內容）：肝衰竭、慢性阻塞性肺病（COPD）、低血壓、肺水腫、支氣管疾病。
- **藥物交互作用**：共查得 100 筆，以下為部分中度交互作用：
  - 擬交感神經類：Epinephrine、Ephedrine、Ephedrine（鼻用）、Fenfluramine、Dexfenfluramine、Sibutramine
  - SGLT2 抑制劑：Canagliflozin、Dapagliflozin、Empagliflozin、Ertugliflozin
  - 其他：Acetylsalicylic acid（阿斯匹靈）、吸入型速效胰島素、Mannitol、Glycerin、Papaverine

完整警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 四個預測適應症皆無臨床試驗或文獻支持，證據等級為 L5，且遺傳性毛髮稀少症的病因與血管擴張機轉缺乏明確關聯。
- 此藥在知識圖譜中被記錄有低血壓等禁忌關聯，若無明確效益依據，不宜推進。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，並評估 PGI2 訊號與毛囊的機轉關聯
- 取得香港衛生署仿單，釐清警語與禁忌
- 進行前臨床研究（如毛囊培養或動物模型），確認對毛髮生長是否有作用
- 釐清給藥途徑：目前香港僅有注射劑型，用於頭皮疾病的可行性（如局部給藥）尚待評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4) |
| 2026-12-01 | 「屬單一成分製劑，狀態為有效。…」→「屬單一成分製劑，狀態見上表。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

