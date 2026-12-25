---
layout: default
title: Misoprostol
parent: 僅模型預測 (L5)
nav_order: 592
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Misoprostol：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：資料未登載"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Misoprostol：從（原適應症未登載）到閉經 (Amenorrhea)
{: .text-alpha }

## 一句話總結

Misoprostol 是前列腺素 E1 (PGE1) 類似物，已在香港上市，但本次整理的資料中未登載其核准適應症。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，但目前**沒有臨床試驗**，僅有 **7 篇文獻**，且文獻多半談的是早期妊娠終止，並非用 misoprostol 治療閉經，直接證據薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未登載 |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9964 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 diclofenac sodium and misoprostol（含 Misoprostol 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Misoprostol Misoprostol為一種合成的PGE1類似物，具有抑制胃酸分泌及保護黏膜的特性。Misoprostol可增加碳酸氫鹽及黏液的生成，但已證實此作用見於200 mcg及以上的劑量，而此等劑量亦具抑制胃酸分泌作用。」英文原文："Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory."（[DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3)，版本日期 2026-08-31；查閱日期 2026-11-19）。根據已知資訊，Misoprostol 是 PGE1 類似物，能誘發子宮收縮與子宮頸軟化，作用於子宮內膜與子宮肌層，因此與生殖及月經生理在機轉上有合理的關聯。

不過，檢索到的文獻主要是 misoprostol（多與 mifepristone 併用）用於早期妊娠終止及稽留流產處置。在這些情境中，閉經只是妊娠相關的臨床背景，並非治療目標。沒有任何一項研究評估 misoprostol 是否能恢復月經。

因此，0.9964 的 TxGNN 分數屬於計算模型的預測，並未獲得直接臨床證據的支持。

另一個排名較低的預測是「非典型主動脈縮窄」(atypical coarctation of aorta，分數 0.9930，無任何臨床試驗或文獻)。這可能來自 PGE1 類別層級的連結（alprostadil 用於維持新生兒動脈導管通暢），但 misoprostol 為口服／陰道給藥，並無維持導管通暢的用途，且有已知致畸胎風險，機轉依據薄弱、安全性不利，不建議作為優先方向。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | RCT | Reprod Sci | 744 位閉經 ≤35 天女性，比較低劑量 mifepristone 併自行服用 misoprostol 與院內給藥於超早期藥物流產的療效、安全性與接受度 |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | RCT（劑量範圍） | Reprod Sci | 2500 位超早期妊娠女性，mifepristone 由 150 降至 50 mg，隔日接續 200 µg 口服 misoprostol，評估完全流產率 |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | 臨床研究 | Hum Reprod | 預期月經前使用低劑量 mifepristone 併 misoprostol 預防非預期妊娠的可行性與效果 |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | 臨床研究 | J Obstet Gynaecol Res | 低劑量 mifepristone 併自行服用 misoprostol 終止早期妊娠的安全性與療效 |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | 臨床研究/回顧 | BMJ | 稽留流產與無胚胎妊娠的藥物處置 |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Review | J Obstet Gynaecol Can | 子宮內膜燒灼術於異常子宮出血的處置 |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | 病例報告 | Cureus | 妊娠急性脂肪肝的診斷挑戰（閉經僅為病人表現之一） |

以上文獻均未直接評估 misoprostol 治療閉經。

---

<!-- review:begin hk-lt-20261225-misoprostol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Misoprostol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03675672](https://clinicaltrials.gov/study/NCT03675672) | Prevention of Recurrent Ulcer Bleeding in Patients With Idiopathic Gastroduodenal Ulcer | Phase 4 | Recruiting | 154 | Endoscopy Center, Prince of Wales Hospital, Shatin | 2018-06-21 – 2027-03-31 |
| [NCT01156688](https://clinicaltrials.gov/study/NCT01156688) | A Prospective Randomized Comparison Trial on the Use of Mifepristone With Sublingual or Buccal Misoprostol for Medical Abortions of Less Than 9 Weeks… | Phase 4 | Completed | 90 | Family Planning Association | 2010-08 – 2011-08 |
| [NCT01199159](https://clinicaltrials.gov/study/NCT01199159) | Preoperative Misoprostol in Reducing Blood Loss in Total Abdominal Hysterectomy (TAH) | N/A | Completed | 77 | University of Hong Kong | 2007-01 – 2008-04 |
| [NCT01475318](https://clinicaltrials.gov/study/NCT01475318) | Study on Combined Use of Letrozole, Mifepristone and Misoprostol in Termination of Pregnancy | N/A | Unknown | 50 | Joyce Chai | 2011-10 – 2012-06 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-misoprostol-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-26808 | CYTOTEC TAB 200MCG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-56461 | APO-MISOPROSTOL TAB 200MCG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-64599 | MEDABON TABLETS | 複方 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-misoprostol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Misoprostol 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | misoprostol | 2 |
| 有效成分組合（註冊名單原文） | mifepristone; misoprostol | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 2 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-misoprostol-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯，非仿單原文）：高血壓、肝衰竭／肝病、膽囊疾病、充血性心衰竭、發炎性腸道疾病、氣喘、物質濫用／依賴、凝血疾病、中風／腦血管疾病、心肌梗塞、血紅素病變／貧血、藥物性肝損傷、心血管疾病、活動性消化性潰瘍、非感染性腦膜炎。
- **藥物交互作用**（共 100 筆，列出主要項目）：
  - 重大 (Major)：Dinoprostone（外用）
  - 中度 (Moderate)：氧化鎂、氫氧化鎂、碳酸鎂、Magaldrate（含鎂制酸劑）、Quinapril
  - 輕度 (Minor)：碳酸鈣、氫氧化鋁、碳酸氫鈉、檸檬酸鈉、Naproxen
- **致畸胎風險**：妊娠早期暴露與血管破壞型缺陷及 Moebius 序列有關。

仿單的警語與禁忌資訊，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 閉經的預測僅來自模型計算，檢索到的文獻皆為妊娠終止情境，並無 misoprostol 恢復月經的直接證據，也沒有相關臨床試驗。
- 機轉資料不足，且藥物具有致畸胎風險，目前不適合推進。

**若要推進需要：**
- 補齊詳細的作用機轉資料，並釐清 PGE1 類似物如何影響月經週期
- 取得香港仿單的核准適應症、警語與禁忌，完成安全性篩檢
- 以閉經（非妊娠相關）為目標族群，檢索或設計臨床前與臨床研究
- 評估生育年齡女性使用的風險管理計畫（避孕與妊娠排除）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

