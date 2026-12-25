---
layout: default
title: Cimetidine
parent: 僅模型預測 (L5)
nav_order: 198
evidence_level: L5
indication_count: 4
monitor_inn: "CIMETIDINE"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
last_modified_at: 2026-11-24
description: "Cimetidine：預測新適應症為消化性潰瘍穿孔 (peptic ulcer perforation)（證據等級 L5）。香港藥劑製品註冊：85 張（有效 81 張）"
---

# Cimetidine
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

## Cimetidine：H2 受體拮抗劑 → 消化性潰瘍穿孔 (peptic ulcer perforation)
{: .text-alpha }

## 一句話總結

Cimetidine 是一種 H2 受體拮抗劑類的胃酸抑制藥物。
TxGNN 模型預測它可能對**消化性潰瘍穿孔 (peptic ulcer perforation)** 有效，
但目前**沒有臨床試驗**，且文獻多為病例報告與評論，其中不少反而描述「服用 cimetidine 期間仍發生穿孔」，並未顯示治療效益。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 消化性潰瘍穿孔 (peptic ulcer perforation) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 81 張／共 85 張） |
| 許可證數 | 85 張（有效 81 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cimetidine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Cimetidine錠劑可競爭性抑制組織胺在壁細胞組織胺H 2 受體上的作用，因此為組織胺H 2 受體拮抗劑。Cimetidine並非抗膽鹼劑。研究顯示，cimetidine錠劑可抑制日間及夜間的基礎胃酸分泌。」英文原文："Cimetidine tablets competitively inhibits the action of histamine at the histamine H 2 receptors of the parietal cells and thus is a histamine H 2 -receptor antagonist. Cimetidine is not an anticholinergic agent. Studies have shown that cimetidine tablets inhibit both daytime and nocturnal basal gastric acid secretion."（[DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43)，版本日期 2026-07-15；查閱日期 2026-11-19）。一般認為 cimetidine 屬於 H2 受體拮抗劑，可抑制胃酸分泌，因此在消化性潰瘍的處置上有合理的輔助角色。

不過，穿孔是需要手術處理的急症，而非單靠抑制胃酸即可治療的疾病。現有文獻主要是病例報告與信件，描述在 cimetidine 治療期間或停藥後發生穿孔（PMID 3967139、6743974、922364），屬於安全性或治療失敗的訊號，而非療效證據。TxGNN 的高分可能反映的是它與消化性潰瘍疾病本身的關聯，而不是對穿孔的真正治療效果。

另有流行病學觀察（PMID 7082957）顯示 cimetidine 上市後，選擇性手術明顯減少（約 45%），但穿孔數僅下降約 10%，也無法證明 cimetidine 能治療或預防穿孔。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下依資料中的分類，列出與預測疾病較相關的文獻，皆為間接或低層級證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | 受控試驗回顧（維持治療） | Aliment Pharmacol Ther | H2 受體拮抗劑持續治療可降低潰瘍復發，但未直接探討穿孔 |
| [7082957](https://pubmed.ncbi.nlm.nih.gov/7082957/) | 1982 | 病例報告／信件 | Br J Surg | Cimetidine 上市後選擇性手術減少 45%，穿孔僅減少 10% |
| [6743974](https://pubmed.ncbi.nlm.nih.gov/6743974/) | 1984 | 病例報告 | Br J Surg | 9 例在 cimetidine 治療期間發生十二指腸潰瘍穿孔，皆需手術 |
| [3967139](https://pubmed.ncbi.nlm.nih.gov/3967139/) | 1985 | 病例報告 | Br J Surg | 描述服用 cimetidine 期間發生穿孔 |
| [6113521](https://pubmed.ncbi.nlm.nih.gov/6113521/) | 1981 | 評論 | Lancet | Cimetidine 與消化性潰瘍的評論 |
| [922364](https://pubmed.ncbi.nlm.nih.gov/922364/) | 1977 | 報告 | Br Med J | 停用 cimetidine 後發生消化性潰瘍穿孔 |

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下為其中部分：

<!-- review:begin hk-lic-20261117-cimetidine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有至少 20 張有效許可證，皆為單一成分製劑，以下為其中 5 張（清單可能不完整）：」。已更正：HK-47776、HK-34905、HK-64671 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 現行名單另有 2026-03 版之後新增的本藥註冊 HK-69063（HITRODINE TABLETS 200MG），已補收（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-cimetidine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41813 | TAMEDIN F C TAB 400MG | 單一成分 | KAI YUEN PHARMACEUTICAL CO | 有效 |
| HK-47776 | ULCIMET 400 TAB 400MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 已註銷 |
| HK-38804 | STOMCAP-1 TAB 200MG | 單一成分 | LOYAL ADVANCE LIMITED | 有效 |
| HK-65798 | SANWELL TABLETS 200MG | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-63341 | SYNGAMET TABLET 200MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 85 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-cimetidine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cimetidine 在資料中有 85 項註冊，其中 81 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cimetidine | 81 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 20 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 14 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 5 |
| 註冊證持有商 | APT PHARMA LIMITED | 4 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 3 |
| 註冊證持有商 | 其餘 24 項 | 35 |
| 製劑類別 | 單一成分 | 81 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 81 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cimetidine-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到多項交互作用，其中中度者包括 Paclitaxel、Fentanyl、Acalabrutinib、Lidocaine、Acebutolol、Dihydrocodeine、Codeine、Tramadol、Nifedipine、Alfentanil；輕度者包括 Dolutegravir、Zidovudine、Acetaminophen、Ibuprofen 等。
- **臨床風險提示**：文獻顯示，cimetidine 治療期間或停藥後仍有穿孔個案，不應視為可預防或治療穿孔的藥物。

仿單的警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，也沒有直接研究 cimetidine 治療消化性潰瘍穿孔的文獻；現有資料多為病例報告，且偏向安全性或治療失敗訊號。穿孔屬於外科急症，不適合以抑酸藥作為主要療法。

**若要推進需要：**
- 設計針對穿孔後（含術後或非手術處置）輔助用藥的對照研究，與現行標準抑酸治療（如質子幫浦抑制劑）比較
- 取得完整作用機轉資料與香港仿單的警語、禁忌症
- 釐清 TxGNN 高分是否僅反映與一般消化性潰瘍的關聯

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有至少 20 張有效許可證，皆為單一成分製劑，以下為其中 5 張（清單可能」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 81 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

