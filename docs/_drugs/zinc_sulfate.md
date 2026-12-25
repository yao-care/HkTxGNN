---
layout: default
title: Zinc Sulfate
parent: 僅模型預測 (L5)
nav_order: 955
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "ZINC SULFATE"
predicted_indications: ["pharyngitis", "nasal cavity disease", "acute laryngopharyngitis", "congenital prothrombin deficiency"]
description: "Zinc Sulfate：預測新適應症為咽炎 (pharyngitis)（證據等級 L5）。香港藥劑製品註冊：7 張（有效 7 張）"
---

# Zinc Sulfate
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

## Zinc Sulfate: 咽炎 (pharyngitis)
{: .text-alpha }

## 一句話總結

Zinc Sulfate（硫酸鋅）是一種鋅補充與微量元素成分，目前在香港有多張含本藥成分的許可證（皆為複方）。
TxGNN 模型預測它可能對**咽炎 (pharyngitis)** 有效，但目前僅有 **1 個相關的臨床試驗**和 **2 篇文獻**，且直接針對咽炎的證據為陰性或僅為間接證據，證據等級為 L5。

<!-- review:begin hk-lic-20261124d-zinc_sulfate-1 -->

> **查核更正（2026-11-24）**：原文為「目前在香港有多張單一成分許可證。」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-zinc_sulfate-1 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 咽炎 (pharyngitis) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Zinc Sulfate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「鋅是一種必需微量元素。鋅可作為多種酶的輔因子，包括 DNA 聚合酶、RNA 聚合酶、醇去氫酶及鹼性磷酸酶。鋅是蛋白質結構摺疊的協調者，例如「鋅指」(Zinc finger) 模體的摺疊，該模體可與多種蛋白質、脂質及核酸交互作用。」英文原文："Zinc is an essential trace element. Zinc functions as a cofactor of various enzymes including DNA polymerases, RNA polymerases, alcohol dehydrogenase, and alkaline phosphatases. Zinc is a coordinator of protein structural folding, such as folding of “Zinc finger” motif that interacts with a variety of proteins, lipids, and nucleic acids."（[DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757)，版本日期 2026-03-04；查閱日期 2026-11-19）。根據已知資訊，鋅在口咽部可能具有局部作用，包括抗病毒活性、調節發炎反應，以及支持黏膜修復。這是機轉上的推測，並非來自已證實的臨床療效。

不過，現有研究並不支持此推測。唯一直接針對咽炎的隨機試驗（PMID 23720981）探討的是放射線誘發的口腔黏膜炎與咽炎，並未顯示硫酸鋅有助益。鋅口含錠的試驗（NCT02405832）則針對插管後的術後喉嚨痛，屬於相關但不同的情況，不能等同於咽炎。

因此，這個高分預測目前主要是模型推算的結果，缺乏直接的臨床療效證據。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02405832](https://clinicaltrials.gov/study/NCT02405832) | 不適用 | 完成 | 87 | 隨機、雙盲、安慰劑對照，評估術前口服鋅口含錠對術後喉嚨痛發生率的影響；族群為插管後患者，非感染性咽炎 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23720981](https://pubmed.ncbi.nlm.nih.gov/23720981/) | 2013 | RCT | J Med Assoc Thai | 評估硫酸鋅補充對頭頸癌患者放射線誘發口腔黏膜炎與咽炎的效果；未顯示明確助益 |
| [20123362](https://pubmed.ncbi.nlm.nih.gov/20123362/) | 2010 | 病例報告／觀察性 | Oral Surg Oral Med Oral Pathol Oral Radiol Endod | 探討扁桃腺切除術後長期味覺異常與鋅缺乏的可能關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-46124 | OPTO-PHARM EYE WASH | 複方 | PERFECT GROUPS LTD | 有效 |
| HK-46363 | V-ROHTO EYE DROPS | 複方 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 有效 |
| HK-40758 | NEW EYE RUBY EYE DROPS | 複方 | ENG AN TRADING COMPANY LIMITED | 有效 |
| HK-60855 | SMOFKABIVEN PERIPHERAL EMULSION FOR INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-60482 | SMOFKABIVEN EMULSION FOR INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-zinc_sulfate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Zinc Sulfate 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | alanine; arginine; calcium chloride; fish oil; glucose; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium sulfate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate; sodium glycerophosphate; soya oil; taurine; threonine; triglycerides medium-chain; tryptophan; tyrosine; valine; zinc sulfate | 3 |
| 有效成分組合（註冊名單原文） | boric acid; sodium chloride; zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | allantoin; magnesium potassium aspartate; naphazoline hydrochloride; zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | allantoin; chlorphenamine maleate; chondroitin sulfate sodium; naphazoline hydrochloride; potassium magnesium l-aspartate; zinc sulfate | 1 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; biotin; bisbentiamine; calcium glycerophosphate; calcium pantothenate; choline bitartrate; copper sulfate; cyanocobalamin; dextrin; ergocalciferol; folic acid; gelatin hydrolysate; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; magnesium sulfate; manganese sulfate; nicotinamide; phytomenadione; potassium chloride; potassium iodide; pyridoxine hydrochloride; riboflavin; rice bran oil; sodium ascorbate; sodium dihydrogen phosphate dihydrate; sodium ferrous citrate; threonine; tryptophan; valine; vitamin A; vitamin E (as tocoferil acetate); zinc sulfate | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 3 |
| 註冊證持有商 | PERFECT GROUPS LTD | 1 |
| 註冊證持有商 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 1 |
| 註冊證持有商 | ENG AN TRADING COMPANY LIMITED | 1 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 1 |
| 製劑類別 | 複方 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-zinc_sulfate-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到多項交互作用，其中中度者包括 alendronic acid、risedronic acid、ibandronate（雙磷酸鹽類）、tetracycline 及 baloxavir marboxil；其餘多為輕度（如多種皮質類固醇與免疫抑制劑）。鋅可能與部分藥物在腸道結合而降低吸收，併用時宜錯開服藥時間。

其他警語與禁忌資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 直接針對咽炎（放射線誘發）的隨機試驗未顯示硫酸鋅有益，其餘證據僅為術後喉嚨痛等相關情況的間接資料，因此證據等級為 L5。
- TxGNN 分數雖高（0.9985），但缺乏支持療效的臨床證據，不足以推進。

**若要推進需要：**
- 針對感染性咽炎、以硫酸鋅或鋅製劑進行的隨機對照試驗
- 明確的作用機轉資料，以及適合咽喉局部使用的劑型與途徑評估
- 完整的安全性資料（警語、禁忌症），可由原廠仿單取得

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757) |
| 2026-11-24 | 「目前在香港有多張單一成分許可證。」→「目前在香港有多張含本藥成分的許可證（皆為」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

