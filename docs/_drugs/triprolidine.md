---
layout: default
title: Triprolidine
parent: 僅模型預測 (L5)
nav_order: 911
drugbank_id: DB00427
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Triprolidine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
description: "Triprolidine：預測新適應症為Nasal cavity disease（證據等級 L5）。香港藥劑製品註冊：39 張（有效 37 張）"
---

# Triprolidine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Triprolidine: Nasal cavity disease
{: .text-alpha }

## 一句話總結

Triprolidine 是第一代 H1 組織胺受體拮抗劑，原本用於過敏性鼻炎、感冒症狀、蕁麻疹等過敏相關疾病。
但目前**沒有臨床試驗**，僅有 **2 篇間接文獻**，且該適應症實質上屬於既有適應症「蕁麻疹」的子類型，並非真正的新用途。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Nasal cavity disease |
| TxGNN 預測分數 | 0.9983 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 37 張／共 39 張） |
| 許可證數 | 39 張（有效 37 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Triprolidine 作用機轉（非官方翻譯）：「組織胺 H1 受體拮抗劑」。英文原文："Histamine H1 receptor antagonist"（[ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Triprolidine 是第一代 H1 受體拮抗劑（常見於與偽麻黃鹼組成的複方感冒藥），其成分在蕁麻疹與血管性水腫等過敏性疾病中的角色已為人所知。

過敏性蕁麻疹的核心機制是肥大細胞釋放組織胺，造成風團與紅斑。H1 受體阻斷可直接對抗這個路徑，因此機轉上高度合理。

其他排名較高的預測（寒冷性蕁麻疹、鼻腔疾病、咽炎、急性喉咽炎、頑固性異位性皮膚炎、異位性 IgE 反應性）多為與既有適應症重疊的症狀緩解，或證據更薄弱的推測。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [2568212](https://pubmed.ncbi.nlm.nih.gov/2568212/) | 1989 | Review | Clinical Pharmacy | 回顧非鎮靜型 H1 拮抗劑（terfenadine、astemizole、loratadine、acrivastine）；acrivastine 為 triprolidine 的衍生代謝物，僅屬間接關聯 |
| [14283425](https://pubmed.ncbi.nlm.nih.gov/14283425/) | 1965 | 其他（實驗研究） | Br J Dermatol | 探討 triprolidine 與皮膚對紫外線反應的關係，與蕁麻疹療效無直接關聯 |

註：寒冷性蕁麻疹相關的 RCT（PMID 2901993）比較的是 acrivastine 與 cyproheptadine，並非 triprolidine，屬間接證據。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50191 | TRIPROLIDINE HYDROCHLORIDE | 單一成分 | SUNRISE TRADING CO | 有效 |
| HK-53400 | TRIPROLIDINE HYDROCHLORIDE | 單一成分 | SUNRISE TRADING CO | 有效 |
| HK-39992 | TRIPROLIDINE HCL CAP 2.5MG (UNITED LAB) | 單一成分 | THE UNITED LABORATORIES LTD | 有效 |
| HK-54211 | PHARMANIAGA PSEUDOEPHEDRINE T TAB | 複方 | HEALTHCARE PHARMASCIENCE LIMITED | 已註銷 |
| HK-61804 | DUOFED TABLETS | 複方 | NEOCHEM PHARMACEUTICAL LABORATORIES LTD. | 有效 |

上表列出其中 5 張（共 39 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以上僅列出其中部分。

<!-- review:begin hk-lic-20261117-triprolidine-1 -->

> **查核更正（2026-11-24）**：原文為「共 20 張有效許可證，以上僅列出前 5 張。」。已更正：HK-54211 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 現行名單另有 2026-03 版之後新增的本藥註冊 HK-69088（pseudoephedrine 複方），已補收（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-triprolidine-1 -->

---

<!-- review:begin hk-lf-20261225-triprolidine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Triprolidine 在資料中有 39 項註冊，其中 37 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pseudoephedrine hydrochloride; triprolidine hydrochloride | 27 |
| 有效成分組合（註冊名單原文） | triprolidine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | codeine phosphate; pseudoephedrine hydrochloride; triprolidine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | dextromethorphan hydrobromide; pseudoephedrine hydrochloride; triprolidine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | cocillana liquid extract; codeine phosphate; phenylephrine hydrochloride; pseudoephedrine hydrochloride; senega liquid extract; squill liquid extract; triprolidine hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | guaifenesin; pseudoephedrine hydrochloride; triprolidine hydrochloride | 1 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 4 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | LSB (HK) LIMITED | 3 |
| 註冊證持有商 | SUNRISE TRADING CO | 2 |
| 註冊證持有商 | 其餘 16 項 | 22 |
| 製劑類別 | 複方 | 34 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 37 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-triprolidine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容，僅供參考）：高血壓、癲癇、腎臟疾病、肝臟疾病、胰臟炎、甲狀腺功能低下、消化性潰瘍、發炎性腸病、糖尿病、良性攝護腺肥大、冠狀動脈疾病、心肌梗塞、青光眼相關的高眼壓、心臟傳導疾病等。
- **藥物交互作用**（共查得 100 筆，以下列出主要者）：
  - **重大 (Major)**：氯化鉀、檸檬酸鉀
  - **中度 (Moderate)**：抗膽鹼藥物（atropine、scopolamine、hyoscyamine、glycopyrronium、dicyclomine、trospium 等）、嗎啡、loperamide、metoclopramide、dronabinol、nabilone、eluxadoline

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 作用機轉資料缺漏，香港仿單的警語與禁忌資料亦未取得，目前無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，確認警語、禁忌症與正式核准適應症。
- 補充 DrugBank 的作用機轉資料。
- 若關注真正的新適應症，應另行檢視證據更具體的候選，並蒐集 Triprolidine 專屬的臨床證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 20 張有效許可證，以上僅列出前 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 37 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

