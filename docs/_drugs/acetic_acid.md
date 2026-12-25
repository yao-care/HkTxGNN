---
layout: default
title: Acetic Acid
parent: 僅模型預測 (L5)
nav_order: 19
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Acetic Acid：預測新適應症為排名第一：細菌感染後疾患 (post-bacterial disorder)（證據等級 L5）。原適應症：外耳炎、外耳疾病"
monitor_inn: "ACETIC ACID"
predicted_indications: ["post-bacterial disorder", "postinfectious vasculitis", "post-infectious syndrome", "Chagas cardiomyopathy", "infective urethral stricture", "infection-related hemolytic uremic syndrome", "drug-induced osteoporosis", "pityriasis simplex", "tinea corporis"]
---

# Acetic Acid
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## 醋酸（Acetic Acid）：從外耳炎到細菌感染後疾患（post-bacterial disorder）
{: .text-alpha }

## 一句話總結

醋酸是一種外用抗菌劑，原本用於外耳炎與外耳疾病。
TxGNN 模型的預測排名第一為**細菌感染後疾患 (post-bacterial disorder)**，但該預測完全沒有實證支持，且機轉上缺乏合理性。
在所有預測中，證據相對最多的是**體癬 (Tinea Corporis)**：有 **0 個臨床試驗**、**10 篇文獻**（多為年代久遠的報告或體外研究）。因此本報告以體癬作為主要討論對象，並說明排名第一預測的限制。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 外耳炎、外耳疾病（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 排名第一：細菌感染後疾患 (post-bacterial disorder)；證據相對最多者：體癬 (Tinea Corporis) |
| TxGNN 預測分數 | 細菌感染後疾患 0.9998；體癬 0.9925 |
| 證據等級 | 細菌感染後疾患 L5；體癬 L4 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold（體癬可列為研究問題） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Acetic Acid 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「醋酸具有抗菌及抗真菌作用；丙二醇具親水性，並可提供低表面張力；苄索氯銨（benzethonium chloride）為一種界面活性劑，可促進溶液與組織接觸。」英文原文："Acetic acid is antibacterial and antifungal; propylene glycol is hydrophilic and provides a low surface tension; benzethonium chloride is a surface active agent that promotes contact of the solution with tissues."（[DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d)，版本日期 2026-03-18；查閱日期 2026-11-19）。根據已知資訊，醋酸是外用抗菌劑，可酸化局部環境，抑制 Pseudomonas 等細菌生長。這解釋了它用於外耳炎的原因。

**排名第一的「細菌感染後疾患」**屬於感染後的非感染性後遺症，外用抗菌劑的酸化作用無法解釋其療效，機轉連結不成立。排名第 2 至第 7 的預測（感染後血管炎、感染後症候群、恰加斯心肌病變、感染性尿道狹窄、感染相關溶血性尿毒症候群、藥物引起的骨質疏鬆）同樣沒有臨床試驗或直接文獻，且機轉上也不合理。

**體癬**則有較合理的機轉：酸性環境可抑制皮癬菌生長，與醋酸在外耳炎中的抗菌作用概念相近。支持證據包括：
- 1946–1958 年間關於頭癬與足癬使用稀釋醋酸（常與碘合用）的歷史報告
- 體外甲癬模型與有機酸抑制皮癬菌的實驗室研究

這些證據多屬間接、年代久遠、無對照或受合併治療干擾，且沒有現代對照研究針對體癬。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為體癬預測的相關文獻。其中數篇為分析化學、乳酸菌或發酵產物研究，與醋酸的直接關聯有限。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [20256868](https://pubmed.ncbi.nlm.nih.gov/20256868/) | 1947 | 歷史病例系列 | The Urologic and cutaneous review | 以特殊碘與稀釋醋酸治療頭癬，較大規模病患系列（無摘要，與其他治療混合） |
| [20996178](https://pubmed.ncbi.nlm.nih.gov/20996178/) | 1946 | 歷史臨床報告 | JAMA | 以特殊碘與稀釋醋酸治療頭癬（無摘要） |
| [20983383](https://pubmed.ncbi.nlm.nih.gov/20983383/) | 1946 | 歷史臨床報告 | Arch Dermatol Syphilol | 同樣為頭癬的碘加稀釋醋酸治療報告（無摘要） |
| [13616002](https://pubmed.ncbi.nlm.nih.gov/13616002/) | 1958 | 歷史臨床報告 | Vestnik dermatologii i venerologii | 以遞增濃度醋酸治療足癬（無摘要） |
| [26857689](https://pubmed.ncbi.nlm.nih.gov/26857689/) | 2016 | 體外研究 | Mycoses | 在體外甲癬模型中比較七種外用抗真菌產品對紅色毛癬菌類（T. mentagrophytes）的抑制活性 |
| [31049344](https://pubmed.ncbi.nlm.nih.gov/31049344/) | 2019 | 臨床報告 | Skin Appendage Disorders | 化學換膚作為老年或糖尿病患者甲癬口服藥的替代方案 |
| [33625606](https://pubmed.ncbi.nlm.nih.gov/33625606/) | 2021 | 體外研究 | World J Microbiol Biotechnol | 植物乳桿菌菌株可抑制紅色毛癬菌生長，與有機酸相關 |
| [16233325](https://pubmed.ncbi.nlm.nih.gov/16233325/) | 2002 | 體外研究 | J Biosci Bioeng | 乳酸菌發酵草本產物在低 pH 下抑制皮癬菌，中和後活性消失 |
| [37256034](https://pubmed.ncbi.nlm.nih.gov/37256034/) | 2023 | 病例系列（安全性） | Arch Plast Surg | 韓國民俗療法造成燒傷的病因報告，提示濃醋酸的局部安全疑慮 |
| [30941788](https://pubmed.ncbi.nlm.nih.gov/30941788/) | 2019 | 分析化學研究 | Biomed Chromatogr | 抗真菌藥 tolnaftate 的層析分析，與本主題無關 |

另外，排名第三的「感染後症候群」僅有一篇感染後腸躁症動物模型的系統性回顧（PMID 20848144），並未評估醋酸，不構成直接證據。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-32227 | TANA CORN AND WART SOLVENT | 複方 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |

<!-- licenses:end -->

此產品名稱顯示為雞眼與疣的外用溶劑，與外耳炎及體癬皆非直接對應的產品。

---

<!-- review:begin hk-lf-20261225-acetic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Acetic Acid 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | acetic acid; camphor; menthol; salicylic acid | 1 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-acetic_acid-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（來自知識圖譜關聯，非仿單內容）：遺傳性紫質症、紫質代謝疾病、紫質症、單純疱疹感染、膝狀神經節帶狀疱疹。
- **局部安全疑慮**：文獻 PMID 37256034 提示，使用濃度過高的醋酸等民俗療法可能造成燒傷，外用時須控制濃度。

其餘警語、禁忌與藥物交互作用資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 排名第一的預測（細菌感染後疾患）及其他多數預測僅有模型分數，無臨床試驗或直接文獻，機轉上亦不合理，不建議推進。
- 體癬雖有合理的局部抗真菌機轉，但證據僅為歷史報告與體外研究，無現代對照研究，也無試驗登記，因此維持證據等級 L4，可作為研究問題而非開發決策。

**若要推進需要：**
- 取得醋酸的作用機轉資料（如 DrugBank）
- 取得香港許可證的仿單，確認警語、禁忌與核准適應症
- 針對體癬設計體外 MIC 試驗，測試不同濃度醋酸對皮癬菌的抑制效果，並與標準抗真菌藥比較
- 若體外結果良好，再設計小規模、有對照的外用濃度與皮膚刺激性研究
- 確認適用的外用劑型與安全濃度範圍，評估燒傷與皮膚刺激風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

