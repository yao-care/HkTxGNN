---
layout: default
title: Desogestrel
parent: 僅模型預測 (L5)
nav_order: 260
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Desogestrel：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：香港許可證資料未載明適應症文字（依其上市形式為口服避孕藥）"
monitor_inn: "DESOGESTREL"
predicted_indications: ["amenorrhea (disease)", "blunt duct adenosis of breast", "apocrine adenosis of breast", "acne (disease)", "fat necrosis of breast", "breast abscess", "lactation disease", "breast adenosis", "primary ovarian failure", "symptomatic form of fragile X syndrome in female carrier"]
---

# Desogestrel
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Desogestrel:從避孕到閉經 (Amenorrhea)
{: .text-alpha }

## 一句話總結

Desogestrel 是一種第三代黃體素（progestin），在香港以口服避孕藥成分上市。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，
目前有 **1 個臨床試驗**（與本藥直接關聯性低）和 **11 篇文獻**，證據多為間接或類別層級，屬於研究假說階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明適應症文字（依其上市形式為口服避孕藥） |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold（列為研究問題，暫不推進） |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Desogestrel 作用機轉（非官方翻譯）：「黃體素受體促效劑」。英文原文："Progesterone receptor agonist"（[ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Desogestrel 是黃體素類藥物，可抑制下視丘－腦下垂體－卵巢軸，常與乙炔雌二醇（ethinylestradiol）合併作為複方口服避孕藥使用。

在下視丘性寡經／閉經（例如運動員）的情況下，複方口服避孕藥可提供外源性雌激素與黃體素支持，使撤退性出血恢復規律，並可能有助於維持骨密度。不過這只是改善症狀（月經缺失），並不能恢復自身的排卵功能，因此其關聯性屬於「支持性」而非「疾病修飾性」。

其他排名較高的預測（如乳房腺病、乳房膿瘍、原發性卵巢衰竭等）幾乎沒有臨床或文獻證據，其分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，也非治療依據。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00946192](https://clinicaltrials.gov/study/NCT00946192) | Phase 3 | 完成 | 121 | 研究年輕運動員的脂肪、荷爾蒙與月經狀態，並評估經皮或口服雌激素對骨密度的效果；未顯示 Desogestrel 為受試介入，僅屬族群層面相關（關聯性 C 級） |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11725730](https://pubmed.ncbi.nlm.nih.gov/11725730/) | 2001 | Cohort | J Reprod Med | 評估不同乙炔雌二醇劑量的口服避孕藥對下視丘性寡經年輕女性骨流失的影響 |
| [35261299](https://pubmed.ncbi.nlm.nih.gov/35261299/) | 2022 | Cohort | Gynecol Endocrinol | 比較 Drospirenone 單方藥與 Desogestrel 0.075 mg 的出血模式；Desogestrel 週期控制較差，可能出現不規則出血或閉經 |
| [8218004](https://pubmed.ncbi.nlm.nih.gov/8218004/) | 1993 | 比較性臨床研究 | Br J Obstet Gynaecol | 比較含 Desogestrel 150 μg 搭配 20 μg 或 30 μg 乙炔雌二醇的避孕效果、週期控制與副作用 |
| [8447356](https://pubmed.ncbi.nlm.nih.gov/8447356/) | 1993 | 耐受性研究 | Am J Obstet Gynecol | Desogestrel/乙炔雌二醇的耐受性；口服避孕藥有多項避孕以外的健康益處 |
| [3161265](https://pubmed.ncbi.nlm.nih.gov/3161265/) | 1985 | 藥效學研究 | Acta Obstet Gynecol Scand Suppl | 評估 Desogestrel 單用及合併使用的雄性素活性，背景涉及多囊卵巢與閉經 |
| [8513962](https://pubmed.ncbi.nlm.nih.gov/8513962/) | 1993 | 未分類 | Fertil Steril | GnRH 促效劑與低劑量口服避孕藥用於子宮內膜異位症骨盆痛的比較 |
| [8324604](https://pubmed.ncbi.nlm.nih.gov/8324604/) | 1993 | Review | Br Med Bull | 複方口服避孕藥的安全性、有效性與使用方式 |
| [1436906](https://pubmed.ncbi.nlm.nih.gov/1436906/) | 1992 | Review | Obstet Gynecol Surv | 介紹 gestodene、norgestimate、desogestrel 三種新型黃體素 |
| [2576257](https://pubmed.ncbi.nlm.nih.gov/2576257/) | 1989 | Review | Int J Fertil | 含 gestodene 的三相避孕藥臨床概述，Desogestrel 為對照組 |
| [1604074](https://pubmed.ncbi.nlm.nih.gov/1604074/) | 1992 | Review | Rev Med Liege | 荷爾蒙避孕概述 |

以上文獻多為綜述或避孕藥類別層級研究，沒有針對 Desogestrel 治療閉經的安慰劑對照試驗。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67627 | BREDICON TABLETS 0.075MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-33400 | MERCILON TAB | 複方 | ORGANON HONG KONG LIMITED | 有效 |
| HK-42856 | NOVYNETTE TAB | 複方 | MEKIM LTD | 有效 |
| HK-28591 | MARVELON TAB | 複方 | ORGANON HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

含本藥成分的許可證包括單一成分與複方製劑（含與 ethinyloestradiol 的複方；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261124b-desogestrel-1 -->

> **查核更正（2026-11-24）**：原文為「4 張許可證均為單方、有效狀態，無已註銷者。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-desogestrel-1 -->

---

<!-- review:begin hk-lf-20261225-desogestrel-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Desogestrel 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | desogestrel; ethinyloestradiol | 3 |
| 有效成分組合（註冊名單原文） | desogestrel | 1 |
| 註冊證持有商 | ORGANON HONG KONG LIMITED | 2 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 製劑類別 | 複方 | 3 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-desogestrel-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自藥物－疾病禁忌關聯，並非仿單內容）：高血壓、癲癇、卟啉症、肝臟疾病、膽囊疾病、高血糖／糖尿病、高三酸甘油脂血症、高鈣血症、甲狀腺功能低下、全身性紅斑狼瘡、氣喘、乳癌、血栓性靜脈炎、子宮肌瘤等。
- **藥物交互作用**：共查得 43 筆，其中列出的多為中度（Moderate）等級，主要涉及降血糖藥物，可能影響血糖控制，例如：
  - 胰島素類（degludec、detemir、glulisine、aspart 等）
  - Metformin、Rosiglitazone、Nateglinide
  - DPP-4 抑制劑（Alogliptin、Linagliptin）
  - GLP-1 促效劑（Liraglutide、Lixisenatide、Albiglutide）
  - SGLT2 抑制劑（Dapagliflozin、Ertugliflozin）
  - 其他：Aprepitant、Glycerol phenylbutyrate、Metreleptin

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一的相關臨床試驗與 Desogestrel 的直接關聯性低，文獻多為綜述或類別層級資料，目前僅能視為研究問題。
- 複方口服避孕藥對下視丘性閉經僅能改善症狀，且知識圖譜顯示多項潛在禁忌，需謹慎評估風險與效益。

**若要推進需要：**
- 取得針對 Desogestrel（含單方與複方）治療閉經的對照試驗或高品質觀察性研究
- 補充詳細的作用機轉資料（MOA）
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌
- 評估目標族群（如運動員、青少女）的血栓與代謝風險，並與雌激素替代療法作比較
- 釐清各許可證的劑型與核准適應症資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533) |
| 2026-11-24 | 「4 張許可證均為單方、有效狀態，無已註銷者。」→「含本藥成分的許可證包括單一成分與複方製劑（含與 ethiny」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

