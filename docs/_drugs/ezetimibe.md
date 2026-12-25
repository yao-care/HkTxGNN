---
layout: default
title: Ezetimibe
parent: 僅模型預測 (L5)
nav_order: 361
evidence_level: L5
indication_count: 1
monitor_inn: "EZETIMIBE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-15
description: "Ezetimibe：預測新適應症為膽固醇酯轉運蛋白缺乏症 (cholesterol-ester transfer protein deficiency)（證據等級 L5）。香港藥劑製品註冊：25 張（有效 24 張）"
---

# Ezetimibe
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

## Ezetimibe: 膽固醇酯轉運蛋白缺乏症 (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## 一句話總結

Ezetimibe 是一種降低膽固醇吸收的藥物，知識圖譜中記錄的相關用途為高脂血症、家族性高膽固醇血症與谷固醇血症。
TxGNN 模型預測它可能對**膽固醇酯轉運蛋白缺乏症 (Cholesterol-ester transfer protein deficiency)** 有效，但目前**沒有臨床試驗**，也沒有直接研究此疾病的文獻，證據僅停留在模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 膽固醇酯轉運蛋白缺乏症 (cholesterol-ester transfer protein deficiency) |
| TxGNN 預測分數 | 0.9909 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 24 張／共 25 張） |
| 許可證數 | 25 張（有效 24 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ezetimibe 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ezetimibe 藉由抑制小腸對膽固醇的吸收而降低血中膽固醇。Ezetimibe 的分子標靶已被證實為固醇轉運蛋白 Niemann-Pick C1-Like 1（NPC1L1），其參與腸道對膽固醇及植物固醇的攝取。」英文原文："Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols."（[DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9)，版本日期 2026-10-08；查閱日期 2026-11-19）。就一般藥理知識，ezetimibe 抑制 NPC1L1 介導的腸道膽固醇吸收，進而降低 LDL-C。

膽固醇酯轉運蛋白（CETP）缺乏症是一種遺傳性狀況，特徵為 HDL-C 明顯升高與脂蛋白代謝改變。兩者的關聯僅在於同屬脂質代謝路徑，屬間接連結。

TxGNN 的高分是網路式預測，並無臨床資料支持。CETP 缺乏通常屬良性，甚至可能具保護性，並沒有明確需要降 LDL 治療的未滿足需求，因此再利用的理由薄弱，任何療效的機轉基礎都不明確。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下列文獻皆未直接研究 CETP 缺乏症，僅提供脂質代謝的背景資訊。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Review | European Heart Journal | 回顧降脂治療的標靶，說明 LDL-C、三酸甘油酯、apoB 與 Lp(a) 對殘餘心血管風險的重要性 |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | 動物研究 | International Journal of Molecular Sciences | 以異合子 Ldlr 缺陷倉鼠評估 PCSK9 抗體對高脂血症與動脈粥樣硬化的效果 |

<!-- review:begin hk-lt-20261225-ezetimibe-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ezetimibe 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05613400](https://clinicaltrials.gov/study/NCT05613400) | Statin and Bone Health | Phase 4 | Unknown | 240 | Diabetes Centre, 2/F, Block L, Department of Medicine, Queen Mary Hospital | 2022-04-13 – 2025-06-30 |
| [NCT01763866](https://clinicaltrials.gov/study/NCT01763866) | LDL-C Assessment With PCSK9 Monoclonal Antibody Inhibition Combined With Statin Therapy-2 | Phase 3 | Completed | 2067 | Research Site | 2013-01-15 – 2013-12-04 |
| [NCT01763905](https://clinicaltrials.gov/study/NCT01763905) | Goal Achievement After Utilizing an Anti-PCSK9 Antibody in Statin Intolerant Subjects -2 | Phase 3 | Completed | 307 | Research Site | 2013-01-24 – 2013-11-19 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ezetimibe-1 -->

## 香港上市資訊

以下為本報告所整理的部分許可證，資料中未載明劑型與核准適應症文字。單方許可證如下：

<!-- review:begin hk-lic-20261117-ezetimibe-1 -->

> **查核更正（2026-11-24）**：原文為「以下為本報告所整理的部分許可證（清單可能不完整），資料中未載明劑型與核准適應症文字。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-ezetimibe-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66209 | LIPEZ TABLETS 10MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-65290 | ALZETIM TABLETS 10MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-68102 | JECEZETIM TABLETS 10MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-51223 | EZETROL TAB 10 MG | 單一成分 | ORGANON HONG KONG LIMITED | 有效 |
| HK-63988 | PMS-EZETIMIBE TABLETS 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |

上表列出其中 5 張（共 25 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ezetimibe-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ezetimibe 在資料中有 25 項註冊，其中 24 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ezetimibe | 14 |
| 有效成分組合（註冊名單原文） | ezetimibe; simvastatin | 6 |
| 有效成分組合（註冊名單原文） | atorvastatin (as calcium); ezetimibe | 3 |
| 有效成分組合（註冊名單原文） | bempedoic acid; ezetimibe | 1 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 7 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 4 |
| 註冊證持有商 | APT PHARMA LIMITED | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | 其餘 9 項 | 9 |
| 製劑類別 | 單一成分 | 14 |
| 製劑類別 | 複方 | 10 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 24 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ezetimibe-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：胰臟炎、肝臟疾病、膽囊疾病、肌病變、肌肉疾病、骨骼肌疾病、家族性週期性麻痺、物質濫用/依賴、橫紋肌溶解症、結節性筋膜炎。
- **藥物交互作用**：共查得 100 筆，以下為中度等級者：
  - Chenodeoxycholic acid
  - Eluxadoline
  - Rosuvastatin
  - Simvastatin

  其餘多數交互作用等級不明。

仿單的警語與禁忌資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或直接研究 CETP 缺乏症的文獻，僅有模型預測（L5）。
- CETP 缺乏通常屬良性表型，缺乏明確的治療需求，機轉連結也只是間接的。

**若要推進需要：**
- 先釐清 CETP 缺乏症是否有需要降 LDL-C 的臨床族群與未滿足需求。
- 補充 ezetimibe 的作用機轉資料，並進行機轉層面的連結分析。
- 取得香港仿單的警語、禁忌與核准適應症文字，以進行安全性篩選。
- 若仍要探索，先從基礎或觀察性研究開始，再考慮臨床試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為本報告所整理的部分許可證（清單可能不完整），資料中未載明劑型與核准適應症文」→「以下為本報告所整理的部分許可證，資料中未載明劑型與核准適應症」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 24 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

