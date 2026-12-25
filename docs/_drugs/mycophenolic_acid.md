---
layout: default
title: Mycophenolic Acid
parent: 僅模型預測 (L5)
nav_order: 604
evidence_level: L5
indication_count: 10
monitor_inn: "MYCOPHENOLIC ACID"
predicted_indications: ["hemoglobinopathy", "migraine disorder", "migraine with brainstem aura", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "pyropoikilocytosis, hereditary", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyruvate kinase deficiency of red cells", "rheumatoid arthritis", "antithrombin deficiency type 2"]
last_modified_at: 2026-11-24
description: "Mycophenolic Acid：預測新適應症為血紅素病變 (hemoglobinopathy)（證據等級 L5）。原適應症：本次整理的資料中，許可證未提供核准適應症文字"
---

# Mycophenolic Acid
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

## Mycophenolic Acid：從器官移植相關免疫抑制到血紅素病變（hemoglobinopathy）
{: .text-alpha }

## 一句話總結

Mycophenolic Acid（黴酚酸）是一種抑制 IMPDH 的免疫抑制劑，在香港已有 12 張單方許可證，但本次資料中未包含各許可證的核准適應症文字。
TxGNN 模型預測它可能對**血紅素病變 (hemoglobinopathy)** 有效。
目前有 **1 個相關性較低的臨床試驗**和 **1 篇直接相關的文獻**（地中海型貧血兒童造血幹細胞移植後的 MMF 劑量研究），整體屬於早期研究假說。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次整理的資料中，許可證未提供核准適應症文字 |
| 預測新適應症 | 血紅素病變 (hemoglobinopathy) |
| TxGNN 預測分數 | 0.9960 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 12 張／共 12 張） |
| 許可證數 | 12 張（有效 12 張） |
| 建議決策 | Hold |

**證據等級說明：** 唯一的臨床試驗（NCT02342145）測試的是 basiliximab，不是本藥。文獻（PMID 39891881）研究的是 mycophenolate mofetil（MMF，本藥的前驅藥）在移植後的藥物動力學與劑量，並未檢驗對血紅素病變本身的療效。依規則，沒有研究直接探討此疾病的療效時，等級定為 L5。

## 為什麼這個預測合理？

黴酚酸會抑制肌苷單磷酸脫氫酶（IMPDH），耗竭鳥苷核苷酸，進而抑制 T 與 B 淋巴球增殖。根據美國 FDA 核准的 Mycophenolic Acid 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「黴酚酸（MPA）是一種免疫抑制劑，為肌苷單磷酸脫氫酶（IMPDH）的非競爭性及可逆性抑制劑，因此可抑制鳥苷核苷酸合成的從頭合成（de novo）途徑，而不會嵌入 DNA。T 淋巴細胞及 B 淋巴細胞的增殖高度依賴嘌呤的從頭合成，而其他類型的細胞則可利用補救途徑。」英文原文："Mycophenolic acid (MPA), an immunosuppressant, is an uncompetitive and reversible inhibitor of inosine monophosphate dehydrogenase (IMPDH), and therefore inhibits the de novo pathway of guanosine nucleotide synthesis without incorporation to DNA. T- and B-lymphocytes are critically dependent for their proliferation on de novo synthesis of purines, whereas other cell types can utilize salvage pathways."（[DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53)，版本日期 2026-07-29；查閱日期 2026-11-19）。

血紅素病變（例如重度地中海型貧血）的主要治療之一是造血幹細胞移植，移植後需要預防移植物抗宿主病（GVHD），而 MMF/黴酚酸是常用的免疫抑制選項之一。此外，免疫機轉也可能與反覆輸血後的同種免疫反應有關。

需要注意，這個機轉只作用在免疫面，**無法矯正珠蛋白（globin）本身的缺陷**。因此，這項預測較合理的解讀是「移植輔助免疫抑制」，而非針對疾病本身的治療。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02342145](https://clinicaltrials.gov/study/NCT02342145) | Phase 4 | 完成 | 205 | 評估 basiliximab 預防重度地中海型貧血非血緣異基因造血幹細胞移植後的急性 GVHD。黴酚酸可能屬於背景用藥，並非受測藥物，僅為間接佐證 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39891881](https://pubmed.ncbi.nlm.nih.gov/39891881/) | 2025 | 世代研究 | European Journal of Drug Metabolism and Pharmacokinetics | 建立地中海型貧血兒童造血幹細胞移植後 MMF 的族群藥物動力學模型，並模擬建議劑量；屬於仿單外使用的劑量研究，未評估疾病療效 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51396 | MYFORTIC GASTRO-RESISTANT TAB 180MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-51397 | MYFORTIC GASTRO-RESISTANT TAB 360MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-65062 | APO-MYCOPHENOLIC ACID ENTERIC COATED TABLETS 180MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-65235 | ACCORD MYCOPHENOLIC ACID GASTRO-RESISTANT TABLETS 180MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-67224 | MOFECON-GR 180 GASTRO-RESISTANT TABLETS 180MG | 單一成分 | HOVID LIMITED | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

以上僅列出部分單方許可證，其餘包括 Myfortic 另外 2 張、Apo-Mycophenolic Acid 360mg、Accord 360mg、DCH Auriga 180/360mg 及 Mofecon-GR 360。

<!-- review:begin hk-lic-20261201s-mycophenolic_acid-1 -->

> **查核更正（2026-12-01）**：原文為「以上僅列出 12 張有效單方許可證中的 5 張，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-mycophenolic_acid-1 -->

<!-- review:begin hk-lf-20261225-mycophenolic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mycophenolic Acid 在資料中有 12 項註冊，其中 12 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mycophenolic acid (as mycophenolate sodium) | 12 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 4 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 2 |
| 註冊證持有商 | HOVID LIMITED | 2 |
| 製劑類別 | 單一成分 | 12 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 12 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mycophenolic_acid-1 -->

## 安全性考量

**藥物交互作用**（共查得 100 筆，以下列出部分）：

- **嚴重（Major）**：活性碳（Activated charcoal）
- **中度（Moderate）**：抗生素類（doxycycline、amoxicillin、clarithromycin、minocycline、tetracycline、vancomycin、kanamycin、paromomycin、levofloxacin、metronidazole）；含鋁、鎂、鈣的制酸劑（aluminum hydroxide、magnesium oxide、magnesium hydroxide、magnesium carbonate、magaldrate、calcium carbonate）
- **輕微（Minor）**：鋅（zinc sulfate、zinc acetate）、鐵

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何研究直接驗證黴酚酸對血紅素病變本身的療效，現有證據僅是移植情境下的劑量研究與間接試驗，屬於研究假說層級（L5）。
- 作用機轉僅涉及免疫抑制，無法處理珠蛋白缺陷，且預測清單中多數其他條目（如偏頭痛、紅血球酵素缺乏症）缺乏任何機轉或臨床支持。

**若要推進需要：**
- 取得香港仿單的核准適應症、警語與禁忌症，並補齊 DrugBank 的作用機轉資料
- 明確界定研究問題：是否專指地中海型貧血造血幹細胞移植後的 GVHD 預防
- 收集 MMF/黴酚酸在該族群的對照性臨床研究（療效與安全性）
- 評估移植族群的感染風險、骨髓抑制與藥物交互作用監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53) |
| 2026-12-01 | 「12 張有效單方中的 5 張」→「部分單方許可證」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 12 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

