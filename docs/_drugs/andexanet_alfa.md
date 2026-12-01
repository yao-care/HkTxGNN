---
layout: default
title: Andexanet Alfa
parent: 僅模型預測 (L5)
nav_order: 63
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Andexanet Alfa：預測新適應症為Glanzmann 血小板無力症 (Glanzmann thrombasthenia)（證據等級 L5）。原適應症：香港許可證未載明適應症文字（依藥理屬 FXa 抑制劑逆轉劑）"
monitor_inn: "ANDEXANET ALFA"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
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

## Andexanet alfa：從 FXa 抑制劑逆轉到血友病（Glanzmann 血小板無力症等出血性疾病）
{: .text-alpha }

## 一句話總結

Andexanet alfa 是重組的 FXa 誘餌蛋白，用於逆轉 FXa 抑制劑的抗凝血作用。
TxGNN 模型預測它可能對 **Glanzmann 血小板無力症 (Glanzmann thrombasthenia)** 有效（另有 3 個預測：血小板釋放障礙、偽血管性血友病、血友病）。
目前**沒有臨床試驗**支持，僅有與預測疾病關聯薄弱的文獻，整體屬於模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明適應症文字（依藥理屬 FXa 抑制劑逆轉劑） |
| 預測新適應症 | Glanzmann 血小板無力症 (Glanzmann thrombasthenia) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 未上市（已註銷許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 0 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Andexanet Alfa 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「凝血因子Xa（重組）inactivated-zhzo透過結合並隔離FXa抑制劑rivaroxaban及apixaban，以發揮其促凝血作用。ANDEXXA蛋白質另一項已觀察到的促凝血作用，為其能夠結合組織因子途徑抑制劑（TFPI）並抑制其活性。」英文原文："Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)."（[DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c)，版本日期 2025-05-23；查閱日期 2026-11-19）。根據藥理知識，andexanet alfa 是一種無催化活性的重組 FXa 誘餌，會結合並隔離直接 FXa 抑制劑（也包括經抗凝血酶作用的 LMWH／fondaparinux），使內源性 FXa 恢復功能。

然而，Glanzmann 血小板無力症是整合素 αIIbβ3（GPIIb/IIIa）缺陷造成的血小板聚集障礙，與 FXa 抑制無關。其他預測疾病也有同樣問題：血小板釋放障礙是顆粒內容物釋放缺陷，偽血管性血友病是血小板 GPIbα 功能增強突變，血友病則是 FVIII 或 FIX 缺乏（位於 FXa 上游）。Andexanet alfa 都無法補足或繞過這些缺陷。

因此，**未發現合理的機轉連結**。0.9977 的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，只是計算預測，不代表療效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下 9 篇文獻是以「血友病」檢索得到，主要與 andexanet alfa 的抗凝血逆轉用途或 DOAC 對檢驗的干擾有關，**並未測試它對血友病的治療效果**。其餘三個預測疾病則無文獻。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38620086](https://pubmed.ncbi.nlm.nih.gov/38620086/) | 2024 | 世代研究 | Circulation | ANNEXA-4 次分析：服用 FXa 抑制劑的急性消化道出血患者使用 andexanet alfa 的療效與安全性 |
| [33742436](https://pubmed.ncbi.nlm.nih.gov/33742436/) | 2021 | 指引／回顧 | Thromb Haemost | ICSH 更新 DOAC 實驗室檢測建議，提及 DOAC 逆轉劑的核准 |
| [31962376](https://pubmed.ncbi.nlm.nih.gov/31962376/) | 2020 | 實驗室比較研究 | Haemophilia | 以 andexanet alfa 中和 rivaroxaban，降低其對 FVIII／FIX 檢測的干擾（屬檢驗用途，非治療） |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Review | Curr Pharm Des | 新型止血藥物與抗凝血拮抗劑的圍手術期麻醉考量 |
| [30309890](https://pubmed.ncbi.nlm.nih.gov/30309890/) | 2018 | Review | Blood | 創傷出血患者逆轉抗 FXa 藥物的未滿足需求 |
| [26519420](https://pubmed.ncbi.nlm.nih.gov/26519420/) | 2016 | Review | Drug Saf | NOAC 逆轉策略的發展現況與未來展望 |
| [27254626](https://pubmed.ncbi.nlm.nih.gov/27254626/) | 2016 | Review | Dtsch Med Wochenschr | 加護病房凝血障礙新知，含 NOAC 出血處置 |
| [36819179](https://pubmed.ncbi.nlm.nih.gov/36819179/) | 2023 | Review | EJHaem | 英國醫院 andexanet alfa 使用方案回顧 |
| [42033142](https://pubmed.ncbi.nlm.nih.gov/42033142/) | 2026 | 立場聲明 | Br J Haematol | 英國血液學會對 andexanet alfa 使用的立場聲明 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68130 | ANDEXXA POWDER FOR SOLUTION FOR INFUSION 200MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 已註銷 |

<!-- licenses:end -->

---

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 四個預測疾病都沒有臨床試驗，也找不到合理的機轉連結；高 TxGNN 分數只是計算預測。
- 檢索到的文獻都是在談抗凝血逆轉，並未評估 andexanet alfa 對這些出血性疾病的療效，因此不構成支持證據。

**若要推進需要：**
- 取得 andexanet alfa 完整的作用機轉資料，確認是否存在任何對血小板或內源性凝血缺陷的作用。
- 取得香港原廠仿單，釐清核准適應症、警語與禁忌症（目前無法進行安全性篩選）。
- 提出可驗證的機轉假說，並先做前臨床研究。
- 若臨床上確有此類患者，應留意其屬於「血友病等患者同時服用 FXa 抑制劑」的情境，這是現有適應症內的逆轉用途，不屬於新適應症。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

