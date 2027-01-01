---
layout: default
title: Ritonavir
parent: 中證據等級 (L3-L4)
nav_order: 780
evidence_level: L4
indication_count: 3
monitor_inn: "RITONAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2027-01-01
description: "Ritonavir：預測新適應症為猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)（證據等級 L4）。原適應症：本次整理的資料中，香港許可證未載明核准適應症文字"
---

# Ritonavir
{: .fs-9 }

證據等級: **L4** | 預測適應症: **3** 個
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

## Ritonavir：從 HIV 感染到猿猴免疫缺陷病毒感染
{: .text-alpha }

## 一句話總結

Ritonavir 是 HIV-1 蛋白酶抑制劑，也常作為藥物動力學增強劑（抑制 CYP3A4），知識圖譜中記錄的相關疾病包括慢性 C 型肝炎、HIV 感染與愛滋病。
TxGNN 模型預測它可能對**猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection)** 有效。
目前**無臨床試驗**，僅有 **10 篇文獻**，且多為動物與體外研究，並不直接證明 ritonavir 單獨的效果。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次整理的資料中，香港許可證未載明核准適應症文字；知識圖譜記錄的相關疾病為慢性 C 型肝炎、HIV 感染、愛滋病（僅為知識圖譜關聯，非核准適應症） |
| 預測新適應症 | 猿猴免疫缺陷病毒感染 (Simian Immunodeficiency Virus Infection) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 11 張／共 12 張） |
| 許可證數 | 12 張（有效 11 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ritonavir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ritonavir 是一種抗反轉錄病毒藥物。[…] Ritonavir 是 HIV-1 蛋白酶的擬肽類抑制劑。抑制 HIV 蛋白酶會使該酵素無法處理 Gag-Pol 多蛋白前驅物，導致產生不具感染性的未成熟 HIV 顆粒。」英文原文："Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles."（[DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3)，版本日期 2026-07-23；查閱日期 2026-11-19）。根據已知資訊，ritonavir 是 HIV-1 蛋白酶抑制劑，同時可抑制 CYP3A4，因此常與其他抗病毒藥物合併使用以提高血中濃度。

SIV 與 HIV 同屬慢病毒（lentivirus），其蛋白酶高度相似，因此機轉上具合理性。體外研究顯示 SIVmac239 對 ritonavir 敏感（EC50 約 13 nM，HIV-1 約 25 nM）；另一項研究也顯示 HIV-2、SIV 與 SHIV 對多種抗 HIV-1 藥物有感受性。

需要注意：SIV 感染是 HIV 的動物模型，並非人類疾病。多數獼猴研究使用的是多藥合併療法，ritonavir 只是其中一環，結果無法歸因於 ritonavir 單獨作用。因此這比較像是臨床前模型的支持，而非真正的人類藥物再利用機會。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | 體外研究 | Antimicrob Agents Chemother | SIVmac239 對 ritonavir 敏感（EC50 約 13 nM），與 HIV-1 相近 |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | 體外研究 | Antiviral Therapy | 評估 HIV-2、SIV、SHIV 對多種抗 HIV-1 藥物的敏感性 |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | 動物研究 | J Virol | SIV 感染獼猴接受四藥合併療法後病毒量快速下降 |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | 動物研究 | PLoS Pathog | 高強度合併 ART 在猿猴愛滋模型中達到長期病毒抑制並限制病毒儲存庫 |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | 動物研究 | PLoS One | 合併 ART 加 HDAC 抑制劑 SAHA 用於 SIV 感染的中國獼猴 |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | 動物研究 | J Virol Methods | 口服 AZT、3TC 與 lopinavir/ritonavir 對 SHIV 感染獼猴 CD8 亞群的影響 |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | 動物／回顧 | mBio | 慢病毒在腦部可於有效 ART 下持續存在 |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | 動物研究 | Microbes Infect | 建構帶有 HIV-1 蛋白酶基因的 SHIV，可用於蛋白酶抑制劑體內療效試驗 |

<!-- review:begin hk-lt-20261225-ritonavir-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ritonavir 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00931463](https://clinicaltrials.gov/study/NCT00931463) | A Trial of 2 Options for Second Line Combination Antiretroviral Therapy Following Virological Failure of a Standard Non-nucleoside Reverse Transcripta… | Phase 4 | Completed | 558 | Queen Elizabeth Hospital | 2009-09 – 2013-08 |
| [NCT04276688](https://clinicaltrials.gov/study/NCT04276688) | Lopinavir/ Ritonavir, Ribavirin and IFN-beta Combination for nCoV Treatment | Phase 2 | Completed | 127 | University of Hong Kong, Queen Mary Hospital | 2020-02-10 – 2020-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ritonavir-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68558 | RITONAVIR TABLETS USP 100MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-61528 | NORVIR TABLET 100MG | 單一成分 | ABBVIE LIMITED | 有效 |
| HK-68129 | LOPINAVIR AND RITONAVIR TABLETS USP 200MG/50MG | 複方 | CHEMILL PHARMA LIMITED | 有效 |
| HK-65831 | LOPINAVIR AND RITONAVIR TABLETS USP 200MG/50MG | 複方 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-67683 | PAXLOVID TABLETS | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

本次資料列出的許可證中 各許可證狀態見上表（張數見本頁快速總覽與「香港上市資訊」的許可證表），此處僅列出前 5 張。

<!-- review:begin hk-lic-20261117-ritonavir-1 -->

> **查核更正（2026-12-01）**：原文為「本次資料共列出 10 張許可證，皆為有效狀態，」。已更正：HK-48165 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-ritonavir-1 -->

<!-- review:begin hk-lf-20261225-ritonavir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ritonavir 在資料中有 12 項註冊，其中 11 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lopinavir; ritonavir | 5 |
| 有效成分組合（註冊名單原文） | nirmatrelvir; ritonavir | 4 |
| 有效成分組合（註冊名單原文） | ritonavir | 2 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 4 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | ABBVIE LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 複方 | 9 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 11 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2027-01-01

<!-- review:end hk-lf-20261225-ritonavir-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：長 QT 症候群、尖端扭轉型心律不整、胰臟炎、肝病、肝硬化、高血糖、糖尿病、糖尿病酮酸中毒、慢性 B 型肝炎、高三酸甘油脂血症、高膽紅素血症、冠狀動脈疾病、房室傳導阻滯、心肌病變、血友病等。
- **藥物交互作用**：資料庫共記錄 100 筆。列出的項目中屬重大 (Major) 者包括 loperamide、triamcinolone、budesonide；中度者包括 clarithromycin、metformin、dexamethasone、hydrocortisone、bupropion、aprepitant 等。

仿單中的警語與禁忌資料尚未取得，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- SIV 感染是 HIV 的動物模型，並非人類疾病，ritonavir 在人類的 HIV 治療用途已有香港許可證涵蓋，因此不構成實質的人類再利用機會。
- 現有文獻多為體外與合併療法的獼猴研究，沒有臨床試驗，也無法歸因於 ritonavir 單獨作用。

**若要推進需要：**
- 取得香港仿單的核准適應症、警語與禁忌資料
- 補充 ritonavir 的作用機轉資料
- 若要做動物模型研究，需有以 ritonavir 單藥或明確對照設計的試驗
- 確認此預測是否有任何人類臨床意義；若無，建議將資源轉向其他候選適應症

**附註：** 排名第 2 的「貓愛滋病」為獸醫適應症，無試驗與文獻；排名第 3 的罕見神經發育疾病缺乏合理的機轉連結，其高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，兩者皆不建議推進。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「本次資料共列出 10 張許可證，皆為有效狀態，」→「本次資料列出的許可證中 HK-48165（KALETRA O」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2027-01-01 | 香港註冊資料的事實摘要（以仍在名單的 11 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

