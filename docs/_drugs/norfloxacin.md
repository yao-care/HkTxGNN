---
layout: default
title: Norfloxacin
parent: 僅模型預測 (L5)
nav_order: 630
evidence_level: L5
indication_count: 10
monitor_inn: "NORFLOXACIN"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "punctate epithelial keratoconjunctivitis", "premalignant hematological system disease", "diffuse scleroderma", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-11-24
description: "Norfloxacin：預測新適應症為多株性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯：傷寒、沙門氏菌感染、泌尿道感染、支氣管炎、細菌性肺炎、痢疾等"
---

# Norfloxacin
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

## Norfloxacin：從細菌感染到多株性高黏滯症候群（預測）
{: .text-alpha }

## 一句話總結

Norfloxacin 是一種氟喹諾酮類抗菌藥，知識圖譜中記錄的原有用途包含泌尿道感染、傷寒、痢疾等細菌感染。
TxGNN 模型預測分數最高的新適應症為**多株性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome)**，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯：傷寒、沙門氏菌感染、泌尿道感染、支氣管炎、細菌性肺炎、痢疾等（香港許可證未提供核准適應症文字，無法確認核准適應症） |
| 預測新適應症 | 多株性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome) |
| TxGNN 預測分數 | 0.9970 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 5 張） |
| 許可證數 | 5 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Norfloxacin 作用機轉（非官方翻譯）：「拓撲異構酶IV抑制劑；細菌DNA旋轉酶抑制劑」。英文原文："Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor"（[ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9)，CC BY-SA 3.0；查閱日期 2026-11-19）。就已知的藥理類別而言，Norfloxacin 屬氟喹諾酮類抗菌藥，一般認為是抑制細菌 DNA 旋轉酶 (DNA gyrase) 與拓樸異構酶 IV，用於細菌感染。

多株性高黏滯症候群源於免疫球蛋白過多，並非細菌感染所致。抗菌藥物無法處理這個病理過程，因此**機轉上找不到合理的連結**。0.9970 的分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也沒有臨床試驗或文獻佐證，應視為模型假說而非可行的再利用方向。

**其他預測的新適應症（同為模型預測，供參考）：**

| 排名 | 預測疾病 | 分數 | 證據等級 | 說明 |
|------|---------|------|---------|------|
| 2 | 高澱粉酶血症 | 0.9970 | L5 | 實驗室指標異常，無機轉依據 |
| 3 | 先天性無白蛋白血症 | 0.9967 | L5 | 基因疾病，抗菌藥無法矯正 |
| 4 | 血型不合 | 0.9955 | L5 | 免疫血液學反應，無機轉依據 |
| 5 | 點狀上皮角膜結膜炎 | 0.9954 | L5 | 僅有間接文獻，未直接研究此疾病（見下方說明） |
| 6 | 癌前血液系統疾病 | 0.9948 | L5 | 無機轉依據 |
| 7 | 瀰漫性硬皮症 | 0.9944 | L5 | 無抗纖維化或免疫調節作用 |
| 8 | 單株免疫球蛋白病變 | 0.9942 | L5 | 文獻僅談抗藥性，非療效證據 |
| 9 | 伴隨週邊神經病變的血液疾病 | 0.9938 | L5 | 氟喹諾酮本身有週邊神經病變風險，不利使用 |
| 10 | 敗血性鼠疫 | 0.9937 | L5 | 僅有間接的動物/體外研究，無直接研究此疾病的 norfloxacin 證據 |

排名第 5 與第 10 的疾病所附文獻，分別談的是微孢子蟲角膜結膜炎和霍亂弧菌/鼠疫預防的動物實驗，並未直接以 norfloxacin 研究該預測疾病本身的療效，因此依規則證據等級一律定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

針對排名第一的預測適應症（多株性高黏滯症候群），目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41225 | APT-NORFLOXACIN CAP 200MG | 單一成分 | APT PHARMA LIMITED | 已註銷 |
| HK-41226 | APT-NORFLOXACIN CAP 100MG | 單一成分 | APT PHARMA LIMITED | 已註銷 |
| HK-50199 | MITATONIN OPHTHALMIC SOLUTION 0.3% | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-58792 | BAXICIN OPHTHALMIC SOLUTION 'S.T.' 3MG/ML | 單一成分 | WAI LUN TRADING CO | 有效 |
| HK-35834 | GYRABLOCK 400 TAB 400MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-norfloxacin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Norfloxacin 在資料中有 5 項註冊，其中 3 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | norfloxacin | 3 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 註冊證持有商 | WAI LUN TRADING CO | 1 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-norfloxacin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，並非仿單內容）：長 QT 症候群、尖端扭轉型心室頻脈、癲癇、肝衰竭、腎臟疾病、肝硬化、血小板低下、精神疾病、糖尿病及酮酸中毒、週邊神經病變、肌腱炎、橫紋肌溶解症、貧血、低血鉀等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分重點：
  - 嚴重 (Major)：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone（皮質類固醇，須留意肌腱風險）、Bupropion、Chlorpropamide
  - 中度 (Moderate)：Metformin、Pioglitazone、Acarbose、Canagliflozin（降血糖藥，須留意血糖波動）、Famotidine、Loperamide、Acetylsalicylic acid、含鈣製劑等

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測適應症沒有任何臨床試驗或文獻，機轉上也無合理連結，證據等級僅為 L5。
- 前十名預測中，沒有任何一項有直接研究該疾病的證據，不建議投入資源。

**若要推進需要：**
- 取得完整的作用機轉資料，並重新評估預測疾病與抗菌機轉的關聯。
- 取得香港衛生署仿單的警語、禁忌與核准適應症文字。
- 若仍想探索，可優先以體外或動物模型進行初步驗證，再評估是否規劃臨床研究。
- 若目標是抗菌用途（如鼠疫），其他氟喹諾酮（如 ciprofloxacin、levofloxacin）可能是更合適的候選藥物。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

