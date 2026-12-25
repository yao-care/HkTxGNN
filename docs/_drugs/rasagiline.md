---
layout: default
title: Rasagiline
parent: 僅模型預測 (L5)
nav_order: 759
evidence_level: L5
indication_count: 6
monitor_inn: "RASAGILINE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis"]
last_modified_at: 2026-11-24
description: "Rasagiline：預測新適應症為PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration)（證據等級 L5）。原適應症：帕金森氏症及相關帕金森氏症候群"
---

# Rasagiline
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Rasagiline：從帕金森氏症到 PLA2G6 相關神經退化症
{: .text-alpha }

## 一句話總結

Rasagiline 是一種 MAO-B 抑制劑，知識圖譜中記錄的原適應症為帕金森氏症及多種帕金森氏症候群。
TxGNN 模型預測它可能對 **PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅屬於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 帕金森氏症及相關帕金森氏症候群（知識圖譜記錄；香港許可證資料未提供核准適應症文字） |
| 預測新適應症 | PLA2G6 相關神經退化症 (PLA2G6-associated neurodegeneration) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rasagiline 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「AZILECT是一種選擇性、不可逆的MAO-B抑制劑，適用於治療特發性帕金森氏症。一項旨在研究AZILECT與遞增劑量tyramine併用時對血壓影響的臨床試驗結果顯示，健康受試者在接受建議劑量AZILECT期間攝取大量tyramine時，其功能選擇性可能並不完全。[…] 在針對腦、肝及腸組織進行的離體動物研究中，rasagiline顯示為一種強效、不可逆的B型單胺氧化酶（MAO-B）選擇性抑制劑。」英文原文："AZILECT is a selective, irreversible MAO-B inhibitor indicated for the treatment of idiopathic Parkinson’s disease. The results of a clinical trial designed to examine the effects of AZILECT on blood pressure when it is administered with increasing doses of tyramine indicates the functional selectivity can be incomplete when healthy subjects ingest large amounts of tyramine while receiving recommended doses of AZILECT. […] In ex vivo animal studies in brain, liver, and intestinal tissues, rasagiline was shown to be a potent, irreversible monoamine oxidase type B (MAO-B) selective inhibitor."（[DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60)，版本日期 2020-06-30；查閱日期 2026-11-19）。依一般藥理知識，rasagiline 為不可逆的 MAO-B 抑制劑，可減少多巴胺分解，並被報告具有神經保護與抗細胞凋亡的特性。此部分為背景說明，並非本次資料所提供的證據。

PLA2G6 相關神經退化症（包含嬰兒型神經軸突營養不良與 PLA2G6 相關肌張力不全－帕金森氏症）與帕金森氏症一樣，有帕金森氏症表現及 α-突觸核蛋白病變。因此理論上，rasagiline 可能改善多巴胺功能失調所致的症狀。

不過，高預測分數很可能反映的是疾病在知識網絡中與已列帕金森氏症候群距離相近，而非實際的生物學證據。目前沒有任何試驗或文獻佐證，這個連結只是計算層面的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67707 | RASAGILINE TABLETS 1MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |
| HK-68563 | SINOREN TABLETS 1MG | 單一成分 | SINO PACIFIC PHARMA COMPANY LIMITED | 有效 |
| HK-60594 | AZILECT TAB 1MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-68329 | RASAGILINE GENEPHARM TABLETS 1MG | 單一成分 | SB PHARMA LIMITED | 有效 |
| HK-68530 | RASAGEN TABLETS 1MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

另有 HK-67847（RASAGILINA FARMOZ TABLETS 1MG）與 HK-69047（RASAGILINE SANDOZ TABLETS 1MG），皆為單一成分許可證（張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261117-rasagiline-1 -->

> **查核更正（2026-11-24）**：原文為「另有 HK-67847（RASAGILINA FARMOZ TABLETS 1MG），共 6 張有效單一成分許可證」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69047 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-rasagiline-1 -->

<!-- review:begin hk-lf-20261225-rasagiline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rasagiline 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rasagiline (as tartrate) | 5 |
| 有效成分組合（註冊名單原文） | rasagiline (as mesilate) | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 1 |
| 註冊證持有商 | Lundbeck HK Limited | 1 |
| 註冊證持有商 | SB PHARMA LIMITED | 1 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-rasagiline-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（來自知識圖譜，並非仿單內容）：高血壓、多系統萎縮、姿勢性低血壓、姿勢性直立心搏過速症候群、藥物引起的異動症、癲癇、雙極性疾患、肝臟疾病、膽囊疾病、黑色素瘤、嗜鉻細胞瘤及副神經節瘤等。
- **藥物交互作用**（共查得 100 筆，以下為部分）：
  - 重大：Bupropion、Morphine
  - 中度：Epinephrine、Cimetidine、Phentermine、Dronabinol，以及多種胰島素與降血糖藥（如 Glimepiride、Chlorpropamide）

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型計算，沒有任何針對 PLA2G6 相關神經退化症的臨床試驗或文獻，證據等級為 L5。
- 該疾病為罕見遺傳性神經退化症，且知識圖譜另顯示 rasagiline 與多項疾病有禁忌關聯，需審慎評估。

**若要推進需要：**
- 補充 rasagiline 的作用機轉資料，並建立與 PLA2G6 病理（如 α-突觸核蛋白、脂質代謝異常）的具體機轉連結
- 進行文獻回顧或前臨床（細胞或動物模型）研究驗證
- 取得香港原廠仿單，完成警語與禁忌的安全性篩選
- 評估兒童及年輕族群的用藥安全性與劑量

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「另有 HK-67847（RASAGILINA FARMOZ TABLETS 1M」→「另有 HK-67847（RASAGILINA FARMOZ 」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

