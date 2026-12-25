---
layout: default
title: Valproic Acid
parent: 僅模型預測 (L5)
nav_order: 923
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "VALPROIC ACID"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
description: "Valproic Acid：預測新適應症為三叉神經腫瘤 (trigeminal nerve neoplasm)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Valproic Acid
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

## Valproic Acid: 三叉神經腫瘤 (trigeminal nerve neoplasm)
{: .text-alpha }

## 一句話總結

Valproic Acid（丙戊酸）是廣譜抗癲癇藥物，原本用於癲癇、躁期雙極性情感障礙與失神性癲癇。
TxGNN 模型預測分數最高的新適應症是**三叉神經腫瘤 (Trigeminal Nerve Neoplasm)**，但目前沒有相關臨床試驗，只有 **1 篇**間接相關的病例系列文獻，證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 三叉神經腫瘤 (trigeminal nerve neoplasm) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

> 備註：排名第 1 的預測雖然分數最高，但證據最弱。其他預測的概況如下。

| 排名 | 預測適應症 | 分數 | 證據等級 | 建議 |
|------|-----------|------|---------|------|
| 1 | 三叉神經腫瘤 | 0.9997 | L5 | Hold |
| 3 | 三叉神經痛 (Trigeminal Neuralgia) | 0.9983 | L4 | 列為研究問題 |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Valproic Acid 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Valproic acid 在胃腸道中解離為 valproate 離子。Valproate 發揮抗癲癇作用的機轉尚未確立。有人提出其對癲癇的活性與腦中 γ-胺基丁酸（GABA）濃度增加有關。」英文原文："Valproic acid dissociates to the valproate ion in the gastrointestinal tract. The mechanisms by which valproate exerts its antiepileptic effects have not been established. It has been suggested that its activity in epilepsy is related to increased brain concentrations of gamma-aminobutyric acid (GABA)."（[DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f)，版本日期 2025-05-23；查閱日期 2026-11-19）。根據文獻，丙戊酸是已確立的廣譜抗癲癇藥，作用包括阻斷鈉離子通道、增強 GABA 神經傳導，以及抑制 T 型鈣離子通道。

**三叉神經腫瘤（排名 1）：** 這是 TxGNN 模型（深度學習）的預測，分數可能反映模型從相關疾病之間學到的相似性，並非生物學證據。唯一檢索到的文獻是 Sturge-Weber 症候群（一種伴隨癲癇的神經皮膚疾病）的病例系列，並非三叉神經腫瘤研究，關聯可能來自相關神經疾病的癲癇處置。丙戊酸在前臨床環境中有 HDAC 抑制相關的抗腫瘤活性，但沒有針對此腫瘤類型的直接證據。

**視覺性癲癇與驚嚇性癲癇：** 這兩者屬於反射性癲癇，丙戊酸是這類癲癇的常用藥物，機轉上合理，性質上較接近原適應症的延伸，而非真正的新用途。驚嚇性癲癇有小規模的直接證據：一項研究探討丙戊酸對癲癇病人聽覺驚嚇反射的影響，另有過度驚嚇症 (hyperekplexia) 病例對丙戊酸反應良好的報告。

**三叉神經痛：** 鈉離子通道阻斷與 GABA 增強可能降低神經痛的陣發性過度興奮。卡馬西平是第一線藥物，丙戊酸在較早期的報告中屬第二線或輔助選項。

---

## 臨床試驗證據

目前無相關臨床試驗登記（5 個預測適應症皆無）。

---

## 文獻證據

以下以排名第 1 的預測（三叉神經腫瘤）為主。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales espanoles de pediatria | 回顧 14 例 Sturge-Weber 症候群的臨床特徵與治療反應，並非三叉神經腫瘤研究，屬間接證據 |

**其他預測的代表性文獻（供參考）：**

| 預測適應症 | PMID | 年份 | 類型 | 期刊 | 主要發現 |
|-----------|------|------|------|------|---------|
| 視覺性癲癇 | [20200383](https://pubmed.ncbi.nlm.nih.gov/20200383/) | 2010 | RCT | N Engl J Med | 比較乙琥胺、丙戊酸與拉莫三嗪用於兒童失神性癲癇，屬間接證據 |
| 視覺性癲癇 | [30592252](https://pubmed.ncbi.nlm.nih.gov/30592252/) | 2019 | Review | Curr Neuropharmacol | 丙戊酸從分子機轉到臨床證據的回顧 |
| 驚嚇性癲癇 | [29262725](https://pubmed.ncbi.nlm.nih.gov/29262725/) | 2018 | Cohort | Clin EEG Neurosci | 分析丙戊酸對癲癇病人聽覺驚嚇反應的影響 |
| 驚嚇性癲癇 | [2496695](https://pubmed.ncbi.nlm.nih.gov/2496695/) | 1989 | Case report | Pediatr Neurol | 青少年起病的過度驚嚇症，丙戊酸治療後症狀完全緩解 |
| 驚嚇性癲癇 | [6424556](https://pubmed.ncbi.nlm.nih.gov/6424556/) | 1984 | Review | Ann Neurol | 過度驚嚇症病例中，丙戊酸等藥物明顯降低異常驚嚇反應 |
| 三叉神經痛 | [1774173](https://pubmed.ncbi.nlm.nih.gov/1774173/) | 1991 | Review | Headache | 三叉神經痛的藥物處置回顧，列丙戊酸為有效抗癲癇藥之一 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39205 | EPILIM CHRONO TAB 500MG | 複方 | SANOFI HONG KONG LIMITED | 有效 |
| HK-39203 | EPILIM CHRONO TAB 200MG | 複方 | SANOFI HONG KONG LIMITED | 有效 |
| HK-39204 | EPILIM CHRONO TAB 300MG | 複方 | SANOFI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為 SANOFI HONG KONG LIMITED 持有的複方製劑，狀態見上表。

<!-- review:begin hk-lic-20261124d-valproic_acid-1 -->

> **查核更正（2026-11-24）**：原文為「持有的單一成分製劑，」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-valproic_acid-1 -->

<!-- review:begin hk-lic-20261201s-valproic_acid-1 -->

> **查核更正（2026-12-01）**：原文為「狀態均為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-valproic_acid-1 -->

<!-- review:begin hk-lic-20261201s-valproic_acid-2 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為 SANOFI HONG KONG LIMITED」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-valproic_acid-2 -->

---

<!-- review:begin hk-lf-20261225-valproic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Valproic Acid 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sodium valproate; valproic acid | 3 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 3 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-valproic_acid-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物與疾病關聯資料，並非仿單文字）：焦慮症、神經官能症、輕鬱症、肝病、腎病、胰臟炎、膽囊疾病、血液疾病、血小板低下、紫質症（含遺傳性紫質症與紫質代謝疾病）、尿素循環障礙相關疾病（胺甲醯磷酸合成酶 I 缺乏症、高精胺酸血症、瓜胺酸血症）、認知障礙、輸尿管積膿。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - **重大 (Major)**：Glycerol phenylbutyrate
  - **中度 (Moderate)**：Bupropion、Morphine、Acetylsalicylic acid（阿斯匹靈）、Clarithromycin、Metoclopramide、Dronabinol、Nabilone、Difenoxin、Diphenoxylate、活性碳
  - **輕微 (Minor)**：Cimetidine、Esomeprazole、各種制酸劑（氫氧化鋁、碳酸鈣、氧化鎂等）
- 文獻另提到肝毒性、致畸胎性、血小板低下與多種藥物交互作用，在三叉神經痛等神經痛適應症中需與替代藥物比較權衡。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**（針對排名第 1 的三叉神經腫瘤）

**理由：**
- 分數雖高，但來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病相似性，並非生物學證據；目前沒有臨床試驗，唯一文獻與該腫瘤無直接關係。
- 視覺性癲癇與驚嚇性癲癇可個別以 **Proceed with Guardrails** 推進，三叉神經痛與排尿誘發性癲癇則列為研究問題。這些方向與原適應症高度相近，屬延伸而非真正的新用途。

**若要推進需要：**
- 取得香港衛生署核准的仿單，確認適應症、警語與禁忌（目前為阻擋性資料缺口）。
- 補充作用機轉資料（MOA）。
- 針對三叉神經腫瘤，需有前臨床或臨床資料支持 HDAC 抑制等抗腫瘤機轉。
- 針對視覺性與驚嚇性癲癇，進行系統性文獻回顧，評估丙戊酸相對於現有標準治療的價值。
- 針對育齡女性等高風險族群（致畸胎性）與肝功能、血小板，建立安全性監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f) |
| 2026-11-24 | 「持有的單一成分製劑，」→「持有的複方製劑，」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「狀態均為有效」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「三張許可證皆為 SANOFI…」→「上表所列許可證皆為 SANOFI…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

