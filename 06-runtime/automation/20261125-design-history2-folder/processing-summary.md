# 设计史2整批阅读与提炼记录

日期：2026-11-26。状态：`processed_pending_user_review`。

输入：`E:/设计史论/md 设计史2`。知识库：`D:/agent/cangku/MyAgent-vvhan`。

## 已记录范围

21份Markdown已完整逐节阅读，覆盖导论、第20—37章、目录和参考文献。目录与书目仅作导航，不把书目所列作品算作独立已读文献。

19张出版物卡（导论和18章）已保存，累计864条collected证据；412张图片按原相对路径归档，图片本体未逐图判读。

覆盖13655行、803个语义单元；本次第37章为877行、69个语义单元、100条证据、34张归档图片。

第37章重点为跨专业协作、标准化与量产、原型测试及维护、人因与形状编码、资源节约、信息展示以及设计劳动和歧视伦理。各条内容可沿卡片引用回到02-sources正文；缺陷与暂缓候选分别保存在03-processing对应目录。

## 核对结果

- 21份输入与登记集合一致；正文原件和归档逐字节一致。
- 412张引用图片哈希一致；每个正文行均恰好覆盖一次，孤儿0、重叠0；处理产物哈希一致。
- 19张卡片通过字段与引用格式校验，并与候选批准的精确内容哈希一致。
- 864条证据具有可定位原文，保持collected；全库证据ID唯一，证据日志对应校验10/10通过。
- 运行规模快照已由仓库原有write_health.py刷新；检查通过只说明机械对应成立。

待核断言候选共86项，逐条原因见各章candidate-ledger.jsonl；19份主题建议未应用。

## 尚待处理

内容仍待复核及必要的外部史实核验；图片尚未逐张视觉判读。原书作者、版次、出版年、ISBN继续留未知，待用户补充。译名、错年、缺句和跨图断行已记录，不改原文、不凭模型记忆填补。

本批主题建议尚未应用到正式分类，未新增正式跨文献关系。来源处于同系列独立性组，章节不能相互当作独立佐证。未把任何本批内容提升为confirmed或externally_verified。

## 来源明细

| 来源 | 行数 | 语义单元 | collected证据 | 归档图片 |
|---|---:|---:|---:|---:|
| 参考文献（导航） | 347 | 14 | 0 | 0 |
| [导论](../../../04-knowledge/units/publications/design-history-vol2-introduction.md) | 27 | 5 | 4 | 0 |
| 目录（导航） | 73 | 5 | 0 | 0 |
| [第20章苏联](../../../04-knowledge/units/publications/design-history-ch20-soviet-union.md) | 429 | 27 | 19 | 19 |
| [第21章魏玛德国](../../../04-knowledge/units/publications/design-history-ch21-weimar-germany.md) | 594 | 37 | 23 | 29 |
| [第22章法国](../../../04-knowledge/units/publications/design-history-ch22-france.md) | 421 | 28 | 21 | 20 |
| [第23章英国](../../../04-knowledge/units/publications/design-history-ch23-britain.md) | 529 | 33 | 25 | 20 |
| [第24章西欧与南欧](../../../04-knowledge/units/publications/design-history-ch24-western-southern-europe.md) | 956 | 51 | 38 | 33 |
| [第25章中欧和东欧](../../../04-knowledge/units/publications/design-history-ch25-central-eastern-europe.md) | 911 | 51 | 37 | 27 |
| [第26章 斯堪的纳维亚](../../../04-knowledge/units/publications/design-history-ch26-scandinavia.md) | 415 | 32 | 29 | 20 |
| [第27章意大利、德国、苏联和葡萄牙](../../../04-knowledge/units/publications/design-history-ch27-italy-germany-ussr-portugal.md) | 923 | 43 | 46 | 42 |
| [第28章美国](../../../04-knowledge/units/publications/design-history-ch28-united-states.md) | 1373 | 67 | 82 | 31 |
| [第29章 拉丁美洲：古巴、墨西哥和巴西](../../../04-knowledge/units/publications/design-history-ch29-cuba-mexico-brazil.md) | 885 | 38 | 36 | 18 |
| [第30章 拉丁美洲：智利、阿根廷](../../../04-knowledge/units/publications/design-history-ch30-chile-argentina.md) | 563 | 38 | 44 | 7 |
| [第31章英联邦国家：加拿大、澳大利亚和新西兰](../../../04-knowledge/units/publications/design-history-ch31-canada-australia-new-zealand.md) | 896 | 57 | 70 | 14 |
| [第32章 近东及中东地区](../../../04-knowledge/units/publications/design-history-ch32-near-middle-east.md) | 1175 | 74 | 78 | 49 |
| [第33章非洲](../../../04-knowledge/units/publications/design-history-ch33-africa.md) | 686 | 37 | 60 | 12 |
| [第34章 亚洲：印度、缅甸及其他地区](../../../04-knowledge/units/publications/design-history-ch34-india-burma-regions.md) | 425 | 25 | 39 | 10 |
| [第35章亚洲：中国和暹罗](../../../04-knowledge/units/publications/design-history-ch35-china-siam.md) | 474 | 30 | 48 | 13 |
| [第36章亚洲：日本](../../../04-knowledge/units/publications/design-history-ch36-japan.md) | 676 | 42 | 65 | 14 |
| [第37章二战时期](../../../04-knowledge/units/publications/design-history-ch37-second-world-war.md) | 877 | 69 | 100 | 34 |

详细机器核对记录见[coverage-audit.json](coverage-audit.json)。

## 2026-11-26后续处理追加

86个待核候选已逐项回原文复看，35项不采纳、51项继续待核；28项局部外核、六个PDF原页与三张图片局部观察已留痕。用户批准的五主题方案已应用到19张卡。初始汇总中的86项deferred、19份主题未应用及图片0判读为处理前快照。详情见[后续复核报告](review-and-topics-20261126/report.md)。

## 2026-11-26继续复核追加

在前次51项deferred中，13项精确错误不采纳，1项生年疑点以no_delta结案，37项继续deferred；其中3项本轮只核清部分。累计局部外核45项。新增18张图片观察，北欧章20张均看过，全批累计21张、尚余391张。全部验证等级和证据状态保持。明细见[继续复核报告](review-continued-20261126/report.md)。

## 2026-11-26剩余候选与法国章复核追加

新增19项回看，16项精确表述不予采纳（11项外部错配、5项本地证据或范围不足），3项继续待核。累计64 rejected、1 no_delta、21 deferred；局部外核55个候选、59次记录。法国章新增20个图片资产观察（19图版、1标题页），全批累计41，尚余371。完整边界见[本轮报告](review-remaining-20261126/report.md)。

## 2026-11-26非洲亚洲与专题追查追加

本轮11项追查、6项精确候选不予采纳、5项继续待核。累计70 rejected、1 no_delta、15 deferred；外核62个候选70次记录。三章新增35个图片资产观察，累计76，尚余336。局部知识缺口和技术限制见[本轮报告](review-africa-asia-20261126/report.md)。

## 2026-11-26太平洋地区图像复核追加

三章35张图版已逐一观察，累计111/412个资产，尚余301。新增2项图文疑点独立追踪；原86项候选仍70 rejected、1 no_delta、15 deferred。Veliero复看仍partial，外核62个候选、71次记录。详见[本轮报告](review-pacific-visual-20261126/report.md)。

## 2026-11-26苏联与魏玛图像复核追加

逐一观察48个图像资产，含1张标题页；累计159/412，尚余253。2项图文疑点追查后继续待核；原候选状态、62项外核及71次历史均保持。见[本轮报告](review-soviet-weimar-visual-20261126/report.md)。

## 2026-11-26英国及欧洲三章图像复核追加

新增79个图像资产观察，含2张标题页、77张图版；累计238/412，尚余174。新增1项封面年份疑点，单列累计3项。原候选状态及62项外核、71次历史保持。见[本轮报告](review-europe-visual-20261126/report.md)。

## 2026-11-26意大利等国与美洲三章图像复核追加

新增91个资产观察，含2张标题页、89张图版；累计329/412，尚余83。新增1项日期疑点，单列累计4项；原候选及外核历史状态保持。见[本轮报告](review-italy-americas-visual-20261126/report.md)。

## 2026-11-26图像观察覆盖收尾

新增83个图像文件观察，含1张标题页及82个图版或片段；累计412/412，逐归档资产观察覆盖完成。低清裁片限制保留，不能等同全部属性核验。图文疑点新增1项、累计5项；原候选仍15项待核，864条证据仍collected。详见[覆盖汇总与完整待核清单](review-image-coverage-20261126/report.md)。

## 2026-11-26首组文字证据复核

导论4条、苏联章19条、魏玛德国章23条，共46条现有证据逐条限定支持范围后applied，46行日志同步写回，4处要点收窄。三卡仍source_backed_only；本批尚818条collected，原候选15项与图文5项疑点保留。详见[本轮记录](review-evidence-intro-soviet-weimar-20261126/report.md)。

## 2026-11-27法国英国文字证据复核

法国21条、英国25条，共46条现有证据逐条限定支持范围后applied，46行日志同步写回，10处要点收窄。两卡仍source_backed_only；累计92条已apply，本批尚772条collected，原候选15项与图文5项疑点保留。详见[本轮记录](review-evidence-france-britain-20261127/report.md)。

## 2026-11-27西欧与南欧文字证据复核

本章38条现有证据逐条限定范围后applied，38行验证日志同步写回，6处要点收窄。卡片仍source_backed_only；累计130条apply，734条仍collected，原候选15项及图文5项疑点保留。详见[本轮记录](review-evidence-west-south-20261127/report.md)。

## 2026-11-27中欧和东欧文字证据复核

本章37条现有证据逐条限定范围后applied，37行日志同步写回，7处要点收窄。卡片仍source_backed_only；累计167条apply，697条仍collected，原候选15项及图文5项疑点保留。详见[本轮记录](review-evidence-central-east-20261127/report.md)。

## 2026-11-27斯堪的纳维亚文字证据复核

本章29条现有证据逐条限定范围后applied，29行日志同步写回，7处要点收窄。卡片仍source_backed_only；累计196条apply，668条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-scandinavia-20261127/report.md)。

## 2026-11-27意大利德国苏联葡萄牙文字证据复核

本章46条现有证据逐条限定范围后applied，46行日志同步写回，7处要点收窄。卡片仍source_backed_only；累计242条apply，622条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-four-regimes-20261127/report.md)。

## 2026-11-27美国文字证据复核

本章82条现有证据逐条限定范围后applied，82行日志同步写回，7处要点收窄。卡片仍source_backed_only；累计324条apply，540条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-us-20261127/report.md)。

## 2026-11-27古巴墨西哥巴西文字证据复核

本章36条现有证据逐条限定范围后applied，36行日志同步写回，5处要点收窄。卡片仍source_backed_only；累计360条apply，504条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-cuba-mexico-brazil-20261127/report.md)。

## 2026-11-27智利阿根廷等五国文字证据复核

本章44条现有证据逐条限定范围后applied，44行日志同步写回，4处要点收窄。卡片仍source_backed_only；累计404条apply，460条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-chile-argentina-20261127/report.md)。

## 2026-11-27加拿大澳大利亚新西兰文字证据复核

本章70条现有证据逐条限定范围后applied，70行日志同步写回，6处要点收窄。卡片仍source_backed_only；累计474条apply，390条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-commonwealth-20261127/report.md)。

## 2026-11-27近东及中东文字证据复核

本章78条现有证据逐条限定范围后applied，78行日志同步写回，4处要点收窄。卡片仍source_backed_only；累计552条apply，312条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-near-middle-20261127/report.md)。

## 2026-11-27非洲文字证据复核

本章60条现有证据逐条限定范围后applied，60行日志同步写回，3处要点收窄。卡片仍source_backed_only；累计612条apply，252条仍collected，原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-africa-20261127/report.md)。

## 2026-11-27印度缅甸文字证据复核

本章39条现有证据逐条限定范围后applied，39行日志同步写回，2处要点收窄。卡片保持source_backed_only；累计651条applied，213条collected。原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-india-burma-20261127/report.md)。

## 2026-11-27中国暹罗文字证据复核

本章48条现有证据逐条限定范围后applied，48行日志同步，3处要点收窄。卡片保持source_backed_only；累计699条applied，165条collected。原候选15项及图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-china-siam-20261127/report.md)。

## 2026-11-27日本文字证据复核

本章65条现有证据逐条限定范围后applied，65行日志同步，5处要点收窄。卡片仍source_backed_only；累计764条applied，100条collected。原候选15项和图文5项疑点保留，暂无必须由用户裁决的新问题。详见[本轮记录](review-evidence-japan-20261127/report.md)。

## 2026-11-27二战文字证据复核与全批收尾

本章100条现有证据逐条限定范围后applied，100行日志同步，5处要点收窄。全批864条文字证据均已逐条复核，0条collected，19张卡片保持source_backed_only。原候选15项与图文5项疑点及未知出版信息继续保留；阶段完成不等于全部史实独立确认。详见[本轮记录](review-evidence-ww2-20261127/report.md)。
