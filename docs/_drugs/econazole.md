---
layout: default
title: Econazole
parent: 僅模型預測 (L5)
nav_order: 306
drugbank_id: DB01127
evidence_level: L5
indication_count: 2
monitor_inn: "Econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-11-24
description: "Econazole：預測新適應症為毛外型感染性疾病 (Ectothrix Infectious Disease)（證據等級 L5）。原適應症：知識圖譜記錄的用途：足癬、體癬、癬菌感染、皮膚念珠菌症、花斑癬、腹股溝與肛周皮癬菌病"
---

# Econazole
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Econazole：從皮膚黴菌感染到毛外型髮癬菌感染 (Ectothrix Infectious Disease)
{: .text-alpha }

## 一句話總結

Econazole 是咪唑類抗黴菌藥，知識圖譜記錄的用途包括足癬、體癬、皮膚念珠菌症與花斑癬等皮膚黴菌感染。
TxGNN 模型預測它可能對**毛外型感染性疾病 (Ectothrix Infectious Disease)** 有效，預測分數約 0.9997。
目前**沒有任何臨床試驗或文獻**直接支持這個方向，證據僅限於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的用途：足癬、體癬、癬菌感染、皮膚念珠菌症、花斑癬、腹股溝與肛周皮癬菌病（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 毛外型感染性疾病 (Ectothrix Infectious Disease) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold |

另有第二個預測：毛內型感染性疾病 (Endothrix Infectious Disease)，分數 0.9997，同樣為 L5、Hold，詳見後文。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Econazole 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ecoza 局部用泡沫劑是一種唑類抗真菌藥。[…] Econazole nitrate 是一種唑類抗真菌劑，可抑制真菌細胞色素 P-450 介導的 14α-羊毛固醇去甲基酶。此酶的功能是將羊毛固醇轉化為麥角固醇。14α-甲基固醇的累積與其後真菌細胞壁中麥角固醇的流失相關，且可能是 econazole 抑制真菌活性的原因。」英文原文："Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole."（[DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577)，版本日期 2023-12-04；查閱日期 2026-11-19）。就藥理類別而言，Econazole 屬咪唑類抗黴菌藥，一般認為其作用是抑制真菌 14α-去甲基酶 (CYP51)，阻斷麥角固醇合成，破壞真菌細胞膜完整性。此機轉描述屬於分析推論，並非來自本報告的資料欄位。

毛外型感染是皮癬菌（如小孢子菌、毛癬菌）在毛髮表面形成孢子的感染。分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學實證。

實務上有明顯限制：毛髮感染（如頭癬）外用藥難以穿透毛囊，標準治療通常需全身性抗黴菌藥。毛內型感染（孢子位於毛幹內，如 *T. tonsurans*）的穿透問題更明顯。外用 Econazole 單獨使用的療效值得存疑。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以下列出 5 張主要許可證，資料中未提供劑型與核准適應症文字。

<!-- review:begin hk-lic-20261124b-econazole-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 16 張有效的單一成分許可證，皆為上市狀態。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-econazole-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-36295 | ECOMI VAGINAL PESSARIES 150MG | 單一成分 | CNW (HK) LTD | 有效 |
| HK-34621 | ECONAZOLE SUPP 150MG "YUNG SHIN" | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-57772 | ZYME SOLUTION 10MG/ML | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-58828 | EKONA VAGINAL SUPP 150MG | 單一成分 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-54354 | PICOSONE CREAM | 複方 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

其餘 11 張以乳膏為主（部分為含其他成分的複方）。

<!-- review:begin hk-lic-20261124d-econazole-1 -->

> **查核更正（2026-11-24）**：原文為「（部分品名顯示為含其他成分的組合名稱，但登記資料標示為單一成分）」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-econazole-1 -->

<!-- review:begin hk-lf-20261225-econazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Econazole 在資料中有 16 項註冊，其中 16 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | econazole nitrate; triamcinolone acetonide | 9 |
| 有效成分組合（註冊名單原文） | econazole nitrate | 4 |
| 有效成分組合（註冊名單原文） | econazole nitrate; neomycin sulfate; triamcinolone acetonide | 1 |
| 有效成分組合（註冊名單原文） | econazole nitrate; gentamicin (as sulfate); triamcinolone acetonide | 1 |
| 有效成分組合（註冊名單原文） | clobetasol propionate; econazole nitrate; mepyramine maleate; neomycin sulfate | 1 |
| 註冊證持有商 | YUNG SHIN CO LTD | 3 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 2 |
| 註冊證持有商 | WINGS PHARMACEUTICAL LTD | 2 |
| 註冊證持有商 | CNW (HK) LTD | 1 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 1 |
| 註冊證持有商 | 其餘 7 項 | 7 |
| 製劑類別 | 複方 | 12 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 16 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-econazole-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 41 筆潛在交互作用，嚴重度分級皆為未知。部分例子包括 Clotrimazole、Fluconazole、Dexamethasone、Fluticasone、Clopidogrel、Heparin、Metformin、Omeprazole、Diazepam、Lorazepam。

其他安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 兩個預測（毛外型、毛內型感染）皆無任何臨床試驗或文獻，僅有模型分數，證據等級為 L5。
- 外用劑型對毛髮內部感染的穿透性有限，標準治療通常是全身性藥物，外用 Econazole 的臨床價值不明。

**若要推進需要：**
- 檢索並確認 Econazole 對毛癬菌、小孢子菌的體外感受性與頭癬相關研究。
- 補齊作用機轉資料與香港仿單的警語及禁忌症。
- 評估外用劑型對毛囊與毛幹的穿透性，以及與全身性抗黴菌藥合併使用的可行性。
- 確認各許可證的核准適應症文字，以釐清實際已核准的使用範圍。

## 附：第二個預測（毛內型感染性疾病）

| 項目 | 內容 |
|------|------|
| 預測新適應症 | 毛內型感染性疾病 (Endothrix Infectious Disease) |
| TxGNN 預測分數 | 0.9997 |
| 臨床試驗／文獻 | 無 |
| 證據等級 | L5 |
| 建議決策 | Hold |

評估邏輯與上述相同：機轉上有合理性，但孢子位於毛幹內，外用藥穿透受限，缺乏任何實證。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |
| 2026-11-24 | 「香港共有 16 張有效的單一成分許可證，皆為上市狀態。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-24 | 「（部分品名顯示為含其他成分的組合名稱，但」→「（部分為含其他成分的複方）」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 16 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

