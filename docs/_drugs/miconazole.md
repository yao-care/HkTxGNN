---
layout: default
title: Miconazole
parent: 中證據等級 (L3-L4)
nav_order: 583
drugbank_id: DB01110
evidence_level: L4
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Miconazole"
predicted_indications: ["acne (disease)"]
description: "Miconazole：預測新適應症為痤瘡 (acne (disease))（證據等級 L4）。香港藥劑製品註冊：86 張（有效 85 張）"
---

# Miconazole
{: .fs-9 }

證據等級: **L4** | 預測適應症: **1** 個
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

## Miconazole: 痤瘡 (acne (disease))
{: .text-alpha }

## 一句話總結

Miconazole 是咪唑類（imidazole）抗黴菌藥，在香港以外用乳膏及陰道劑型上市。
TxGNN 模型預測它可能對**痤瘡 (acne (disease))** 有效，
目前**無臨床試驗**，僅有 **4 篇文獻**（1 篇綜述、1 篇split-face 臨床研究、1 篇相關疾病治療試驗、1 篇體外研究）提供間接線索，證據等級為 **L4**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 痤瘡 (acne (disease)) |
| TxGNN 預測分數 | 0.9954 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 85 張／共 86 張） |
| 許可證數 | 86 張（有效 85 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Miconazole 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Miconazole為一種抗真菌藥物。[…] Miconazole抑制細胞色素P450 14α-去甲基酶，從而抑制ergosterol（真菌細胞膜的必要成分）的合成。Miconazole亦影響三酸甘油酯及脂肪酸的合成，並抑制氧化酶及過氧化酶，使細胞內活性氧物質的量增加。」英文原文："Miconazole is an antifungal drug. […] Miconazole inhibits the enzyme cytochrome P450 14α-demethylase which leads to inhibition of ergosterol synthesis, an essential component of the fungal cell membrane. Miconazole also affects the synthesis of triglycerides and fatty acids and inhibits oxidative and peroxidative enzymes, increasing the amount of reactive oxygen species within the cell."（[DailyMed: Oravig (miconazole) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc2427ff-e566-4b48-b289-9e51c011250a)，版本日期 2026-01-08；查閱日期 2026-11-19）。依已知的藥物類別機轉，Miconazole 屬咪唑類抗黴菌藥，透過抑制 CYP51（羊毛固醇 14-α-去甲基酶）阻斷黴菌麥角固醇合成。

與痤瘡的關聯可從三方面推論：
1. 體外研究顯示唑類抗黴菌藥對痤瘡丙酸桿菌（*Cutibacterium / Propionibacterium acnes*）具抗菌活性（PMID 20045949）。
2. Miconazole 對馬拉色菌（*Malassezia*，又稱 Pityrosporum）有效；馬拉色菌毛囊炎在臨床上常被誤認為痤瘡（PMID 8593718）。
3. 已有文獻提到 Miconazole 在皮膚上可能具抗發炎作用，或有助於發炎性皮疹（PMID 18627330、15536660）。

需注意：以上為依藥物類別所作的合理推論，並非藥物專屬的已驗證機轉。TxGNN 分數是計算模型的預測，不能取代臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18627330](https://pubmed.ncbi.nlm.nih.gov/18627330/) | 2008 | Review | Expert Opin Pharmacother | 回顧 Miconazole 對皮膚疾病的多重作用，含抗菌與抗發炎效果 |
| [15536660](https://pubmed.ncbi.nlm.nih.gov/15536660/) | 2004 | 臨床研究（split-face） | Skin Res Technol | 以半臉對照與儀器評估處理經期相關輕度發炎性痤瘡；規模可能較小，非關鍵性試驗 |
| [8593718](https://pubmed.ncbi.nlm.nih.gov/8593718/) | 1995 | 臨床研究 | Clin Exp Dermatol | 馬拉色菌毛囊炎（常被誤診為痤瘡）的診斷與治療試驗，屬鑑別診斷疾病而非典型痤瘡 |
| [20045949](https://pubmed.ncbi.nlm.nih.gov/20045949/) | 2010 | 體外研究 | Biol Pharm Bull | 檢測唑類抗黴菌藥對痤瘡患者分離之痤瘡丙酸桿菌的體外活性 |

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張：

<!-- review:begin hk-lic-20261117-miconazole-1 -->

> **查核更正（2026-11-24）**：原文為「目前資料顯示香港共有 20 張有效的單一成分許可證，且清單可能不完整。」。已更正：HK-48144 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-miconazole-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-45780 | DECOZOL CREAM 2% | 單一成分 | TAISHO PHARMACEUTICAL (HK) LTD | 有效 |
| HK-68769 | MICODERM CREAM 2% W/W | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-45689 | AXCEL MICONAZOLE CREAM 2% | 單一成分 | KOTRA PHARMA (HONG KONG) COMPANY | 有效 |
| HK-18530 | DAFRIN VAG TAB 100MG | 單一成分 | WILCOME PHARMACEUTICAL CO LTD | 有效 |
| HK-57834 | GYNO-MICOZO VAGINAL SOFT CAPSULE 0.4G | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |

上表列出其中 5 張（共 86 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-miconazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Miconazole 在資料中有 86 項註冊，其中 85 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | clobetasol propionate; diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate | 22 |
| 有效成分組合（註冊名單原文） | diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate; triamcinolone acetonide | 20 |
| 有效成分組合（註冊名單原文） | miconazole nitrate | 17 |
| 有效成分組合（註冊名單原文） | hydrocortisone; miconazole nitrate | 12 |
| 有效成分組合（註冊名單原文） | betamethasone (as dipropionate); clioquinol; diphenhydramine hydrochloride; miconazole nitrate; neomycin sulfate; tolnaftate | 5 |
| 有效成分組合（註冊名單原文） | hydrocortisone acetate; miconazole nitrate | 2 |
| 有效成分組合（註冊名單原文） | 其餘 6 項 | 7 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 20 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 15 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 13 |
| 註冊證持有商 | YUNG SHIN CO LTD | 4 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 4 |
| 註冊證持有商 | 其餘 16 項 | 29 |
| 製劑類別 | 複方 | 68 |
| 製劑類別 | 單一成分 | 17 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 85 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-miconazole-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分例子。
  - 中度：Paclitaxel、Fentanyl、Alfentanil、Acalabrutinib、Nifedipine、Amlodipine、Amiodarone、Amitriptyline、Alprazolam、Ethinylestradiol、Estradiol、Hydrocodone
  - 輕度：Dolutegravir、Loratadine、Amphotericin B

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何針對痤瘡的臨床試驗，文獻僅為綜述、體外研究、小型臨床研究及相關疾病（馬拉色菌毛囊炎）的資料，缺乏直接證據，證據等級為 L4。
- 高分 TxGNN 預測（0.9954）僅屬計算結果，現階段適合作為研究問題而非臨床推進。

**若要推進需要：**
- 取得 Miconazole 的作用機轉資料及香港仿單中的警語與禁忌症
- 設計針對痤瘡（區分馬拉色菌毛囊炎）的對照試驗，評估外用 Miconazole 的療效與安全性
- 釐清抗菌與抗發炎作用在痤瘡病灶的實際貢獻
- 評估外用劑型的皮膚耐受性及與併用藥物的交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前資料顯示香港共有 20 張有效的單一成分許可證，且清單可能不完整。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Oravig (miconazole) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc2427ff-e566-4b48-b289-9e51c011250a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 85 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

