---
layout: default
title: Tacrolimus
parent: 高證據等級 (L1-L2)
nav_order: 845
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "TACROLIMUS"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus：預測新適應症為脂漏性皮膚炎 (seborrheic dermatitis)（證據等級 L2）。香港藥劑製品註冊：45 張（有效 45 張）"
---

# Tacrolimus
{: .fs-9 }

證據等級: **L2** | 預測適應症: **2** 個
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

## Tacrolimus: 脂漏性皮膚炎 (seborrheic dermatitis)
{: .text-alpha }

## 一句話總結

Tacrolimus 是鈣調磷酸酶（calcineurin）抑制劑，原本用於異位性皮膚炎（atopic eczema）。
TxGNN 模型預測它可能對**脂漏性皮膚炎 (Seborrheic Dermatitis)** 有效，
目前有 **2 個臨床試驗**（其中 1 個為已完成的 Phase 3）和 **20 篇文獻**支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脂漏性皮膚炎 (seborrheic dermatitis) |
| TxGNN 預測分數 | 0.9926 |
| 證據等級 | L2（僅 1 個已完成的 Phase 3 試驗，且為單一試驗；另有 1 個 Phase 4） |
| 香港上市 | 上市中（有效許可證 45 張／共 45 張） |
| 許可證數 | 45 張（有效 45 張） |
| 建議決策 | Proceed with Guardrails |

> 註：本報告所編纂的資料中，香港許可證的核准適應症文字皆為空白。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tacrolimus 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tacrolimus 與細胞內蛋白質 FKBP-12 結合。隨後形成 tacrolimus-FKBP-12、鈣、鈣調蛋白及鈣調磷酸酶（一種普遍存在於哺乳動物細胞內的酵素）的複合物，並抑制鈣調磷酸酶的磷酸酶活性。」英文原文："Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited."（[DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7)，版本日期 2025-02-26；查閱日期 2026-11-19）。根據已知的藥理知識，tacrolimus 是鈣調磷酸酶抑制劑，會抑制 T 細胞活化及促發炎細胞激素的釋放。外用劑型已被用於異位性皮膚炎，而其局部免疫調節作用也是這類藥物的核心特性。

脂漏性皮膚炎是一種慢性、反覆發作的發炎性皮膚病，好發於臉部與頭皮等皮脂腺豐富的區域。一般認為與皮膚上的馬拉色菌（Malassezia）所引發的免疫發炎反應有關。由於兩種疾病都涉及 T 細胞參與的皮膚發炎，抑制鈣調磷酸酶在機轉上有合理的適用性。文獻也指出，外用鈣調磷酸酶抑制劑可作為脂漏性皮膚炎中，長期使用類固醇的替代選擇。

此外，已有 Phase 3 試驗直接檢驗外用 tacrolimus 於嚴重臉部脂漏性皮膚炎的維持治療，與預測方向一致。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | 已完成 | 120 | 評估 tacrolimus 軟膏（Protopic）用於成人臉部嚴重脂漏性皮膚炎的維持治療，目標是減少復發、延長緩解期並減少外用類固醇使用 |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | 已完成 | 104 | 評估每週 1–2 次主動式（proactive）使用 0.1% tacrolimus 軟膏，能否維持成人臉部脂漏性皮膚炎的緩解並減少惡化 |

> 上述試驗登記資料僅提供試驗設計與目的，未包含結果數據。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | 系統性回顧 | Am J Clin Dermatol | 臉部脂漏性皮膚炎外用治療的系統性回顧，涵蓋抗黴菌劑、角質溶解劑與類固醇等類別 |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | 臨床研究 | Ann Dermatol | 以 0.1% tacrolimus 軟膏作為臉部脂漏性皮膚炎的維持治療 |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | 外用鈣調磷酸酶抑制劑治療脂漏性皮膚炎的病理機轉、安全性與療效回顧，認為是類固醇之外的安全替代選擇 |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | 臉部脂漏性皮膚炎的現況與治療展望 |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Review | Expert Opin Investig Drugs | 外用 tacrolimus 的新角色，包含在其他皮膚疾病的應用 |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opin Pharmacother | 外用 tacrolimus 用於異位性皮膚炎及其他發炎性皮膚病 |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Review | Semin Cutan Med Surg | 外用 tacrolimus 與 pimecrolimus 的未來方向，包含脂漏性皮膚炎等應用 |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Review | J Cutan Med Surg | 外用鈣調磷酸酶抑制劑於皮膚科仿單外用途的證據整理 |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | 臨床試驗 | Ann Parasitol | 比較 2% sertaconazole 乳膏與 0.03% tacrolimus 乳膏治療脂漏性皮膚炎（60 名患者） |
| [16094289](https://pubmed.ncbi.nlm.nih.gov/16094289/) | 2005 | 觀察性研究 | Nihon Ishinkin Gakkai Zasshi | 脂漏性與異位性皮膚炎患者的馬拉色菌菌種分析 |

<!-- review:begin hk-lt-20261225-tacrolimus-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Tacrolimus 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00125307](https://clinicaltrials.gov/study/NCT00125307) | Tacrolimus for the Treatment of Systemic Lupus Erythematosus With Membranous Nephritis | Phase 4 | Completed | 20 | Department of Medicine & Therapeutics, Prince of Wales Hospital | 2004-01 – 2008-02 |
| [NCT01206569](https://clinicaltrials.gov/study/NCT01206569) | Long-Acting Tacrolimus for the Treatment of Resistant Lupus Nephritis | Phase 4 | Completed | 2 | Prince of Wales Hospital | 2010-09 – 2012-02 |
| [NCT02630628](https://clinicaltrials.gov/study/NCT02630628) | Efficacy and Safety of Tacrolimus Versus Mycophenolate in Lupus Nephritis | Phase 3 | Completed | 130 | The University of Hong Kong | 2015-12-05 – 2024-12-27 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-tacrolimus-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，涵蓋口服膠囊（速釋與緩釋）、外用軟膏及 1 張靜脈輸注用濃縮液（HK-41917 PROGRAF CONC FOR INFUSION 5MG/ML）。以下列出 5 張主要許可證；資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-tacrolimus-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分許可證，涵蓋口服膠囊（速釋與緩釋）及外用軟膏。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。 已更正：依產品名，除膠囊與軟膏外另有 1 張靜脈輸注用濃縮液 HK-41917，原文列舉的劑型不完整（2026-11-19 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-tacrolimus-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-48907 | PROTOPIC OINT 0.03% | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-47471 | PROGRAF CAP 0.5MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |
| HK-56596 | ADVAGRAF PROLONGED-RELEASE HARD CAP 0.5MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |
| HK-61331 | REMUS OINTMENT 0.1%W/W | 單一成分 | UNIPHARM (HONG KONG) LIMITED | 有效 |
| HK-65222 | TACROZ OINTMENT 0.03% W/W | 單一成分 | SB PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 45 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tacrolimus-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tacrolimus 在資料中有 45 項註冊，其中 45 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tacrolimus | 45 |
| 註冊證持有商 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 7 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 6 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 3 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 3 |
| 註冊證持有商 | HOVID LIMITED | 3 |
| 註冊證持有商 | 其餘 11 項 | 23 |
| 製劑類別 | 單一成分 | 45 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 45 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tacrolimus-1 -->

## 細胞毒性

Tacrolimus 屬免疫抑制劑（鈣調磷酸酶抑制劑），非傳統抗腫瘤細胞毒性藥物，故不適用本章節。

## 安全性考量

- **知識圖譜標示的禁忌或風險疾病**（非仿單內容）：高血壓、長 QT 症候群與尖端扭轉型心律不整、肝衰竭、腎臟疾病、癲癇、高血糖與糖尿病（含酮酸中毒）、感染性疾病（含單純疱疹、帶狀疱疹、傳染性單核球增多症、慢性 EB 病毒感染）、癌症與淋巴瘤（含原發性中樞神經淋巴瘤）、進行性多灶性白質腦病、後部白質腦病變症候群、譫妄、再生不良性貧血等。這些多與全身性（口服/注射）使用的風險相關，外用情境需由臨床判斷。
- **藥物交互作用**：共查得 100 筆，以下為部分例子。
  - 嚴重（Major）：Amphotericin B、Loperamide、Mesalazine、Omeprazole、Balsalazide
  - 中度（Moderate）：Acarbose、Famotidine、Rabeprazole、Hydrocortisone、Metformin、Pioglitazone、Aprepitant、Triamcinolone、Dexamethasone、Betamethasone、Metronidazole、Budesonide 等
- **外用長期使用的疑慮**：外用鈣調磷酸酶抑制劑有惡性腫瘤方面的警語。2023 年一篇系統性回顧與統合分析（PMID 36370744）針對此議題評估了異位性皮膚炎患者的癌症風險。

香港仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有 1 個已完成的 Phase 3 試驗（n=120）與 1 個已完成的 Phase 4 試驗（n=104）直接檢驗外用 tacrolimus 於脂漏性皮膚炎，且機轉上與 T 細胞介導的皮膚發炎相符，外用劑型已在香港上市。但這兩個試驗的結果數據未納入本次資料，證據等級以 L2 保守判定。

**若要推進需要：**
- 取得 NCT02004860 與 NCT01591070 的實際療效與安全性結果
- 取得香港仿單的警語、禁忌與核准適應症文字（目前缺口，屬阻擋性項目）
- 補充詳細的作用機轉資料
- 制定長期外用的安全監測計畫（含惡性腫瘤與感染風險），並確認此用途屬仿單外使用的溝通方式
- 針對併用藥物（尤其是 CYP3A4 相關交互作用）建立檢核機制

---

**其他預測適應症（供參考）**

- **類副牛皮癬（Parapsoriasis，預測分數 0.9924）**：僅有 2 篇個案報告（外用 tacrolimus 治療苔癬樣糠疹），無臨床試驗，證據等級 L4，建議 **Hold**。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分許可證，涵蓋口服膠囊（速釋與緩釋）及外用軟膏。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 45 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

