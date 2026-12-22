---
layout: default
title: Letrozole
parent: 僅模型預測 (L5)
nav_order: 609
evidence_level: L5
indication_count: 4
drugbank_id: DB01006
monitor_inn: "LETROZOLE"
predicted_indications: ["nipple carcinoma", "Ehrlich tumor carcinoma", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-23
description: "Letrozole：預測新適應症為乳頭癌 (nipple carcinoma)（證據等級 L5）。香港藥劑製品註冊：14 張（有效 13 張）"
---

# Letrozole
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

## Letrozole: 乳頭癌 (nipple carcinoma)
{: .text-alpha }

## 一句話總結

Letrozole 是一種非類固醇類芳香環轉化酶抑制劑，透過降低雌激素合成來作用。
TxGNN 模型預測它可能對**乳頭癌 (nipple carcinoma)** 有效，
目前**沒有臨床試驗**，僅有 **8 篇文獻**（皆為病例報告或病例回顧），且未顯示 letrozole 對此疾病的具體療效。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 乳頭癌 (nipple carcinoma) |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 13 張／共 14 張） |
| 許可證數 | 14 張（有效 13 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Letrozole 是非類固醇類芳香環轉化酶抑制劑，可降低體內雌激素的合成。根據美國 FDA 核准的 Letrozole 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「部分乳癌的生長受雌激素刺激或維持。對於被認為具荷爾蒙反應性（即雌激素及／或黃體素受體陽性或受體狀態未知）之乳癌，其治療曾包括多種降低雌激素濃度（卵巢切除術、腎上腺切除術、腦下垂體切除術）或抑制雌激素作用（抗雌激素及黃體素類藥物）的方法。[…] Letrozole 是芳香環轉化酶系統的非類固醇競爭性抑制劑；它抑制雄激素轉化為雌激素。」英文原文："The growth of some cancers of the breast is stimulated or maintained by estrogens. Treatment of breast cancer thought to be hormonally responsive (i.e., estrogen and/or progesterone receptor positive or receptor unknown) has included a variety of efforts to decrease estrogen levels (ovariectomy, adrenalectomy, hypophysectomy) or inhibit estrogen effects (antiestrogens and progestational agents). […] Letrozole is a nonsteroidal competitive inhibitor of the aromatase enzyme system; it inhibits the conversion of androgens to estrogens."（[DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406)，版本日期 2026-06-11；查閱日期 2026-12-22）。

乳頭區域的癌症（包括 Paget 型疾病、乳突狀癌與副乳癌）常為荷爾蒙受體陽性，因此「剝奪雌激素」的機轉在生物學上有其合理性，模型的高分也與此方向一致。

不過，目前檢索到的文獻都是病例報告或病例回顧，沒有任何一篇顯示 letrozole 對乳頭癌有具體療效。因此這項預測目前只是機轉上的推論，較像是把既有的乳癌用藥延伸到罕見的解剖亞型，而不是全新的藥物再利用。依證據規則，沒有直接研究此疾病療效的試驗或文獻，證據等級為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33120755](https://pubmed.ncbi.nlm.nih.gov/33120755/) | 2020 | 病例報告／病例系列 | Medicine | 探討新輔助內分泌治療用於乳房低分化神經內分泌癌；設計與 letrozole 的角色尚未確認 |
| [41607681](https://pubmed.ncbi.nlm.nih.gov/41607681/) | 2026 | 病例報告與文獻回顧 | Clinical Case Reports | 源自乳頭的實性乳突狀原位癌，標準診斷與治療證據有限 |
| [40395253](https://pubmed.ncbi.nlm.nih.gov/40395253/) | 2025 | 病例報告 | Cureus | 乳頭血性分泌物的乳癌病人出現腋下復發 |
| [39682607](https://pubmed.ncbi.nlm.nih.gov/39682607/) | 2024 | 病例報告 | Diagnostics | 乳下區副乳癌合併同側乳癌的罕見個案 |
| [34495428](https://pubmed.ncbi.nlm.nih.gov/34495428/) | 2021 | 病例報告與回顧 | Surgical Case Reports | 乳下區副乳癌的罕見個案 |
| [42305961](https://pubmed.ncbi.nlm.nih.gov/42305961/) | 2026 | 病例報告 | Frontiers in Medicine | 副乳癌、甲狀腺乳突癌與鼻腔發炎性乳突瘤同時發生的個案 |
| [42040393](https://pubmed.ncbi.nlm.nih.gov/42040393/) | 2026 | 病例報告 | Clinical Case Reports | 逆極性高細胞乳癌的分子特徵（IDH1 R132 突變），無 letrozole 相關證據 |
| [42416948](https://pubmed.ncbi.nlm.nih.gov/42416948/) | 2026 | 病例報告／影像研究 | Cureus | 旺盛型小葉原位癌的超音波表現，無治療證據 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42537 | FEMARA TAB 2.5MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-65626 | LETROZOLE SANDOZ TABLETS 2.5MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-64679 | ACCORD LETROZOLE TABLETS 2.5MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-61004 | LETROZOLE-TEVA TAB 2.5MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 已註銷 |
| HK-62001 | LETROZOLE STADA TABLETS 2.5MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 荷爾蒙治療（芳香環轉化酶抑制劑），非傳統細胞毒性藥物 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **需留意的併存疾病**：在本報告所整理的資料中，與下列情況有禁忌關聯的紀錄（並非來自仿單文字）：肝衰竭、肝硬化、骨質疏鬆（含停經後骨質疏鬆）、高膽紅素血症（含遺傳性）、Gilbert 症候群、腦血管疾病。
- **藥物交互作用**：資料中共有 100 筆交互作用紀錄，其中標示為中度的有 Aprepitant；其餘多數等級未知，包括 Calcitriol、Glimepiride、Lansoprazole、Granisetron、Famotidine、乙醯水楊酸、Pantoprazole、Morphine、Metformin、Omeprazole 等。

仿單層級的警語與禁忌尚待補充，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，文獻僅為病例報告，且沒有研究直接顯示 letrozole 對乳頭癌的療效，證據等級為 L5。雖然機轉上合理且模型分數高，仍不足以推進。

**若要推進需要：**
- 取得 letrozole 的完整作用機轉資料
- 取得香港仿單的警語與禁忌資料
- 針對乳頭區域癌症（如荷爾蒙受體陽性者）進行系統性文獻回顧或回溯性病例研究，評估 letrozole 的實際療效
- 確認受體狀態與既有乳癌適應症之間的關係，判斷是否屬於既有用途的延伸

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前共有 12 張有效單方許可證，」→「目前含本藥成分的許可證皆為單方（HK-61004 已註銷；張」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

