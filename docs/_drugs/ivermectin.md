---
layout: default
title: Ivermectin
parent: 僅模型預測 (L5)
nav_order: 494
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ivermectin：預測新適應症為外陰陰道念珠菌病 (Vulvovaginal Candidiasis)（證據等級 L5）。原適應症：類圓線蟲病、盤尾絲蟲症"
monitor_inn: "Ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "candida glabrata", "neonatal candidiasis", "congenital candidiasis", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
---

# Ivermectin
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

## Ivermectin：從類圓線蟲病與盤尾絲蟲症到外陰陰道念珠菌病
{: .text-alpha }

## 一句話總結

Ivermectin 是一種抗寄生蟲藥物，原本用於治療類圓線蟲病（strongyloidiasis）與盤尾絲蟲症（onchocerciasis）。
TxGNN 模型預測它可能對**外陰陰道念珠菌病 (Vulvovaginal Candidiasis)** 有效，但目前**沒有任何臨床試驗或相關文獻**支持，僅屬模型預測，機轉上也缺乏合理依據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 類圓線蟲病、盤尾絲蟲症 |
| 預測新適應症 | 外陰陰道念珠菌病 (Vulvovaginal Candidiasis) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 8 張／共 8 張） |
| 許可證數 | 8 張（有效 8 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ivermectin 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「使用人類肝臟微粒體及重組CYP450酶進行的體外研究顯示，ivermectin主要經CYP3A4代謝。」英文原文："In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4."（[DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd)，版本日期 2024-09-20；查閱日期 2026-11-19）。就已知資訊，Ivermectin 是抗寄生蟲藥物，作用於無脊椎動物的麩胺酸門控氯離子通道（glutamate-gated chloride channels），使寄生蟲麻痺死亡。

然而，真菌細胞並沒有這類標的，因此念珠菌感染在機轉上並無已知的合理連結。原適應症為寄生蟲感染，新預測適應症為真菌感染，兩者病原體類型不同。

這個高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。排名前 10 的預測多為念珠菌或外陰陰道相關疾病，呈現同一類別聚集的現象，也支持這個判斷。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首要預測適應症（外陰陰道念珠菌病），目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58372 | ALFAMEC INJ 1% (VET) | 單一成分 | ALFAMEDIC LIMITED | 有效 |
| HK-64980 | SOOLANTRA CREAM 10MG/G | 單一成分 | GALDERMA HONG KONG LIMITED | 有效 |
| HK-47901 | HEARTGARD PLUS CHEW TAB 136MCG/114MG(VET) | 複方 | BOEHRINGER INGELHEIM ANIMAL HEALTH （HONG KONG） LIMITED | 有效 |
| HK-47899 | HEARTGARD-PLUS CHEW TAB 272MCG/227MG(VET) | 複方 | BOEHRINGER INGELHEIM ANIMAL HEALTH （HONG KONG） LIMITED | 有效 |
| HK-47900 | HEARTGARD PLUS CHEW TAB 68MCG/57MG (VET) | 複方 | BOEHRINGER INGELHEIM ANIMAL HEALTH （HONG KONG） LIMITED | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

另有 3 張 TRI-HEART PLUS（獸用）許可證；含本藥成分的許可證包括單一成分與複方製劑（含與 pyrantel 的複方），張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。多數為獸用產品，其中 SOOLANTRA 為外用乳膏。許可證資料中未載明劑型與核准適應症。

<!-- review:begin hk-lic-20261124b-ivermectin-1 -->

> **查核更正（2026-11-24）**：原文為「另有 3 張 TRI-HEART PLUS（獸用）許可證，共 8 張有效單方許可證。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-ivermectin-1 -->

---

<!-- review:begin hk-lf-20261225-ivermectin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ivermectin 在資料中有 8 項註冊，其中 8 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ivermectin; pyrantel (as embonate) | 6 |
| 有效成分組合（註冊名單原文） | ivermectin | 2 |
| 註冊證持有商 | ALFAMEDIC LIMITED | 4 |
| 註冊證持有商 | BOEHRINGER INGELHEIM ANIMAL HEALTH （HONG KONG） LIMITED | 3 |
| 註冊證持有商 | GALDERMA HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 6 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 8 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ivermectin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：絲蟲症 (filariasis)、羅阿絲蟲症 (loiasis)。此資料來自知識圖譜，並非仿單內容。
- **藥物交互作用**：共查得 100 筆，其中中度交互作用包括 Warfarin、Dicoumarol、Clarithromycin、Aprepitant、Cobicistat、Deferasirox、Fostamatinib、Ethanol、Abametapir (topical)、Iodide I-123 與 I-131 等。另有多筆等級未明，如 Omeprazole、Prednisone、Dexamethasone、Heparin 等。
- **特殊族群**：預測清單中的新生兒念珠菌病，須留意 Ivermectin 一般不建議用於極低體重或極年幼嬰兒。

仿單的警語與禁忌資料尚未取得，其餘安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 證據僅有模型預測（L5），沒有臨床試驗或直接相關文獻，且 Ivermectin 對真菌沒有已知的作用機轉。
- 外陰陰道念珠菌病已有多種有效的核准抗黴菌藥物，缺乏依據的再利用沒有明顯優勢。

**若要推進需要：**
- 取得 Ivermectin 的作用機轉資料，並評估是否具抗黴菌活性。
- 進行體外（in vitro）對念珠菌的抗黴菌試驗，作為最低限度的生物學驗證。
- 取得香港衛生署的仿單，完成警語與禁忌症的安全性篩選。
- 在上述證據出現之前，不建議投入臨床開發資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-11-24 | 「另有 3 張 TRI-HEART PLUS（獸用）許可證，共 8 張有效單方許可」→「另有 3 張 TRI-HEART PLUS（獸用）許可證；含」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 8 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

