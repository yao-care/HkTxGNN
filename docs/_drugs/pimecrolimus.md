---
layout: default
title: Pimecrolimus
parent: 高證據等級 (L1-L2)
nav_order: 698
evidence_level: L2
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "PIMECROLIMUS"
predicted_indications: ["seborrheic dermatitis", "exanthem (disease)", "acrodermatitis chronica atrophicans"]
description: "Pimecrolimus：預測新適應症為脂漏性皮膚炎 (seborrheic dermatitis)（證據等級 L2）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Pimecrolimus
{: .fs-9 }

證據等級: **L2** | 預測適應症: **3** 個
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

## Pimecrolimus: 脂漏性皮膚炎 (seborrheic dermatitis)
{: .text-alpha }

## 一句話總結

Pimecrolimus 是外用鈣調神經磷酸酶抑制劑，原本用於異位性皮膚炎（atopic eczema）。
TxGNN 模型預測它可能對**脂漏性皮膚炎 (Seborrheic Dermatitis)** 有效，
目前有 **1 個直接相關的 Phase 2 臨床試驗**和 **17 篇文獻**（含 2 篇隨機對照試驗的系統性回顧）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脂漏性皮膚炎 (seborrheic dermatitis) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pimecrolimus 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pimecrolimus治療異位性皮膚炎的作用機轉尚不清楚。雖然已觀察到下列現象，但這些觀察結果在異位性皮膚炎中的臨床意義尚不清楚。已證實pimecrolimus可與macrophilin-12（FKBP-12）高親和力結合，並抑制鈣依賴性磷酸酶calcineurin。」英文原文："The mechanism of action of pimecrolimus in atopic dermatitis is not known. While the following have been observed, the clinical significance of these observations in atopic dermatitis is not known. It has been demonstrated that pimecrolimus binds with high affinity to macrophilin-12 (FKBP-12) and inhibits the calcium-dependent phosphatase, calcineurin."（[DailyMed: pimecrolimus prescribing information, Oceanside Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6601e43e-ce7d-446a-8568-8e7b24b86f06)，版本日期 2026-04-30；查閱日期 2026-11-19）。根據已知資訊，pimecrolimus 屬於外用鈣調神經磷酸酶抑制劑，已知可阻斷 T 細胞活化，抑制 IL-2、IL-4、干擾素-γ 與 TNF-α 等發炎細胞激素的釋放，也能抑制肥大細胞去顆粒。

脂漏性皮膚炎是一種慢性、易復發的發炎性皮膚病，與皮膚上的 Malassezia 酵母菌引發的發炎反應有關。其發炎機轉與異位性皮膚炎有重疊，因此以抗發炎為主的鈣調神經磷酸酶抑制劑，在機轉上合理可行。文獻也提到 pimecrolimus 可能對 Malassezia 有抗黴活性，但此點仍需進一步確認。

與外用類固醇相比，pimecrolimus 不含類固醇，長期使用不會有皮膚萎縮等副作用，這是它在臉部脂漏性皮膚炎的潛在優勢。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00403559](https://clinicaltrials.gov/study/NCT00403559) | Phase 2 | 完成 | 113 | 為期 4 週、隨機雙盲、活性對照試驗，探索 Elidel 治療脂漏性皮膚炎的療效（資料中未提供結果數據） |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22142161](https://pubmed.ncbi.nlm.nih.gov/22142161/) | 2012 | 系統性回顧（RCT） | Expert Rev Clin Pharmacol | Pimecrolimus 1% 乳膏治療脂漏性皮膚炎耐受性佳且有效，療效與對照藥物相當 |
| [36072203](https://pubmed.ncbi.nlm.nih.gov/36072203/) | 2022 | 系統性回顧 | Cureus | 回顧 pimecrolimus 用於臉部脂漏性皮膚炎的 RCT 療效與安全性 |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | 系統性回顧 | Am J Clin Dermatol | 臉部脂漏性皮膚炎的外用治療回顧（抗黴菌、角質溶解、類固醇等） |
| [31053034](https://pubmed.ncbi.nlm.nih.gov/31053034/) | 2019 | Review | J Cutan Med Surg | 回顧 pimecrolimus 的仿單外使用，著重已發表的 RCT |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | 外用鈣調神經磷酸酶抑制劑是脂漏性皮膚炎類固醇之外的安全替代選擇 |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | 臉部脂漏性皮膚炎現況與治療展望 |
| [20000875](https://pubmed.ncbi.nlm.nih.gov/20000875/) | 2010 | 開放標籤研究 | Am J Clin Dermatol | Pimecrolimus 1% 乳膏對頑固性臉部脂漏性皮膚炎有效且耐受性良好 |
| [17982237](https://pubmed.ncbi.nlm.nih.gov/17982237/) | 2007 | 開放標籤研究 | J Korean Med Sci | 20 名韓國患者使用 4 週，評估臉部脂漏性皮膚炎的療效與耐受性 |
| [17020422](https://pubmed.ncbi.nlm.nih.gov/17020422/) | 2006 | Review | Expert Opin Pharmacother | Pimecrolimus 用於異位性皮膚炎以外皮膚疾病的潛力 |
| [18258153](https://pubmed.ncbi.nlm.nih.gov/18258153/) | 2008 | Review | J Cutan Med Surg | Pimecrolimus 用於異位性皮膚炎以外疾病的評估 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51217 | ELIDEL CREAM 1% | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商：VIATRIS HEALTHCARE HONG KONG LIMITED。

<!-- review:begin hk-lf-20261225-pimecrolimus-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pimecrolimus 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pimecrolimus | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pimecrolimus-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物-疾病關聯資料，非仿單原文）：尋常疣、疣狀表皮發育不良、肛門生殖器人類乳突病毒感染、單純疱疹感染、淋巴系統疾病、傳染性單核球增多症、慢性 EB 病毒感染症候群、帶狀疱疹、水痘、疱疹性皮膚炎、Netherton 症候群、迴旋狀線狀魚鱗癬。
- **使用上的防護重點**：外用鈣調神經磷酸酶抑制劑有長期使用的理論性惡性腫瘤風險警語；2 歲以下嬰幼兒使用受限；免疫功能低下者及感染皮膚部位應避免使用。
- **藥物交互作用**：資料庫查得 100 筆潛在交互作用，但嚴重度分級皆為未知，例如 Phentermine、Pantoprazole、Doxycycline、Metformin、Omeprazole、Simvastatin、Prednisone 等，臨床意義需另行查證。

香港仿單的警語與禁忌症資料尚未取得，其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 1 個已完成的 Phase 2 隨機雙盲試驗直接針對脂漏性皮膚炎，另有 2 篇 RCT 系統性回顧顯示 pimecrolimus 1% 有效且耐受性良好。但缺少 ≥2 個已完成的 Phase 3 RCT，因此證據等級為 L2。
- 香港許可證未載明此適應症，屬於仿單外使用，須搭配安全防護。

**若要推進需要：**
- 取得 NCT00403559 的結果數據，並進行 Phase 3 確認性試驗
- 取得香港仿單的警語與禁忌症全文，完成安全性篩查
- 補充詳細作用機轉資料（MOA）
- 確認長期使用的惡性腫瘤風險監測計畫，並明確限制嬰幼兒與免疫低下族群的使用

**其他預測適應症的補充說明：**
- **疹（exanthem，排名 3）**：證據等級 L2，僅有口腔扁平苔癬、外陰硬化性苔癬等小型先導試驗，結果不一致，建議列為研究問題（Research Question）。
- **慢性萎縮性肢端皮膚炎（排名 4）**：僅有模型預測，無試驗與文獻，且屬螺旋體感染，外用免疫抑制劑可能適得其反，建議 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: pimecrolimus prescribing information, Oceanside Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6601e43e-ce7d-446a-8568-8e7b24b86f06) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

