---
layout: default
title: Pravastatin
parent: 高證據等級 (L1-L2)
nav_order: 725
drugbank_id: DB00175
evidence_level: L2
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
description: "Pravastatin：預測新適應症為HIV 感染 (HIV infectious disease)，實質為 HIV 相關血脂異常與心血管風險 (HIV infectious disease)（證據等級 L2）。香港藥劑製品註冊：8 張（有效 6 張）"
---

# Pravastatin
{: .fs-9 }

證據等級: **L2** | 預測適應症: **6** 個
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

## Pravastatin: HIV 感染 (HIV infectious disease)，實質為 HIV 相關血脂異常與心血管風險 (HIV infectious disease)
{: .text-alpha }

## 一句話總結

Pravastatin 是一種 statin 類降血脂藥，原本用於高脂血症、動脈粥狀硬化與腦中風等心腦血管疾病。
TxGNN 模型預測它可能對**HIV 感染 (HIV infectious disease)** 有效，但從現有證據看，合理的方向是 **HIV 患者的血脂異常與心血管風險管理**，而非抗病毒作用。
目前有 **12 個臨床試驗**和 **20 篇文獻**支持這個方向。

> 說明：本報告以 TxGNN 模型（深度學習）預測分數最高的 HIV 感染（0.9974）為主，其他預測列於結論供參考。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | HIV 感染 (HIV infectious disease)，實質為 HIV 相關血脂異常與心血管風險 (HIV infectious disease) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 6 張／共 8 張） |
| 許可證數 | 8 張（有效 6 張） |
| 建議決策 | Proceed with Guardrails（限定為 HIV 血脂異常管理的研究方向） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pravastatin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pravastatin 是 HMG-CoA 還原酶的可逆性抑制劑，此酶為將 HMG-CoA 轉化為 mevalonate（膽固醇的前驅物）的速率限制酶。」英文原文："Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d)，版本日期 2026-10-23；查閱日期 2026-11-19）。已知 Pravastatin 屬於 HMG-CoA 還原酶抑制劑（statin），可降低膽固醇合成並增加肝臟 LDL 受體，其在血脂異常的療效已被證實。

HIV 感染者常因蛋白酶抑制劑（PI）等抗反轉錄病毒療法出現血脂異常，並有較高的心血管疾病風險。Pravastatin 不經 CYP3A4 代謝，與蛋白酶抑制劑及藥效增強劑的交互作用較其他 statin 少，因此在這個族群特別有臨床意義。

需要強調的是，現有證據支持的是**降血脂與心血管風險管理**，並沒有證據顯示 Pravastatin 對 HIV 病毒本身有直接抗病毒效果。

---

## 臨床試驗證據

以下列出與 HIV 預測最相關的試驗（共 12 個，列出 10 個）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | 完成 | 630 | 比較 fenofibrate 與 pravastatin 用於 HIV 感染者的血脂異常 |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | 完成 | 40 | 隨機雙盲、安慰劑對照，評估 pravastatin 用於接受 PI 治療的 HIV 高脂血症患者 |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 完成 | 86 | 比較 rosuvastatin 與 pravastatin 用於接受抗病毒治療的血脂異常患者 |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | 完成 | 21 | 隨機雙盲，評估 pravastatin 用於接受 HAART 與 PI 的高膽固醇 HIV 患者 |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | 未知 | 60 | ezetimibe＋fenofibrate 對比 pravastatin 單藥，用於接受 PI 的 HIV 高脂血症 |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 完成 | 10 | 比較 pravastatin 40 mg 與高劑量 rosuvastatin，對象為合併冠心病的 HIV 患者 |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | 完成 | 32 | darunavir/ritonavir 與 pravastatin 交互作用的 SLCO1B1 基因多型研究 |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | 完成 | 24 | 健康受試者中 raltegravir 對 pravastatin 藥動學的影響 |
| [NCT00000941](https://clinicaltrials.gov/study/NCT00000941) | Phase 1 | 完成 | 56 | 蛋白酶抑制劑與 pravastatin 等降血脂藥的藥動學交互作用 |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | 完成 | 56 | efavirenz 與 nelfinavir 對 pravastatin 等 statin 血中濃度的影響 |

另有 NCT00039663、NCT04425902、NCT00982189 等相關性較低的試驗，未列入。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 系統性回顧 | Am J Cardiol | 評估 statin 在 HIV 感染者中的效用 |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | 隨機安慰劑對照研究 | AIDS | pravastatin 對 HIV 感染男性的體組成與心血管標記的影響 |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | 隨機開放性研究 | Curr HIV Res | 比較 rosuvastatin、pravastatin、atorvastatin 用於 PI 相關高膽固醇血症 |
| [26148680](https://pubmed.ncbi.nlm.nih.gov/26148680/) | 2015 | 隨機交叉研究 | BMC Res Notes | pravastatin、植物固醇及合併療法對 HIV 患者血脂的影響 |
| [28252528](https://pubmed.ncbi.nlm.nih.gov/28252528/) | 2017 | 臨床研究 | AIDS | pitavastatin 與 pravastatin 對 HIV 免疫活化與動脈發炎標記的影響 |
| [22770622](https://pubmed.ncbi.nlm.nih.gov/22770622/) | 2012 | Review | Expert Opin Pharmacother | statin 治療 HIV 相關血脂異常的安全性與有效性 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Review | Am J Cardiovasc Drugs | statin 與 HIV 藥物交互作用的處理建議 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | statin 與抗病毒蛋白酶抑制劑的交互作用 |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | 實務研究 | J Antimicrob Chemother | 抗反轉錄病毒藥物與 statin 交互作用的真實世界處理 |
| [27192322](https://pubmed.ncbi.nlm.nih.gov/27192322/) | 2016 | Review | Expert Opin Pharmacother | HIV 相關代謝異常的藥物治療 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60762 | PRAVINAT 20 TAB 20MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 已註銷 |
| HK-60761 | PRAVINAT 10 TAB 10MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 已註銷 |
| HK-52753 | PMS-PRAVASTATIN TAB 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-52754 | PMS-PRAVASTATIN TAB 20MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-52735 | APO-PRAVASTATIN TAB 10MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

上表未列的另有 HK-52755、HK-49921、HK-67527，其中 HK-67527（PRAVAFEN）為與 fenofibrate 的複方、其餘為單一成分（張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261124b-pravastatin-1 -->

> **查核更正（2026-12-01）**：原文為「另有 3 張有效許可證（HK-52755、HK-49921、HK-67527），均為單一成分製劑，共 8 張。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-pravastatin-1 -->

---

<!-- review:begin hk-lf-20261225-pravastatin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Pravastatin 在資料中有 8 項註冊，其中 6 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | pravastatin sodium | 5 |
| 有效成分組合（註冊名單原文） | fenofibrate; pravastatin sodium | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | GALEPHAR HK LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-pravastatin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單內容，僅供參考）：腎臟疾病、肝臟疾病、膽囊疾病、肌病變、橫紋肌溶解症、血小板低下、痛風、消化性潰瘍等。
- **藥物交互作用**：資料庫共記錄 100 筆，其中中度交互作用包括 Clarithromycin、Metronidazole、Rosuvastatin、Simvastatin、Tinidazole、Eluxadoline、Naltrexone、Pectin。與其他 statin 併用須特別留意。
- 與 HIV 相關的蛋白酶抑制劑及藥效增強劑，已有多項藥動學研究（見上方試驗）。

其餘警語與禁忌資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有多個 Phase 2–4 試驗與系統性回顧支持 Pravastatin 用於 HIV 感染者的血脂異常，且因不經 CYP3A4 代謝，與抗病毒藥物交互作用較少。
- 證據僅支持血脂與心血管風險管理，不支持抗病毒效果，因此應限定適應症範圍。

**其他預測適應症簡評：**
- **同型接合子家族性高膽固醇血症、家族性高膽固醇血症**：與現有降血脂用途高度重疊，屬延伸而非新用途。同型接合子型的 LDL 受體活性極低，statin 效果預期有限。列出的試驗多為 alirocumab 等其他藥物。
- **低 α 脂蛋白血症**：僅有間接文獻（Hold）。
- **神經發育疾病、猿猴免疫缺乏病毒感染、貓後天免疫缺乏症候群、膽固醇 7α-羥化酶缺乏、CETP 缺乏**：僅有模型預測，無試驗與文獻支持（Hold）。

**若要推進需要：**
- 取得完整的作用機轉資料與香港仿單的警語、禁忌與核准適應症
- 針對 HIV 族群的前瞻性、足夠樣本數的隨機試驗，以心血管事件為終點
- 與現行抗反轉錄病毒療法併用的劑量與交互作用監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d) |
| 2026-12-01 | 「另有 3 張有效許可證（HK-52755、HK-49921、HK-67527），」→「另有 HK-52755、HK-49921、HK-67527 」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

