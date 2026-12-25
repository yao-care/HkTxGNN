---
layout: default
title: Terlipressin
parent: 僅模型預測 (L5)
nav_order: 866
drugbank_id: DB02638
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Terlipressin"
predicted_indications: ["open-angle glaucoma", "primary hereditary glaucoma", "pulmonary hypertension", "kyphoscoliotic heart disease", "esotropia", "glaucoma 1, open angle", "headache disorder"]
description: "Terlipressin：預測新適應症為Open-angle glaucoma（證據等級 L5）。香港藥劑製品註冊：6 張（有效 6 張）"
---

# Terlipressin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Terlipressin: Open-angle glaucoma
{: .text-alpha }

## 一句話總結

Terlipressin 是血管加壓素 (vasopressin) 的長效類似物，香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但本報告所整理的資料中未載明其核准適應症。
TxGNN 模型預測的前幾名新適應症中，**肺動脈高壓 (Pulmonary Hypertension)** 是唯一有實際文獻支持的方向；目前無臨床試驗登記，文獻多為小規模血流動力學研究與個案報告，其餘預測（如青光眼）則完全沒有證據。

<!-- review:begin hk-lic-20261201s-terlipressin-1 -->

> **查核更正（2026-12-01）**：原文為「Terlipressin 是血管加壓素 (vasopressin) 的長效類似物，在香港已有 6 張有效許可證，但本報告所整理的資料中未載明其核准適應症。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-terlipressin-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Open-angle glaucoma |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold（僅作為研究問題，需先釐清安全性） |

> 說明：TxGNN 分數最高的是開角型青光眼 (0.9978)，但該預測沒有任何試驗或文獻支持（L5），也缺乏合理機轉，故本報告以有實際證據的肺動脈高壓為主軸，並在文末列出其他預測。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Terlipressin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Terlipressin 是一種合成血管加壓素類似物，對血管加壓素 V 1 受體的選擇性為 V 2 受體的兩倍。Terlipressin 既可作為離胺酸血管加壓素（lysine-vasopressin）的前驅藥，本身亦具有藥理活性。」英文原文："Terlipressin is a synthetic vasopressin analogue with twice the selectivity for vasopressin V 1 receptors versus V 2 receptors. Terlipressin acts as both a prodrug for lysine-vasopressin, as well as having pharmacologic activity on its own."（[DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354)，版本日期 2026-10-23；查閱日期 2026-11-19）。根據已知資訊，Terlipressin 是血管加壓素的合成類似物，作用於 V1 受體，造成內臟及全身血管收縮。

已發表的研究顯示，肝硬化合併肺動脈高壓或門脈肺高壓的病人使用 terlipressin 後，肺血管阻力與肺動脈壓下降（PMID 22893473、21733953），而其他血管收縮劑可能使肺動脈壓惡化。此外也有新生兒持續性肺高壓合併難治性休克的救援使用個案。看起來 terlipressin 對肺循環與全身循環的作用可能不同。

不過，這些結果都是小規模、特定情境的研究，且對象多為肝硬化病人，不能直接推論到一般肺動脈高壓。另外，資料中許多文獻其實談的是門脈高壓、肝腎症候群，與肺動脈高壓無關，不應視為支持證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下列出與肺動脈高壓較相關的文獻（資料中其餘多篇為門脈高壓、肝腎症候群或會議摘要集，相關性低，未列入）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22893473](https://pubmed.ncbi.nlm.nih.gov/22893473/) | 2012 | 臨床血流動力學研究 | Hepatobiliary Pancreat Dis Int | 7 位肝硬化合併肺高壓病人，首劑 2 mg terlipressin 降低肺血管阻力 |
| [21733953](https://pubmed.ncbi.nlm.nih.gov/21733953/) | 2012 | 臨床血流動力學研究（超音波） | Angiology | 比較肝硬化病人有無肺高壓時 terlipressin 對肺與全身血流動力學的不同影響 |
| [18280605](https://pubmed.ncbi.nlm.nih.gov/18280605/) | 2008 | 個案報告 | J Hepatol | 門脈肺高壓病人使用 terlipressin 一週後肺動脈壓明顯下降 |
| [15259082](https://pubmed.ncbi.nlm.nih.gov/15259082/) | 2004 | 超音波評估研究 | World J Gastroenterol | 評估 terlipressin 對肝硬化病人肺動脈收縮壓的影響 |
| [30971593](https://pubmed.ncbi.nlm.nih.gov/30971593/) | 2019 | 臨床研究 | Ann Card Anaesth | 心臟手術合併肺高壓病人，比較 terlipressin 與 norepinephrine 矯正 milrinone 引起的低血壓 |
| [32999121](https://pubmed.ncbi.nlm.nih.gov/32999121/) | 2020 | 個案報告 | Indian Pediatr | 早產兒持續性肺高壓合併難治性休克的救援治療 |
| [21292065](https://pubmed.ncbi.nlm.nih.gov/21292065/) | 2011 | 個案報告 | J Pediatr Surg | 先天性橫膈疝氣新生兒難治性肺高壓的救援治療 |
| [19624374](https://pubmed.ncbi.nlm.nih.gov/19624374/) | 2009 | 病例報告／系列 | Paediatr Anaesth | terlipressin 用於先天性橫膈疝氣的嚴重肺高壓 |
| [34179513](https://pubmed.ncbi.nlm.nih.gov/34179513/) | 2021 | 系統性回顧計畫書 | BMJ Paediatr Open | 規劃評估血管加壓素與 terlipressin 於早產兒低血壓或持續性肺高壓的療效與安全 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66715 | TERLIPRESSIN ACETATE EVER PHARMA SOLUTION FOR INJECTION 2MG/10ML | 單一成分 | EVER NEURO PHARMA (ASIA) LIMITED | 有效 |
| HK-68775 | TERLIPRESSIN AFT SOLUTION FOR INJECTION 1MG/8.5ML | 單一成分 | UNITED ITALIAN CORP (HK) LTD | 有效 |
| HK-68823 | TERLIPRESSIN ACETATE ALTAN SOLUTION FOR INJECTION 1MG/8.5ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-66714 | TERLIPRESSIN ACETATE EVER PHARMA SOLUTION FOR INJECTION 1MG/5ML | 單一成分 | EVER NEURO PHARMA (ASIA) LIMITED | 有效 |
| HK-61791 | GLYPRESSIN SOLUTION FOR INJECTION 1MG/8.5ML | 單一成分 | FERRING PHARMACEUTICALS LTD | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

（上表未列的另有 HK-36916 GLYPRESSIN 1MG/VIAL INJ WITH SOLVENT，同為 Ferring 產品、單方製劑。）

<!-- review:begin hk-lic-20261201s-terlipressin-2 -->

> **查核更正（2026-12-01）**：原文為「（另有 HK-36916 GLYPRESSIN 1MG/VIAL INJ WITH SOLVENT，同為 Ferring 產品，共 6 張有效單方許可證。）」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-terlipressin-2 -->

---

<!-- review:begin hk-lf-20261225-terlipressin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Terlipressin 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | terlipressin acetate | 5 |
| 有效成分組合（註冊名單原文） | -; terlipressin acetate | 1 |
| 註冊證持有商 | EVER NEURO PHARMA (ASIA) LIMITED | 2 |
| 註冊證持有商 | FERRING PHARMACEUTICALS LTD | 2 |
| 註冊證持有商 | UNITED ITALIAN CORP (HK) LTD | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-terlipressin-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

補充：本報告資料中的相關研究提醒，terlipressin 的全身血管收縮作用可能帶來缺血與呼吸衰竭風險，在右心負荷增加的病人尤需謹慎。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肺動脈高壓雖有一些血流動力學研究與個案報告支持，但規模小、對象特殊（多為肝硬化病人），且沒有任何已登記的臨床試驗，證據僅達 L3，只適合列為研究問題。
- 其餘高分預測（青光眼、遺傳性青光眼、斜視、甲狀腺機能亢進、頭痛、叢集型頭痛類疾病等）無試驗、無文獻、無合理機轉，皆為 L5；頭痛反而是此類藥物的已知副作用。

**若要推進需要：**
- 取得完整仿單，確認核准適應症、警語與禁忌症
- 補齊作用機轉資料
- 針對肺動脈高壓設計較大型的前瞻性研究（區分門脈肺高壓與其他類型），並先釐清缺血與呼吸衰竭的風險
- 若有意探討其他預測適應症，須先有機轉層面的合理假說

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |
| 2026-12-01 | 「已有 6 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「…共 6 張有效單方」→「上表未列的另有 HK-36916…單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

