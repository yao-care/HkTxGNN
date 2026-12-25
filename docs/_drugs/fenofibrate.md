---
layout: default
title: Fenofibrate
parent: 僅模型預測 (L5)
nav_order: 369
evidence_level: L5
indication_count: 1
monitor_inn: "FENOFIBRATE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Fenofibrate：預測新適應症為膽固醇酯轉運蛋白缺乏症（證據等級 L5）。原適應症：知識圖譜記錄的關聯：高三酸甘油脂血症、高脂血症、家族性高脂血症、低 α 脂蛋白血症"
---

# Fenofibrate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Fenofibrate：從高三酸甘油脂血症到膽固醇酯轉運蛋白缺乏症
{: .text-alpha }

## 一句話總結

Fenofibrate 是一種 PPAR-alpha 促效劑，知識圖譜中記錄其與高三酸甘油脂血症、高脂血症等血脂異常相關。
TxGNN 模型預測它可能對**膽固醇酯轉運蛋白缺乏症 (Cholesterol-ester Transfer Protein Deficiency)** 有效，
但目前**沒有臨床試驗**，僅有 **3 篇**前臨床或機轉性文獻，且皆未直接研究此疾病，證據偏弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯：高三酸甘油脂血症、高脂血症、家族性高脂血症、低 α 脂蛋白血症（許可證資料未載明核准適應症文字） |
| 預測新適應症 | 膽固醇酯轉運蛋白缺乏症 |
| TxGNN 預測分數 | 0.9961 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 20 張／共 20 張） |
| 許可證數 | 20 張（有效 20 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fenofibrate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Antara 的活性部分為 fenofibric acid。Fenofibric acid 在動物及人體中的藥理作用，已透過口服投予 fenofibrate 進行研究。臨床上所見 fenofibric acid 的調節血脂作用，已在基因轉殖小鼠體內試驗及人類肝細胞培養體外試驗中，以 PPAR alpha 受體的活化加以解釋。」英文原文："The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor."（[DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce)，版本日期 2025-10-01；查閱日期 2026-11-19）。根據已知資訊與所收集的文獻，Fenofibrate 屬於 PPAR-alpha 促效劑，可提升 HDL-C 並降低三酸甘油脂，作用包括上調 ApoA-I／ApoA-II 與脂蛋白脂解酶，以及誘導磷脂轉運蛋白 (PLTP) 表現（PMID 11342537）。

膽固醇酯轉運蛋白缺乏症的特徵是 HDL-C 顯著升高、膽固醇酯轉運受損。Fenofibrate 與此疾病的連結屬於間接的藥理學關聯：兩者涉及重疊的 HDL 代謝路徑（PLTP、HDL 重塑），且有研究將 fenofibrate 與 CETP 抑制劑併用於小鼠（PMID 20332533）。然而，沒有證據顯示 fenofibrate 能治療 CETP 缺乏狀態。

此外，CETP 缺乏本身已呈現高 HDL-C，使用升 HDL 的藥物臨床理由並不明確。0.996 的高分較可能反映脂質代謝基因在網絡上的鄰近性，而非已驗證的療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | 前臨床／機轉研究 | J Cardiovasc Pharmacol Ther | 在表現人類 ApoB-100 與 CETP 的基因轉殖小鼠中，CETP 抑制（torcetrapib）合併 PPARα 促效（fenofibrate）可提升 HDL-C 並降低 LDL-C |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | 前臨床／機轉研究 | J Biol Chem | 小鼠經 fenofibrate 處理後，PLTP 基因被誘導，造成 HDL 增大 |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | 機轉／觀察性研究 | Front Physiol | 血漿 HDL 與糞便膽固醇排出及膽固醇流出能力缺乏相關，顯示 HDL 功能的重要性 |

以上文獻皆未直接研究膽固醇酯轉運蛋白缺乏症的患者或治療效果。

<!-- review:begin hk-lt-20261225-fenofibrate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Fenofibrate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00261352](https://clinicaltrials.gov/study/NCT00261352) | GALLANT 14 Tesaglitazar vs. Metformin and Fenofibrate | Phase 3 | Terminated | 1000 | Research Site | 2005-03 – 2006-12 |
| [NCT01320345](https://clinicaltrials.gov/study/NCT01320345) | The Fenofibrate And Microvascular Events in Type 1 Diabetes Eye. | Phase 3 | Active Not Recruiting | 412 | Prince of Wales Hospital | 2016-11-03 – 2026-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-fenofibrate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59427 | FENOGET CAP 200MG | 單一成分 | CHARIOT PHARMA LIMITED | 有效 |
| HK-50649 | LIPANTHYL SUPRA TAB 160MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-53289 | LEXEMIN CAP 100MG | 單一成分 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 有效 |
| HK-59426 | FENOGET CAP 67MG | 單一成分 | CHARIOT PHARMA LIMITED | 有效 |
| HK-67885 | LIPANTHYL MICRO CAPSULES 267MG | 單一成分 | ABBOTT LAB LTD | 有效 |

上表列出其中 5 張（共 20 張）。

<!-- licenses:end -->

此處僅列出 5 張主要許可證，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-fenofibrate-1 -->

> **查核更正（2026-11-24）**：原文為「其餘共 19 張」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69066 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-fenofibrate-1 -->

<!-- review:begin hk-lf-20261225-fenofibrate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fenofibrate 在資料中有 20 項註冊，其中 20 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fenofibrate | 17 |
| 有效成分組合（註冊名單原文） | fenofibrate; simvastatin | 2 |
| 有效成分組合（註冊名單原文） | fenofibrate; pravastatin sodium | 1 |
| 註冊證持有商 | ABBOTT LAB LTD | 5 |
| 註冊證持有商 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 3 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 3 |
| 註冊證持有商 | CHARIOT PHARMA LIMITED | 2 |
| 註冊證持有商 | 其餘 4 項 | 4 |
| 製劑類別 | 單一成分 | 17 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 20 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fenofibrate-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：肝衰竭、肝病、胰臟炎、膽囊疾病、膽結石、血小板減少、肌病變與橫紋肌溶解、腎功能受損、貧血，以及白血球減少、嗜中性球低下等血液疾病。
- **藥物交互作用**：資料庫共查得 100 筆，以下為列出的中度交互作用：
  - 降血糖藥：acetohexamide、chlorpropamide、glimepiride、glipizide、glyburide
  - 各類胰島素（人類胰島素、aspart、degludec、detemir、glargine、glulisine、lispro 等）
  - 其他：chenodeoxycholic acid、esomeprazole

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究此疾病的臨床試驗或文獻，證據等級僅為 L5，預測主要來自模型分數。
- 此疾病本身已有高 HDL-C，使用升 HDL 的藥物臨床理由不明確。

**若要推進需要：**
- 釐清 CETP 缺乏症中使用 fenofibrate 的臨床目標（例如是否為合併高三酸甘油脂血症的情況）
- 取得詳細的作用機轉資料與香港仿單的警語、禁忌資料
- 針對 CETP 缺乏症患者或相關模型進行直接研究，再重新評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「其餘共 19 張」→「張數與有效張數見本頁快速總覽與「香港上市資訊」的」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 20 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

