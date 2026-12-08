# 第四章暂存卡门禁报告

- 暂存卡 416 张，排除候选 6 条。
- 首轮门禁通过 416 张，失败 0 张。
- 全量确认通过 416 张，失败 0 张。
- 两轮均以绝对路径逐卡运行仓库的单卡门禁。
- 两轮均核对 04-knowledge、units 和 quality 的目录修改时间。
- 输入候选 SHA-256 `0b2fad056dedadbc1a6bfdcc7cb5deeba509c9fe6eba8e2956056863f734f825`。

## 修复记录

- 首轮门禁全部通过，无门禁修复项。

## 人工复核清单

- 所有卡均以候选短引和摘要生成。门禁只检查结构。仅有一处文字定位的卡片，三条要点包含对象、引句和证据范围。
- 候选未单列短引所在行，使用其正文位置组作回查范围。图注只作视觉定位。
- slug 优先采用候选所列拉丁字母名称，其余使用题名的机械罗马字转写。待人工核对惯用拼写与正式库重名。

| 候选 ID | 暂存卡 | 待人工复核 |
| --- | --- | --- |
| cand-entity-ch04-001 | [第4章 中世纪欧洲和伊斯兰世界（800—1200）](units/publications/di4zhang-zhong-shi-ji-ou-zhou-he-yi-si-lan-shi-jie-800-1200.md) | 仅一处文字定位，补独立要点；缺字段 authors、published_date、identifier |
| cand-entity-ch04-002 | [欧洲](units/places/ou-zhou.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-003 | [伊斯兰世界](units/places/yi-si-lan-shi-jie.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-004 | [伊斯兰教](units/terms/yi-si-lan-jiao.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-005 | [基督教](units/terms/ji-du-jiao.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-006 | [非洲](units/places/fei-zhou.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-007 | [中东](units/places/zhong-dong.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-008 | [欧洲中世纪](units/terms/ou-zhou-zhong-shi-ji.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-009 | [罗马帝国](units/institutions/luo-ma-di-guo.md) | 复核短引坐标与多条提及的角色；缺字段 org_type、founded、location |
| cand-entity-ch04-010 | [文艺复兴](units/terms/wen-yi-fu-xing.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-011 | [维京人](units/institutions/vikings.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-012 | [维京人袭击欧洲沿海](units/events/wei-jing-ren-xi-ji-ou-zhou-yan-hai.md) | 仅一处文字定位，补独立要点；缺字段 outcome |
| cand-entity-ch04-013 | [维京战船](units/terms/wei-jing-zhan-chuan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-014 | [方形帆](units/terms/fang-xing-fan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-015 | [罗马三排桨座战船](units/terms/luo-ma-san-pai-jiang-zuo-zhan-chuan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-016 | [船身雕刻](units/procedures/chuan-shen-diao-ke.md) | 仅一处文字定位，补独立要点；缺字段 steps |
| cand-entity-ch04-017 | [君士坦丁堡](units/places/jun-shi-tan-ding-bao.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-018 | [西欧](units/places/xi-ou.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-019 | [封建庄园](units/terms/feng-jian-zhuang-yuan.md) | 复核短引坐标与多条提及的角色；缺字段 synonyms |
| cand-entity-ch04-020 | [中世纪欧洲教会](units/institutions/zhong-shi-ji-ou-zhou-jiao-hui.md) | 复核短引坐标与多条提及的角色；缺字段 org_type、founded、location |
| cand-entity-ch04-021 | [农奴](units/terms/nong-nu.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-022 | [修道院](units/terms/xiu-dao-yuan.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-023 | [缮写室](units/terms/scriptoria.md) | 复核短引坐标与多条提及的角色；缺字段 domain |
| cand-entity-ch04-024 | [自给自足经济](units/terms/zi-gei-zi-zu-jing-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-025 | [物物交换](units/terms/wu-wu-jiao-huan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-026 | [资本主义](units/terms/zi-ben-zhu-yi.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-027 | [本笃会](units/institutions/benedictine-order.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-028 | [西多会](units/institutions/cistercian-order.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-029 | [刘易斯·芒福德](units/persons/liu-yi-si-mang-fu-de.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-030 | [技术与文明](units/publications/ji-shu-yu-wen-ming.md) | 仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-031 | [机械钟表](units/terms/ji-xie-zhong-biao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-032 | [巴黎](units/places/ba-li.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-033 | [时间量化](units/terms/shi-jian-liang-hua.md) | 确认 idea 转为 term / concept；仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-034 | [劳动商品化](units/terms/lao-dong-shang-pin-hua.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-035 | [亨利·皮雷纳](units/persons/henri-pirenne.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-036 | [劳动分工](units/terms/lao-dong-fen-gong.md) | 仅一处文字定位，补独立要点；缺字段 synonyms |
| cand-entity-ch04-037 | [轮作](units/procedures/lun-zuo.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-038 | [重轮犁](units/terms/zhong-lun-li.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-039 | [地中海轻型犁](units/terms/de-zhong-hai-qing-xing-li.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-040 | [地中海](units/places/de-zhong-hai.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-041 | [木质牛轭](units/terms/mu-zhi-niu-e.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-042 | [二轮车](units/terms/er-lun-che.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-043 | [马颈圈](units/terms/ma-jing-quan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-044 | [中国](units/places/zhong-guo.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-045 | [马蹄铁](units/terms/ma-ti-tie.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-046 | [马镫](units/terms/ma-deng.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-047 | [马鞍](units/terms/ma-an.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-048 | [小林恩·怀特](units/persons/lynn-white-jr.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-049 | [锁子甲](units/terms/suo-zi-jia.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-050 | [巴比伦人](units/institutions/ba-bi-lun-ren.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-051 | [板甲](units/terms/ban-jia.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-052 | [头盔](units/terms/tou-kui.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-053 | [枪支](units/terms/qiang-zhi.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-054 | [刀剑](units/terms/dao-jian.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-055 | [康拉德·凯泽](units/persons/konrad-keyser.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-056 | [战争防御工事](units/publications/zhan-zheng-fang-yu-gong-shi.md) | 仅一处文字定位，补独立要点；缺字段 authors、published_date、identifier |
| cand-entity-ch04-057 | [攻城锤](units/terms/gong-cheng-chui.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-058 | [大炮](units/terms/da-pao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-059 | [战车](units/terms/zhan-che.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-060 | [火箭](units/terms/huo-jian.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-061 | [战舰](units/terms/zhan-jian.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-062 | [慕黎斯王子](units/persons/prince-maurice.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-063 | [标准化](units/terms/biao-zhun-hua.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-064 | [可替换部件](units/terms/ke-ti-huan-bu-jian.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-065 | [锄头](units/terms/chu-tou.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-066 | [干草叉](units/terms/gan-cao-cha.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-067 | [斧头](units/terms/fu-tou.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-068 | [新石器时代](units/terms/xin-shi-qi-shi-dai.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-069 | [收割用镰刀](units/terms/shou-ge-yong-lian-dao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-070 | [长柄大镰刀](units/terms/zhang-bing-da-lian-dao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-071 | [家畜育种](units/procedures/jia-chu-yu-zhong.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-072 | [手工业行会](units/terms/shou-gong-ye-xing-hui.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-073 | [希腊人](units/institutions/xi-la-ren.md) | 复核短引坐标与多条提及的角色；缺字段 founded、location |
| cand-entity-ch04-074 | [罗马人](units/institutions/luo-ma-ren.md) | 复核短引坐标与多条提及的角色；缺字段 founded、location |
| cand-entity-ch04-075 | [刺绣](units/procedures/ci-xiu.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-076 | [花边工艺](units/procedures/hua-bian-gong-yi.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-077 | [阿拉贡的凯萨琳](units/persons/a-la-gong-de-kai-sa-lin.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-078 | [亨利八世](units/persons/heng-li-ba-shi.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-079 | [英国](units/places/ying-guo.md) | 图注待视觉复核；复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-080 | [意大利](units/places/yi-da-li.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-081 | [拜占庭帝国](units/institutions/bai-zhan-ting-di-guo.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-082 | [南部低地国家](units/places/nan-bu-di-de-guo-jia.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-083 | [行会大师](units/terms/xing-hui-da-shi.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-084 | [雇佣工](units/terms/gu-yong-gong.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-085 | [学徒](units/terms/xue-tu.md) | 复核短引坐标与多条提及的角色；缺字段 synonyms |
| cand-entity-ch04-086 | [行会条例](units/terms/xing-hui-tiao-li.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-087 | [伦敦](units/places/lun-dun.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-088 | [市场经济](units/terms/shi-chang-jing-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-089 | [弗兰德斯](units/places/fu-lan-de-si.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-090 | [踏板梭织机](units/terms/ta-ban-suo-zhi-ji.md) | 仅一处文字定位，补独立要点；缺字段 synonyms |
| cand-entity-ch04-091 | [纺轮](units/terms/fang-lun.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-092 | [纺纱杆](units/terms/fang-sha-gan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-093 | [水磨](units/terms/shui-mo.md) | 复核短引坐标与多条提及的角色；缺字段 synonyms |
| cand-entity-ch04-094 | [工业革命](units/terms/gong-ye-ge-ming.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-095 | [X形凳子](units/terms/x-xing-deng-zi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-096 | [法国](units/places/fa-guo.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-097 | [墨洛温王朝](units/institutions/merovingian.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-098 | [达戈贝特](units/persons/da-ge-bei-te.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-099 | [达戈贝特铁质折叠椅](units/works/da-ge-bei-te-tie-zhi-zhe-die-yi.md) | 仅一处文字定位，补独立要点；缺字段 creator、date |
| cand-entity-ch04-100 | [克尔利斯椅](units/terms/ke-er-li-si-yi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-101 | [埃及王座](units/terms/ai-ji-wang-zuo.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-102 | [埃及](units/places/ai-ji.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-103 | [床头柜](units/terms/chuang-tou-gui.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-104 | [橱柜](units/terms/chu-gui.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-105 | [餐桌](units/terms/can-zhuo.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-106 | [床](units/terms/chuang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-107 | [长椅](units/terms/zhang-yi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-108 | [爱德华·卢西·史密斯](units/persons/ai-de-hua-lu-xi-shi-mi-si.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-114 | [W. H. G. 阿米蒂奇](units/persons/w-h-g-a-mi-di-qi.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-115 | [火药](units/terms/huo-yao.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-116 | [抛石机](units/terms/pao-shi-ji.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-117 | [投石机](units/terms/tou-shi-ji.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-118 | [弩炮](units/terms/nu-pao.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-119 | [周朝](units/institutions/zhou-chao.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-120 | [亚当·卢卡斯](units/persons/adam-lucas.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-121 | [中世纪工业革命](units/terms/zhong-shi-ji-gong-ye-ge-ming.md) | 确认 idea 转为 term / concept；复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-122 | [交换经济](units/terms/jiao-huan-jing-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-123 | [凸轮](units/terms/tu-lun.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-124 | [曲柄](units/terms/qu-bing.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-125 | [杵锤](units/terms/chu-chui.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-126 | [漂洗](units/procedures/piao-xi.md) | 复核短引坐标与多条提及的角色；缺字段 steps、outputs |
| cand-entity-ch04-127 | [锻铁](units/procedures/duan-tie.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-128 | [鼓风](units/procedures/gu-feng.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-129 | [蒸汽机](units/terms/zheng-qi-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-130 | [让·吉姆佩尔](units/persons/jean-gimpel.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-131 | [风车](units/terms/feng-che.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-132 | [弹弩](units/terms/dan-nu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-133 | [木炭](units/terms/mu-tan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-134 | [石灰窑](units/terms/shi-hui-yao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-135 | [海煤](units/terms/hai-mei.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-136 | [英国议会](units/institutions/ying-guo-yi-hui.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-137 | [1388年英国反污染法案通过](units/events/1388nian-ying-guo-fan-wu-ran-fa-an-tong-guo.md) | 仅一处文字定位，补独立要点 |
| cand-entity-ch04-138 | [菲隆](units/persons/fei-long.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-139 | [维拉尔·德·奥内库尔](units/persons/wei-la-er-de-ao-nei-ku-er.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-140 | [罗吉尔·培根](units/persons/luo-ji-er-pei-gen.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-141 | [方济会](units/institutions/fang-ji-hui.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-142 | [论艺术和自然界的秘密以及论魔法荒诞的信](units/archives/lun-yi-shu-he-zi-ran-jie-de-mi-mi-yi-ji-lun-mo-fa-huang-dan-de-xin.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-143 | [贤者之石](units/terms/philosopher-s-stone.md) | 确认 idea 转为 term / concept；仅一处文字定位，补独立要点 |
| cand-entity-ch04-144 | [炼金术](units/terms/lian-jin-shu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-145 | [罗伯特·格罗斯泰斯特](units/persons/luo-bo-te-ge-luo-si-tai-si-te.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-146 | [眼镜](units/terms/yan-jing.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-147 | [比萨](units/places/bi-sa.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-148 | [镜架](units/terms/jing-jia.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-149 | [凸透镜](units/terms/tu-tou-jing.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-150 | [普罗旺斯](units/places/pu-luo-wang-si.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-151 | [红衣主教休](units/persons/hugh.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-152 | [美国](units/places/mei-guo.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-153 | [大教堂](units/terms/da-jiao-tang.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-154 | [哥特式](units/terms/gothic.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-155 | [教堂的十字军东征](units/terms/jiao-tang-de-shi-zi-jun-dong-zheng.md) | 确认 idea 转为 term / concept；仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-156 | [巴黎圣母院](units/buildings/notre-dame-de-paris.md) | 仅一处文字定位，补独立要点；缺字段 construction_period、current_status、architect、commissioned_by |
| cand-entity-ch04-157 | [沙特尔大教堂](units/buildings/chartres.md) | 仅一处文字定位，补独立要点；缺字段 construction_period、current_status、architect、commissioned_by |
| cand-entity-ch04-158 | [鲁昂大教堂](units/buildings/rouen.md) | 仅一处文字定位，补独立要点；缺字段 construction_period、current_status、architect、commissioned_by |
| cand-entity-ch04-159 | [拱顶](units/terms/gong-ding.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-160 | [原尺寸放样](units/procedures/yuan-chi-cun-fang-yang.md) | 仅一处文字定位，补独立要点 |
| cand-entity-ch04-161 | [木质模板](units/terms/mu-zhi-mo-ban.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-162 | [彩色玻璃制作](units/procedures/cai-se-bo-li-zhi-zuo.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-163 | [石刻](units/procedures/shi-ke.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs |
| cand-entity-ch04-164 | [A. W. N. 普金](units/persons/a-w-n-pu-jin.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-165 | [威廉·莫里斯](units/persons/wei-lian-mo-li-si.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-166 | [德国](units/places/de-guo.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-167 | [沃尔特·格罗皮乌斯](units/persons/wo-er-te-ge-luo-pi-wu-si.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-168 | [包豪斯](units/institutions/bao-hao-si.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-169 | [包豪斯学院宣言](units/publications/bao-hao-si-xue-yuan-xuan-yan.md) | 仅一处文字定位，补独立要点；缺字段 authors、published_date、identifier |
| cand-entity-ch04-170 | [维拉尔·德·奥内库尔绘画集](units/archives/wei-la-er-de-ao-nei-ku-er-hui-hua-ji.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-171 | [李奥纳多·达·芬奇](units/persons/li-ao-na-duo-da-fen-qi.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-172 | [建筑平面图](units/terms/jian-zhu-ping-mian-tu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-173 | [立面图](units/terms/li-mian-tu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-174 | [维拉尔机械鹰](units/works/wei-la-er-ji-xie-ying.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-175 | [螺丝](units/terms/luo-si.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-176 | [杠杆](units/terms/gang-gan.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-177 | [永动机](units/terms/yong-dong-ji.md) | 确认 idea 转为 term / concept；仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-178 | [素描](units/procedures/su-miao.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-179 | [泥金手抄本](units/terms/ni-jin-shou-chao-ben.md) | 图注待视觉复核；复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-180 | [抄写员](units/terms/chao-xie-yuan.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-181 | [饰稿员](units/terms/shi-gao-yuan.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-182 | [制书作家（scrittore）](units/terms/scrittore.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-183 | [排版](units/procedures/pai-ban.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs、outputs |
| cand-entity-ch04-184 | [圣经](units/publications/sheng-jing.md) | 复核短引坐标与多条提及的角色；缺字段 authors、published_date、identifier |
| cand-entity-ch04-185 | [福音书](units/terms/fu-yin-shu.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-186 | [凯尔经](units/archives/kai-er-jing.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-187 | [苏格兰](units/places/su-ge-lan.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-188 | [爱奥那岛](units/places/iona.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-189 | [凯尔斯](units/places/kai-er-si.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-190 | [爱尔兰](units/places/ai-er-lan.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-191 | [马太福音](units/publications/ma-tai-fu-yin.md) | 仅一处文字定位，补独立要点；缺字段 authors、published_date、identifier |
| cand-entity-ch04-192 | [凯尔经 Chi Rho Iota 页](units/works/kai-er-jing-chi-rho-iota-ye.md) | 仅一处文字定位，补独立要点；缺字段 creator、medium、date |
| cand-entity-ch04-193 | [杜若经](units/archives/du-ruo-jing.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-194 | [林迪斯法恩福音书](units/archives/lin-di-si-fa-en-fu-yin-shu.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-195 | [凯尔特福音书](units/terms/kai-er-te-fu-yin-shu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-196 | [天主教](units/terms/tian-zhu-jiao.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-197 | [斯瓦比亚](units/places/swabia.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-198 | [斯瓦比亚女修道院诗集](units/archives/si-wa-bi-ya-nu-xiu-dao-yuan-shi-ji.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-199 | [祈祷书（Books of Hours）](units/terms/books-of-hours.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-200 | [圣徒日历](units/terms/sheng-tu-ri-li.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-201 | [贝里公爵](units/persons/duc-du-berry.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-202 | [贝里公爵书写室](units/institutions/duc-du-berry.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-203 | [荷兰](units/places/he-lan.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-204 | [林堡兄弟](units/institutions/limbourgs.md) | 复核短引坐标与多条提及的角色；缺字段 founded、location |
| cand-entity-ch04-205 | [贝里公爵的豪华时祷书](units/archives/bei-li-gong-jue-de-hao-hua-shi-dao-shu.md) | 仅一处文字定位，补独立要点；缺字段 custodian、reference_code、date_range、extent、access_conditions |
| cand-entity-ch04-206 | [天文图表](units/terms/tian-wen-tu-biao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-207 | [古腾堡](units/persons/gu-teng-bao.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-208 | [古腾堡版圣经](units/publications/gu-teng-bao-ban-sheng-jing.md) | 仅一处文字定位，补独立要点；缺字段 authors、published_date、identifier |
| cand-entity-ch04-209 | [木刻雕版](units/procedures/mu-ke-diao-ban.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-210 | [凯姆斯科特出版社](units/institutions/kelmscott.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-211 | [工艺美术设计](units/terms/gong-yi-mei-shu-she-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-212 | [布鲁斯·罗杰](units/persons/bruce-rogers.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-213 | [波特伦·格罗夫纳·古德休](units/persons/bo-te-lun-ge-luo-fu-na-gu-de-xiu.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-214 | [安色尔字体](units/terms/an-se-er-zi-ti.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-215 | [半安色尔字体](units/terms/half-uncial.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-216 | [罗马方正字体](units/terms/roman-square.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-217 | [卡洛林王朝](units/institutions/carolingian.md) | 图注待视觉复核；仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-218 | [卡洛林小草书体](units/terms/miniscule.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-219 | [法兰克](units/institutions/fa-lan-ke.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-220 | [查理曼大帝](units/persons/charlemagne.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-221 | [中欧](units/places/zhong-ou.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-222 | [连写字母](units/terms/lian-xie-zi-mu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-223 | [公共标志](units/terms/gong-gong-biao-zhi.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-224 | [徽章](units/terms/hui-zhang.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-225 | [纹章](units/terms/wen-zhang.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-226 | [印章](units/terms/yin-zhang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-227 | [公司公章](units/terms/gong-si-gong-zhang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-228 | [红色狮子客栈标名](units/terms/the-red-lion.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-229 | [绿色的龙客栈标名](units/terms/the-green-dragon.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-230 | [国王的力量客栈标名](units/terms/the-king-s-arms.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-231 | [北非](units/places/bei-fei.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-232 | [印度](units/places/yin-du.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-233 | [穆罕默德](units/persons/muhammad.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-234 | [古兰经](units/publications/gu-lan-jing.md) | 复核短引坐标与多条提及的角色；缺字段 authors、published_date、identifier |
| cand-entity-ch04-235 | [阿拉伯语](units/terms/a-la-bo-yu.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-236 | [阿拉姆语字母表](units/terms/a-la-mu-yu-zi-mu-biao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-237 | [叙利亚](units/places/xu-li-ya.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-238 | [哈里发](units/terms/caliph.md) | 复核短引坐标与多条提及的角色；缺字段 domain |
| cand-entity-ch04-239 | [阿卜杜勒·麦利克](units/persons/abd-al-malik.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-240 | [阿卜杜勒·麦利克改革币面](units/events/a-bo-du-lei-mai-li-ke-gai-ge-bi-mian.md) | 仅一处文字定位，补独立要点；缺字段 date、location |
| cand-entity-ch04-241 | [瓷砖](units/terms/ci-zhuan.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-242 | [金属器皿](units/terms/jin-shu-qi-min.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-243 | [玻璃器皿](units/terms/bo-li-qi-min.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-244 | [羊皮纸](units/terms/yang-pi-zhi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-245 | [纸张](units/terms/zhi-zhang.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-246 | [造纸](units/procedures/zao-zhi.md) | 复核短引坐标与多条提及的角色；缺字段 purpose、steps、inputs |
| cand-entity-ch04-247 | [阿拉伯书法](units/terms/a-la-bo-shu-fa.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-248 | [库法体](units/terms/kufic.md) | 复核短引坐标与多条提及的角色；缺字段 domain |
| cand-entity-ch04-249 | [库法](units/places/ku-fa.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-250 | [伊拉克](units/places/yi-la-ke.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-251 | [伊本·穆格莱](units/persons/ibn-muqlah.md) | 复核短引坐标与多条提及的角色；缺字段 affiliations、active_period |
| cand-entity-ch04-252 | [六种笔法](units/terms/al-aqlam-al-sitta.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-253 | [比例书写格式](units/procedures/al-khatt-al-mansub.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-254 | [伊本·巴瓦卜](units/persons/ibn-al-bawwab.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-255 | [学者体](units/terms/muhaqqaq.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-256 | [雷哈尼体](units/terms/rayhan.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-257 | [雅古特·穆斯泰阿绥米](units/persons/yaqut-al-mustasimi.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-258 | [盖兰](units/terms/qalam.md) | 仅一处文字定位，补独立要点 |
| cand-entity-ch04-259 | [本特·艾巴瑞](units/persons/ben-te-ai-ba-rui.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-260 | [犹太教](units/terms/you-tai-jiao.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-261 | [马木路克风格](units/terms/ma-mu-lu-ke-feng-ge.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-262 | [艾布·伯克尔](units/persons/sandal.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-263 | [呼罗珊](units/places/khurasan.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-264 | [伊朗](units/places/yi-lang.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-265 | [赫拉特](units/places/he-la-te.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-266 | [赫拉特学院](units/institutions/he-la-te-xue-yuan.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-267 | [袖珍画](units/terms/xiu-zhen-hua.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-268 | [卡马尔·博扎德](units/persons/kamal-ud-din.md) | 复核短引坐标与多条提及的角色；缺字段 affiliations、active_period |
| cand-entity-ch04-269 | [建筑铭文设计](units/procedures/jian-zhu-ming-wen-she-ji.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-270 | [清真寺灯具](units/terms/qing-zhen-si-deng-ju.md) | 仅一处文字定位，补独立要点；缺字段 synonyms |
| cand-entity-ch04-271 | [铜笔盒](units/terms/tong-bi-he.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-272 | [木质墓门](units/terms/mu-zhi-mu-men.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-273 | [钢剑刃](units/terms/gang-jian-ren.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-274 | [青铜](units/terms/qing-tong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-275 | [黄铜](units/terms/huang-tong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-276 | [平底锅](units/terms/ping-di-guo.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-277 | [大口水壶](units/terms/da-kou-shui-hu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-278 | [化妆盒](units/terms/hua-zhuang-he.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-279 | [金属镶嵌](units/procedures/jin-shu-xiang-qian.md) | 复核短引坐标与多条提及的角色；缺字段 steps、outputs |
| cand-entity-ch04-280 | [沙兹金属笔盒](units/works/sha-zi-jin-shu-bi-he.md) | 复核短引坐标与多条提及的角色 |
| cand-entity-ch04-281 | [波斯](units/places/bo-si.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-282 | [阿富汗](units/places/a-fu-han.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-283 | [沙兹](units/persons/shazi.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-284 | [塞尔柱王朝](units/institutions/seljuk.md) | 复核短引坐标与多条提及的角色；缺字段 org_type、founded、location |
| cand-entity-ch04-285 | [诺曼·鲁宾](units/persons/norman-a-rubin.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-286 | [金属器皿铸造](units/procedures/jin-shu-qi-min-zhu-zao.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs |
| cand-entity-ch04-287 | [熔炉](units/terms/rong-lu.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-288 | [宽底瓶](units/terms/kuan-di-ping.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-289 | [阿拔斯王朝](units/institutions/the-abassid-dynasty.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-290 | [光瓷](units/terms/guang-ci.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-291 | [铭文器](units/terms/epigraphic-ware.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-292 | [巴勒斯坦](units/places/ba-lei-si-tan.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-293 | [安纳托利亚](units/places/an-na-tuo-li-ya.md) | 复核短引坐标与多条提及的角色；缺字段 place_type、region |
| cand-entity-ch04-294 | [彩釉](units/terms/cai-you.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-295 | [碱釉](units/terms/jian-you.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-296 | [香炉](units/terms/xiang-lu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-297 | [蜡烛台](units/terms/la-zhu-tai.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-298 | [雕刻纹饰](units/procedures/diao-ke-wen-shi.md) | 仅一处文字定位，补独立要点；缺字段 steps、inputs、outputs |
| cand-entity-ch04-299 | [廓形陶器](units/terms/kuo-xing-tao-qi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-300 | [摩尔人统治下的西班牙](units/places/moorish-spain.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-301 | [摩尔人](units/institutions/mo-er-ren.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-302 | [摩尔陶器](units/terms/mo-er-tao-qi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-303 | [阿尔巴雷洛罐](units/terms/albarello.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-304 | [马略卡陶罐](units/terms/majolica.md) | 仅一处文字定位，补独立要点；缺字段 domain |
| cand-entity-ch04-305 | [佛罗伦萨](units/places/florence.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-306 | [法恩扎](units/places/faenza.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-307 | [西西里岛](units/places/xi-xi-li-dao.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-308 | [巴勒莫](units/places/palermo.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-309 | [伊斯兰黄金时代](units/terms/yi-si-lan-huang-jin-shi-dai.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-310 | [十字军东征](units/events/shi-zi-jun-dong-zheng.md) | 仅一处文字定位，补独立要点；缺字段 date、location、participants、outcome |
| cand-entity-ch04-311 | [谷物研磨](units/procedures/gu-wu-yan-mo.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、outputs |
| cand-entity-ch04-312 | [稻谷脱壳](units/procedures/dao-gu-tuo-ke.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、outputs |
| cand-entity-ch04-313 | [水力锯木](units/procedures/shui-li-ju-mu.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、outputs |
| cand-entity-ch04-314 | [水力制浆](units/procedures/shui-li-zhi-jiang.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs |
| cand-entity-ch04-315 | [水力碎矿](units/procedures/shui-li-sui-kuang.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、outputs |
| cand-entity-ch04-316 | [巴努·穆萨兄弟](units/institutions/ba-nu-mu-sa-xiong-di.md) | 复核短引坐标与多条提及的角色；缺字段 org_type、founded、location |
| cand-entity-ch04-317 | [贾法尔·穆罕默德·伊本·穆萨伊本·夏奇拉](units/persons/jia-fa-er-mu-han-mo-de-yi-ben-mu-sa-yi-ben-xia-qi-la.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-318 | [艾哈迈德·伊本·穆萨伊本·夏奇拉](units/persons/ai-ha-mai-de-yi-ben-mu-sa-yi-ben-xia-qi-la.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-319 | [奥哈桑·伊本·穆萨伊本·夏奇拉](units/persons/ao-ha-sang-yi-ben-mu-sa-yi-ben-xia-qi-la.md) | 复核短引坐标与多条提及的角色；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-320 | [巴格达](units/places/ba-ge-da.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-321 | [精巧装置之书](units/publications/jing-qiao-zhuang-zhi-zhi-shu.md) | 复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-322 | [希腊](units/places/xi-la.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-323 | [亚历山大希罗](units/persons/ya-li-shan-da-xi-luo.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-324 | [自动控制](units/terms/zi-dong-kong-zhi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-325 | [控制工程](units/terms/kong-zhi-gong-cheng.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-326 | [空气静力学](units/terms/kong-qi-jing-li-xue.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-327 | [液体静力压](units/terms/ye-ti-jing-li-ya.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-328 | [锥形阀](units/terms/zhui-xing-fa.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-329 | [唐纳德·劳特利奇·希尔](units/persons/tang-na-de-lao-te-li-qi-xi-er.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-330 | [故障保险系统](units/terms/gu-zhang-bao-xian-xi-tong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-331 | [自动喷水器](units/terms/zi-dong-pen-shui-qi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-332 | [风力喷泉构想](units/works/feng-li-pen-quan-gou-xiang.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-333 | [水力风琴](units/works/shui-li-feng-qin.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-334 | [自动长笛](units/works/zi-dong-zhang-di.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-335 | [托捞网](units/terms/tuo-lao-wang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-336 | [精巧机械装置知识](units/publications/jing-qiao-ji-xie-zhuang-zhi-zhi-shi.md) | 复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-337 | [艾尔·加扎利](units/persons/al-jazari.md) | 复核短引坐标与多条提及的角色；缺字段 affiliations、active_period |
| cand-entity-ch04-338 | [阿尔图格王朝](units/institutions/a-er-tu-ge-wang-chao.md) | 仅一处文字定位，补独立要点；缺字段 org_type、founded、location |
| cand-entity-ch04-339 | [阿基米德](units/persons/a-ji-mi-de.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-340 | [水钟](units/terms/shui-zhong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-341 | [蜡烛钟](units/terms/la-zhu-zhong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-342 | [饮水器](units/terms/yin-shui-qi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-343 | [提水机器](units/terms/ti-shui-ji-qi.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-344 | [加扎利城堡时钟](units/works/jia-zha-li-cheng-bao-shi-zhong.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-345 | [十二宫](units/terms/shi-er-gong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-346 | [纸模型制作](units/procedures/zhi-mo-xing-zhi-zuo.md) | 仅一处文字定位，补独立要点；缺字段 steps |
| cand-entity-ch04-347 | [自动闸门](units/terms/zi-dong-zha-men.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-348 | [马克·E.罗森海姆](units/persons/mark-e-rosheim.md) | 仅一处文字定位，补独立要点；缺字段 roles、affiliations、active_period |
| cand-entity-ch04-349 | [中世纪科技和社会变革](units/publications/zhong-shi-ji-ke-ji-he-she-hui-bian-ge.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-350 | [中世纪机器：中世纪工业革命](units/publications/zhong-shi-ji-ji-qi-zhong-shi-ji-gong-ye-ge-ming.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-351 | [大教堂建设者](units/publications/da-jiao-tang-jian-she-zhe.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-352 | [古代和中世纪世界的工业轧机：中世纪欧洲工业革命调查](units/publications/gu-dai-he-zhong-shi-ji-shi-jie-de-gong-ye-ya-ji-zhong-shi-ji-ou-zhou-gong-ye-g-ch04-352.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-353 | [科技和文化（Technology and Culture）](units/publications/technology-and-culture.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 authors、published_date、identifier |
| cand-entity-ch04-354 | [家具简史](units/publications/jia-ju-jian-shi.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-355 | [工程社会史](units/publications/gong-cheng-she-hui-shi.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-356 | [中世纪城市](units/publications/zhong-shi-ji-cheng-shi.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-357 | [中世纪欧洲经济社会史](units/publications/zhong-shi-ji-ou-zhou-jing-ji-she-hui-shi.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-358 | [History of Science and Technology in Islam](units/publications/history-of-science-and-technology-in-islam.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 authors、published_date、identifier |
| cand-entity-ch04-359 | [伊斯兰金工](units/publications/yi-si-lan-jin-gong.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-360 | [玛丽琳·斯托克斯塔德](units/persons/ma-li-lin-si-tuo-ke-si-ta-de.md) | 复核短引坐标与多条提及的角色；缺字段 affiliations、active_period |
| cand-entity-ch04-361 | [艺术史（斯托克斯塔德）](units/publications/yi-shu-shi-si-tuo-ke-si-ta-de.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-362 | [菲利普·梅格斯](units/persons/philip-meggs.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-363 | [平面设计史](units/publications/ping-mian-she-ji-shi.md) | 仅书目导航，未阅读原著；仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-364 | [安德鲁·韦尔奇](units/persons/andrew-welch.md) | 复核短引坐标与多条提及的角色；缺字段 affiliations、active_period |
| cand-entity-ch04-365 | [穆斯林世界的书法艺术](units/publications/mu-si-lin-shi-jie-de-shu-fa-yi-shu.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-366 | [Cambridge（MA）](units/places/ma.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-367 | [MIT Press](units/institutions/mit-press.md) | 复核短引坐标与多条提及的角色；缺字段 founded、location |
| cand-entity-ch04-368 | [R. J. Forbes](units/persons/r-j-forbes.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-369 | [Man the Maker: A History of Technology and Engineering](units/publications/man-the-maker-a-history-of-technology-and-engineering.md) | 仅书目导航，未阅读原著；仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-370 | [纽约](units/places/niu-yue.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-371 | [Abelard–Schuman](units/institutions/abelard-schuman.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-372 | [Grove Press](units/institutions/grove-press.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-373 | [Aldershot](units/places/aldershot.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-374 | [Wildwood House](units/institutions/wildwood-house.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-375 | [Daniel R. Headrick](units/persons/daniel-r-headrick.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-376 | [Technology: A World History](units/publications/technology-a-world-history.md) | 仅书目导航，未阅读原著；仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-377 | [牛津](units/places/niu-jin.md) | 复核短引坐标与多条提及的角色；缺字段 region |
| cand-entity-ch04-378 | [Oxford University Press](units/institutions/oxford-university-press.md) | 复核短引坐标与多条提及的角色；缺字段 founded、location |
| cand-entity-ch04-379 | [杭间](units/persons/hang-jian.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-380 | [郭秋惠](units/persons/guo-qiu-hui.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-381 | [Zhu Youruo](units/persons/zhu-youruo.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-382 | [Song Peiming](units/persons/song-peiming.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-383 | [Chinese Arts & Crafts: History, Techniques and Forms](units/publications/chinese-arts-crafts-history-techniques-and-forms.md) | 仅书目导航，未阅读原著；仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-384 | [北京](units/places/bei-jing.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-385 | [China Intercontinental Press](units/institutions/china-intercontinental-press.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-386 | [多伦多](units/places/duo-lun-duo.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-387 | [Arnold Pacey](units/persons/arnold-pacey.md) | 仅一处文字定位，补独立要点；缺字段 affiliations、active_period |
| cand-entity-ch04-388 | [Technology in World Civilization](units/publications/technology-in-world-civilization.md) | 仅书目导航，未阅读原著；复核短引坐标与多条提及的角色；缺字段 published_date、identifier |
| cand-entity-ch04-389 | [The Maze of Ingenuity: Ideas and Idealism in the Development of Technology](units/publications/the-maze-of-ingenuity-ideas-and-idealism-in-the-development-of-technology.md) | 仅书目导航，未阅读原著；仅一处文字定位，补独立要点；缺字段 published_date、identifier |
| cand-entity-ch04-390 | [Harcourt, Brace](units/institutions/harcourt-brace.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-391 | [Princeton（NJ）](units/places/nj.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-392 | [Princeton University Press](units/institutions/princeton-university-press.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-393 | [Harry N. Abrams](units/institutions/harry-n-abrams.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-394 | [Austin（TX）](units/places/tx.md) | 仅一处文字定位，补独立要点；缺字段 region |
| cand-entity-ch04-395 | [University of Texas Press](units/institutions/university-of-texas-press.md) | 仅一处文字定位，补独立要点；缺字段 founded、location |
| cand-entity-ch04-396 | [北欧](units/places/bei-ou.md) | 仅一处文字定位，补独立要点；缺字段 place_type、region |
| cand-entity-ch04-397 | [桅杆](units/terms/wei-gan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-398 | [手工具制造](units/procedures/shou-gong-ju-zhi-zao.md) | 仅一处文字定位，补独立要点；缺字段 purpose、steps、inputs |
| cand-entity-ch04-399 | [铁制刀刃](units/terms/tie-zhi-dao-ren.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-400 | [刺绣制品](units/terms/ci-xiu-zhi-pin.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-401 | [行会工坊](units/terms/xing-hui-gong-fang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-402 | [亚麻](units/terms/ya-ma.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-403 | [羊毛](units/terms/yang-mao.md) | 复核短引坐标与多条提及的角色；缺字段 synonyms |
| cand-entity-ch04-404 | [木质板凳](units/terms/mu-zhi-ban-deng.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-405 | [橡木](units/terms/xiang-mu.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-406 | [柜锁](units/terms/gui-suo.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-407 | [金箔](units/terms/jin-bo.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-409 | [弹弓](units/terms/dan-gong.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-410 | [重型投石机](units/terms/zhong-xing-tou-shi-ji.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-411 | [维拉尔永动机图样](units/works/wei-la-er-yong-dong-ji-tu-yang.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-412 | [绘画](units/terms/hui-hua.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-413 | [宗教地毯（伊斯兰）](units/terms/zong-jiao-de-tan-yi-si-lan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-414 | [月相](units/terms/yue-xiang.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-415 | [非具象装饰](units/terms/fei-ju-xiang-zhuang-shi.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-416 | [建筑碑文](units/terms/jian-zhu-bei-wen.md) | 复核短引坐标与多条提及的角色；缺字段 domain、synonyms |
| cand-entity-ch04-417 | [伊斯兰艺术黄金时代](units/terms/yi-si-lan-yi-shu-huang-jin-shi-dai.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-418 | [机械奏乐](units/terms/ji-xie-zou-le.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-419 | [巴努·穆萨冷热分流出水装置](units/works/ba-nu-mu-sa-leng-re-fen-liu-chu-shui-zhuang-zhi.md) | 仅一处文字定位，补独立要点；缺字段 medium、date |
| cand-entity-ch04-420 | [水罐](units/terms/shui-guan.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-421 | [水盆](units/terms/shui-pen.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
| cand-entity-ch04-422 | [凸轮轴](units/terms/tu-lun-zhou.md) | 仅一处文字定位，补独立要点；缺字段 domain、synonyms |
