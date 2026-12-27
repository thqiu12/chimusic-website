"""页面内容。每个函数接收 L（按当前语言取文案）和 u（生成站内链接），返回 HTML。

文案里的数字和事实来源见 docs/design.md，改动前先核对来源。
"""

from stories import GUIDES, STORIES

# (中文名, 日文名, 累计 2021—2026, 2025 年度)
SCHOOLS_TOTAL = [
    ("昭和音乐大学", "昭和音楽大学", 100),
    ("洗足学园音乐大学", "洗足学園音楽大学", 97),
    ("武藏野音乐大学", "武蔵野音楽大学", 62),
    ("东京音乐大学", "東京音楽大学", 26),
    ("桐朋学园大学", "桐朋学園大学", 17),
    ("东京艺术大学", "東京藝術大学", 4),
]
# 2026 年度（2026 年 4 月入学）。来源：知日塾官网《知日塾 2026 年度合格榜》（www.chinichi.com/news/2026-results/，2026-11-28），
# 原始出处是知日音乐钉盘上的定稿合格榜。官网只公布了下面四所的数字，其余并入「其他院校」。合计 110。
SCHOOLS_2026 = [
    ("洗足学园音乐大学", "洗足学園音楽大学", 33),
    ("昭和音乐大学", "昭和音楽大学", 32),
    ("武藏野音乐大学", "武蔵野音楽大学", 19),
    ("东京艺术大学（大学院）", "東京藝術大学（大学院）", 1),
    ("其他院校", "その他", 25),
]
MAJORS_2026 = [
    ("音乐制作", "音楽制作", 31),
    ("作曲", "作曲", 16),
    ("流行和爵士演奏", "ポップス・ジャズ演奏", 16),
    ("艺术管理", "アートマネジメント", 12),
    ("钢琴", "ピアノ", 9),
    ("其他方向", "その他", 26),
]
assert sum(n for *_, n in SCHOOLS_2026) == 110 and sum(n for *_, n in MAJORS_2026) == 110
# 2025 年度合计一百零八份。折页和当年宣发多算了一份东京音乐大学（定稿合格榜有注明），2026-11-30 用户确认统一用定稿的数。
SCHOOLS_2025 = [
    ("昭和音乐大学", "昭和音楽大学", 30),
    ("洗足学园音乐大学", "洗足学園音楽大学", 28),
    ("武藏野音乐大学", "武蔵野音楽大学", 14),
    ("东京音乐大学", "東京音楽大学", 9),
    ("桐朋学园大学", "桐朋学園大学", 6),
    ("国立音乐大学", "国立音楽大学", 3),
    ("尚美学园大学", "尚美学園大学", 3),
    ("名古屋音乐大学", "名古屋音楽大学", 3),
    ("东京艺术大学", "東京藝術大学", 1),
    ("庆应义塾大学 SFC", "慶應義塾大学 SFC", 1),
    ("日本大学艺术学部", "日本大学芸術学部", 1),
    ("爱丁堡大学", "エディンバラ大学", 1),
    ("其他院校", "その他", 8),
]
# 2025 年度合格专业占比（%）
MAJORS = [
    ("制作<br>作曲", "制作<br>作曲", 50),
    ("爵士<br>流行", "ジャズ<br>ポップス", 13),
    ("钢琴", "ピアノ", 9),
    ("艺术<br>管理", "アート<br>マネジメント", 8),
    ("音乐<br>教育", "音楽<br>教育", 6),
    ("声乐", "声楽", 4),
    ("音乐剧", "ミュージ<br>カル", 4),
    ("其他", "その他", 4),
    ("打击乐", "打楽器", 2),
]
LINEUP = [
    ("音乐人经验谈 VOL.1", "ミュージシャン・トーク VOL.1", "Nika：J-POP 偶像歌曲怎么写", "Nika：J-POPアイドル曲の作り方",
     "制作人，从业 10 年 · 偶像歌曲与游戏歌曲拆解", "プロデューサー（キャリア10年）・アイドル曲とゲーム楽曲の分析"),
    ("音乐人经验谈 VOL.2", "ミュージシャン・トーク VOL.2", "中村月子：想做 Producer？", "中村月子：プロデューサーになるには",
     "Producer、音乐人 · 高田马场校区 1F", "プロデューサー／ミュージシャン・高田馬場校 1F"),
    ("就业说明会", "キャリア説明会", "Maki Liu × Devout Wang：音乐市场要什么人", "Maki Liu × Devout Wang：音楽業界が求める人材",
     "娱乐、音乐、影视、广告行业的人才需求", "エンタメ・音楽・映像・広告業界の採用ニーズ"),
    ("前辈讲习会", "先輩セミナー", "考上洗足 Media Art，我做对了什么", "洗足メディアアート合格体験",
     "合格塾生分享备考过程", "合格した塾生による受験体験の共有"),
    ("报考说明会", "入試説明会", "音乐大学来校说明会", "音楽大学による入試説明会",
     "东京音乐大学、洗足学园音乐大学、东邦音乐大学、尚美学园大学等", "東京音楽大学、洗足学園音楽大学、東邦音楽大学、尚美学園大学など"),
    ("前辈分享周", "先輩ウィーク", "已合格的前辈讲各校面试", "合格した先輩が語る各大学の面接",
     "桐朋、东京音大、洗足、武藏野、昭和、国立 · 线上线下同步", "桐朋・東京音大・洗足・武蔵野・昭和・国立／オンライン・対面同時開催"),
    ("就业课程", "キャリア講座", "Wwise：面向游戏音频岗位", "Wwise：ゲームオーディオ職に向けて",
     "从零做出自己的项目 Demo，准备 Wwise 认证考试", "ゼロから自分のプロジェクトデモを制作し、Wwise認定試験に備えます"),
    ("大师课", "マスタークラス", "音大老师面对面", "音大教員による個人レッスン",
     "洗足、昭和、武藏野等音乐大学的老师一对一", "洗足・昭和・武蔵野など音楽大学の教員が1対1で指導"),
]
# 师资（来源：知日音乐折页）。(专业中文, 专业日文, 姓名中文, 姓名日文, 所属中文, 所属日文)
TEACHERS = [
    ("作曲", "作曲", "夏田 昌和", "夏田 昌和", "原国立音乐大学", "元 国立音楽大学"),
    ("作曲", "作曲", "川岛 素晴", "川島 素晴", "原国立音乐大学 · 东京音乐大学", "元 国立音楽大学・東京音楽大学"),
    ("作曲", "作曲", "野崎 勇喜夫", "野崎 勇喜夫", "武藏野音乐大学", "武蔵野音楽大学"),
    ("作曲 · 音乐制作", "作曲・音楽制作", "梅北 直昭", "梅北 直昭", "昭和音乐大学", "昭和音楽大学"),
    ("音乐制作", "音楽制作", "佐藤 ひろのすけ", "佐藤 ひろのすけ", "洗足学园音乐大学", "洗足学園音楽大学"),
    ("音乐制作 · 爵士萨克斯", "音楽制作・ジャズサックス", "斎藤 尚久", "斎藤 尚久", "昭和音乐大学", "昭和音楽大学"),
    ("音乐制作", "音楽制作", "中野 正男", "中野 正男", "音乐制作人", "音楽プロデューサー"),
    ("音乐制作", "音楽制作", "大野 元毅", "大野 元毅", "原 TFBOYS 制作人", "元 TFBOYS プロデューサー"),
    ("音乐制作", "音楽制作", "中村 月子", "中村 月子", "原东方神起制作人", "元 東方神起 プロデューサー"),
    ("爵士萨克斯", "ジャズサックス", "多田 誠司", "多田 誠司", "洗足学园音乐大学", "洗足学園音楽大学"),
    ("爵士吉他", "ジャズギター", "布川 俊樹", "布川 俊樹", "洗足学园音乐大学", "洗足学園音楽大学"),
    ("爵士钢琴", "ジャズピアノ", "成田 佑一", "成田 佑一", "爵士钢琴家", "ジャズピアニスト"),
    ("流行演唱", "ポップスボーカル", "DAISUKE", "DAISUKE", "昭和音乐大学", "昭和音楽大学"),
    ("声乐", "声楽", "铃木 とも惠", "鈴木 とも惠", "昭和音乐大学", "昭和音楽大学"),
    ("声乐", "声楽", "的场 辰郎", "的場 辰郎", "昭和音乐大学", "昭和音楽大学"),
    ("打击乐", "打楽器", "三村 奈々恵", "三村 奈々恵", "昭和音乐大学", "昭和音楽大学"),
    ("钢琴", "ピアノ", "深川 美奈", "深川 美奈", "昭和音乐大学 · 桐朋学园大学", "昭和音楽大学・桐朋学園大学"),
    ("声优", "声優", "野边 健太", "野辺 健太", "职业声优", "プロ声優"),
    ("艺术管理", "アートマネジメント", "酒井 健太郎", "酒井 健太郎", "昭和音乐大学", "昭和音楽大学"),
    ("客座教授", "客員教授", "莱 孝之", "莱 孝之", "原国立音乐大学 · 桐朋学园大学", "元 国立音楽大学・桐朋学園大学"),
]
# 前两位（海日娜、王老师）是负责人，在师资页下方有带照片的单独介绍，列表里只放后四位。
# 知日音乐自己的老师（来源：知日塾官网 www.chinichi.com/teachers/ 的音乐组，照片同源；姓名沿用那边「姓 + 老师」的写法，
# 海日娜在本站已用全名）。(方向中, 方向日, 姓名中, 姓名日, 学历中, 学历日, 照片)
STAFF = [
    ("作曲 · 音乐制作", "作曲・音楽制作", "海日娜", "海日娜", "桐朋学园大学 作曲专攻 博士 · 音乐教研组组长", "桐朋学園大学 作曲専攻 博士・音楽教務責任者", "s-hai.webp"),
    ("艺术管理", "アートマネジメント", "王老师", "王先生", "昭和音乐大学 艺术管理 修士 · 知日音乐项目负责人", "昭和音楽大学 アートマネジメント 修士・知日音楽 責任者", "s-wang.webp"),
    ("音乐音响设计", "音楽・音響デザイン", "李老师", "李先生", "东京艺术大学 修士", "東京藝術大学 修士", "s-li.webp"),
    ("电子音乐制作", "電子音楽制作", "刘老师", "劉先生", "东京艺术大学 修士", "東京藝術大学 修士", "s-liu.webp"),
    ("爵士", "ジャズ", "田嶋老师", "田嶋先生", "昭和音乐大学 爵士专攻 学士", "昭和音楽大学 ジャズ専攻 学士", "s-tajima.webp"),
    ("爵士", "ジャズ", "崔老师", "崔先生", "昭和音乐大学 爵士专攻 学士", "昭和音楽大学 ジャズ専攻 学士", "s-cui.webp"),
]
# 老师头像（来源：知日音乐折页第 4 页，按折页上的姓名对应）。没有的显示姓氏首字。
TEACHER_PHOTOS = {
    "夏田 昌和": "t-natsuda.webp", "野崎 勇喜夫": "t-nozaki.webp", "梅北 直昭": "t-umekita.webp",
    "佐藤 ひろのすけ": "t-sato.webp", "斎藤 尚久": "t-saito.webp", "中野 正男": "t-nakano.webp",
    "多田 誠司": "t-tada.webp", "布川 俊樹": "t-fukawa.webp", "成田 佑一": "t-narita.webp",
    "DAISUKE": "t-daisuke.webp", "铃木 とも惠": "t-suzuki.webp", "的场 辰郎": "t-matoba.webp",
    "酒井 健太郎": "t-sakai.webp", "三村 奈々恵": "t-mimura.webp",
    "川岛 素晴": "t-kawashima.webp", "莱 孝之": "t-rai.webp", "大野 元毅": "t-ono.webp",
    "中村 月子": "t-nakamura.webp", "野边 健太": "t-nobe.webp", "深川 美奈": "t-fukagawa.webp",
}
# 原图上有摄影师署名的，署名写进图片的 title
TEACHER_PHOTO_CREDIT = {"三村 奈々恵": "© Yoshinori Kurosawa"}
GEAR = ["Behringer X32 COMPACT / X32P", "Behringer S16 / S32", "Genelec 8020DPM", "YAMAHA PX3", "YAMAHA MG10XUF",
        "RME UCX", "Austrian Audio OC16", "Audio-Technica AT4050", "SONY CD900ST", "YAMAHA C3A"]
VOICES = [
    ("中职学历零基础转音乐，5 个月拿下 offer。第一次来日本很紧张，连生活租房老师都帮我搞定。",
     "専門学校卒・未経験から音楽へ。5か月で合格できました。初めての日本で不安でしたが、住まい探しまで先生が助けてくれました。",
     "李同学 · 昭和音乐大学 音乐疗法 学部", "李さん・昭和音楽大学 音楽療法（学部）"),
    ("日语 N5 起步。OC 见教授加上作品集指导，让我成了这届大学院唯一的中国合格者。",
     "日本語はN5からのスタート。オープンキャンパスでの教授面談と作品集指導のおかげで、今年度の大学院で唯一の中国人合格者になれました。",
     "崔同学 · 洗足学园音乐大学 音乐音响设计 大学院", "崔さん・洗足学園音楽大学 音楽・音響デザイン（大学院）"),
    ("日本考的视唱练耳和国内那套不太一样，还好赴日前就报了知日，少走很多弯路。",
     "日本のソルフェージュ試験は中国とは違います。来日前から知日で準備していたので、遠回りせずに済みました。",
     "白同学 · 东京音乐大学 媒体音乐 学部", "白さん・東京音楽大学 ミュージック・メディア（学部）"),
    # 下面三条来自小红书官方号 2026-11-11 发布的合格塾生感谢信截图，原帖没有写姓名和院校，这里也不写。
    ("日语、乐典、和声，包括专业课，完全都是从零开始。从什么都不会的小白到今天拿到结果，真的超级激动。",
     "日本語も楽典も和声も、専門科目も、すべてゼロからのスタートでした。何もできなかった自分が今日この結果を手にできて、本当にうれしいです。",
     "2026 年合格塾生", "2026年の合格者"),
    ("这次备考让我深刻体会到，准备日本音乐大学的考试，真的不能只靠自己摸索。找到专业、靠谱的私塾和认真负责的老师，可以少走很多弯路，整个备考过程也安心不少。",
     "今回の受験で、日本の音楽大学の入試は自分ひとりの手探りでは難しいと実感しました。専門性があり信頼できる塾と、責任を持って教えてくれる先生に出会えたことで、遠回りをせず、安心して準備を進められました。",
     "2026 年合格塾生", "2026年の合格者"),
    ("不止专业课，老师专门开了面试指导和出愿流程课，从材料整理、步骤填报到细节核对，一步一步手把手带着我完成。",
     "専門のレッスンだけでなく、面接指導や出願手続きの授業もありました。書類の整理から入力の手順、細かな確認まで、一つひとつ丁寧に付き添ってもらいました。",
     "2026 年合格塾生", "2026年の合格者"),
]

# 2024 年度合格院校。来源：公众号和小红书官方号《83枚！合格率95%！知日音乐2024年度合格实绩》（统计截止 2024-03-26，为主要院校，合计不等于 83）。
SCHOOLS_2024 = [
    ("昭和音乐大学", "昭和音楽大学", 30),
    ("洗足学园音乐大学", "洗足学園音楽大学", 22),
    ("武藏野音乐大学", "武蔵野音楽大学", 15),
    ("东京音乐大学", "東京音楽大学", 4),
    ("东京艺术大学", "東京藝術大学", 2),
    ("桐朋学园大学", "桐朋学園大学", 1),
    ("名古屋艺术大学", "名古屋芸術大学", 1),
]


def _sh(L, en, zh, ja, more=""):
    return f'<div class="sh"><h2><span class="d" lang="en">{en}</span>{L(zh, ja)}</h2>{more}</div>'


def stats(L):
    return f'''<ul class="stats">
<li><b>341</b><span>{L("累计合格人次，2021—2026 年", "累計合格数（2021〜2026年・延べ）")}</span></li>
<li><b class="c-teal">110</b><span>{L("2026 年度合格通知", "2026年度の合格数")}</span></li>
<li><b class="c-or">95%</b><span>{L("2024、2025 年度合格率", "2024・2025年度の合格率")}</span></li>
<li><b>50%</b><span>{L("合格者里音乐制作 / 作曲的占比", "合格者に占める音楽制作・作曲の割合")}</span></li>
</ul>'''


def timeline(L):
    def trk(no, zh, ja, clips):
        return f'<div class="trk"><span class="n"><i>{no}</i>{L(zh, ja)}</span>{clips}</div>'
    def clip(start, span, cls, zh, ja):
        return f'<span class="clip {cls}" style="grid-column:{start}/span {span}">{L(zh, ja)}</span>'
    rows = "".join([
        trk("01", "音乐日语", "音楽日本語", clip(2, 10, "", "JLPT · EJU 留考日语 · 口语", "JLPT・EJU日本語・会話")),
        trk("02", "专业课", "専門レッスン", clip(2, 2, "gy", "能力评估", "実力診断") + clip(4, 9, "or", "DAW · 作编曲 · 音色设计 · 演奏", "DAW・作編曲・音色デザイン・演奏")),
        trk("03", "理论课", "音楽理論", clip(4, 6, "ye", "乐理 · 视唱练耳 · 和声学 · 音乐史", "楽典・ソルフェージュ・和声・音楽史")),
        trk("04", "作品集", "作品集", clip(7, 5, "wh", "原创作品 · 校内录音 · 研究计划书", "オリジナル作品・校内録音・研究計画書")),
        trk("05", "校内考实训", "入試対策", clip(9, 3, "", "出愿 · 小论文 · 面试", "出願・小論文・面接") + clip(12, 2, "or", "OFFER", "合格")),
    ])
    return f'''<div class="daw" tabindex="0" role="region" aria-label="{L("备考流程时间线", "受験準備のタイムライン")}"><div class="daw-in">
<div class="trk ruler"><span class="n">TRACKS</span><span>{L("入塾 · 评估", "入塾・診断")}</span><span>{L("打基础", "基礎づくり")}</span><span>{L("做作品", "作品制作")}</span><span>{L("出愿 · 校内考", "出願・入試")}</span></div>
{rows}<div class="playhead" aria-hidden="true"></div></div></div>'''


def meters(L):
    li = "".join(f'<li><b>{v}</b><i style="--v:{v}"></i><span>{L(zh, ja)}</span></li>' for zh, ja, v in MAJORS)
    return f'<ul class="meters" aria-label="{L("2025 年度合格专业占比（%）", "2025年度 合格専攻の割合（%）")}">{li}</ul>'


def releases(L, u, skip=None):
    # 每篇经验谈按收录顺序给一个固定的厂牌编号（CHI-001…），跳过当前这篇时编号不变
    # 封面中间放学生本人的照片（经验谈的第一张）
    def pic(s):
        f, az, aj = s["photos"][0]
        rd = s.get("photos_round")
        w, h = (320, 320) if rd else (480, 320)
        return f'<img class="cp{" rd" if rd else ""}" src="{u("static/img/" + f + "-480.webp", raw=True)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{L(az, aj)}">'
    return '<div class="rel">' + "".join(
        f'<a href="{u("stories/" + s["slug"])}"><span class="cv c{(i - 1) % 4 + 1}"><small><span>{L(*s["tag"])}</span><i aria-hidden="true">CHI-{i:03d}</i></small>{pic(s)}<b>{L(*s["title"])}</b></span><span>{L(*s["schools"])}</span></a>'
        for i, s in enumerate(STORIES, 1) if s["slug"] != skip) + "</div>"


SRC = {
    "wechat": ("整理自知日音乐公众号「知日音楽CHIMUSIC」的同名文章。", "知日音楽のWeChat公式アカウント「知日音楽CHIMUSIC」掲載記事をもとに構成しました。"),
    "xhs": ("整理自知日音乐小红书官方号「知日音乐-日本音乐留学」发布的笔记。", "知日音楽の小紅書（RED）公式アカウント掲載の投稿をもとに構成しました。"),
    "both": ("整理自知日音乐公众号和小红书官方号发布的内容。", "知日音楽のWeChat公式アカウントと小紅書（RED）公式アカウントの掲載内容をもとに構成しました。"),
}


# 每篇经验谈底部列的相关指南（按内容挑的：同专业、同类考生、文中讲到的考试环节）
STORY_GUIDES = {
    "tokyo-ondai-music-production": ["music-production-three-directions", "career-changers", "interview"],
    "three-schools-composition": ["schools-by-type", "entrance-exam-subjects", "interview"],
    "senzoku-media-arts": ["new-majors-without-performance-exam", "interview", "application-steps"],
    "tokyo-ondai-composition-master": ["entrance-exam-subjects", "application-steps", "schools-by-type"],
}
assert set(STORY_GUIDES) <= {s["slug"] for s in STORIES} and {g for gs in STORY_GUIDES.values() for g in gs} <= {g["slug"] for g in GUIDES}


def story(L, u, s):
    secs = "".join(
        f'<h2 id="s{i}">{L(*h)}</h2>' + "".join(f"<p>{L(*para)}</p>" for para in paras) for i, (h, paras) in enumerate(s["body"], 1))
    # 要点卡（唱片内页说明的样子）：只有经验谈有
    liner = ""
    if s.get("facts"):
        liner = f'<dl class="liner" aria-label="{L("要点", "ポイント")}">' + "".join(
            f"<div><dt>{L(kz, kj)}</dt><dd>{L(vz, vj)}</dd></div>" for kz, kj, vz, vj in s["facts"]) + "</dl>"
    # 照片：出自公众号原文里学生本人的照片
    photos = ""
    if s.get("photos"):
        rd = s.get("photos_round")
        w, h = (400, 400) if rd else (900, 600)
        photos = (f'<figure class="sph{" rd" if rd else ""} n{len(s["photos"])}">' + "".join(
            f'<img src="{u("static/img/" + f + ".webp", raw=True)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{L(az, aj)}">' for f, az, aj in s["photos"])
            + f'<figcaption>{L("照片出自公众号原文。", "写真はWeChat公式アカウントの記事より。")}</figcaption></figure>')
    # 目录：小节有 4 个以上才放
    toc = ""
    if len(s["body"]) >= 4:
        toc = (f'<nav class="toc" aria-label="{L("本文目录", "目次")}"><p class="k">{L("TRACKLIST｜目录", "TRACKLIST｜目次")}</p><ol>' + "".join(
            f'<li><a href="#s{i}">{L(*h)}</a></li>' for i, (h, _) in enumerate(s["body"], 1)) + "</ol></nav>")
    more_guides = ""
    if s["slug"] in STORY_GUIDES:  # 经验谈内页底部列和这篇有关的指南
        more_guides = f'''<section class="sec bd"><div class="wrap">
{_sh(L, "Guide", "相关的升学指南", "関連する進学ガイド", f'<a class="more" href="{u("guide")}">{L(f"全部 {len(GUIDES)} 篇 →", f"全{len(GUIDES)}本を見る →")}</a>')}
{guide_list(L, u, only=STORY_GUIDES[s["slug"]])}
</div></section>
'''
    if any(g is s for g in GUIDES):  # 指南内页底部先列其他指南：同一主题的排前面，不够 4 篇再用新的补
        more_guides = f'''<section class="sec bd"><div class="wrap">
{_sh(L, "Guide", "其他升学指南", "ほかの進学ガイド", f'<a class="more" href="{u("guide")}">{L(f"全部 {len(GUIDES)} 篇 →", f"全{len(GUIDES)}本を見る →")}</a>')}
{guide_list(L, u, n=4, skip=s["slug"], first=next(ss for *_, ss in GUIDE_TOPICS if s["slug"] in ss))}
</div></section>
'''
        if s["slug"] in GUIDE_PHOTOS:  # 指南配一张自己活动或校区的照片，图注写清楚照片是什么
            f, big, az, aj, cz, cj = GUIDE_PHOTOS[s["slug"]]
            small, w, h = (f + "-600", 1200, 800) if f.startswith("ev-") else (f + "-800", 1280, 853)
            photos = (f'<figure class="sph n1"><img src="{u("static/img/" + f + ".webp", raw=True)}" srcset="{u("static/img/" + small + ".webp", raw=True)} {small.rsplit("-", 1)[1]}w, {u("static/img/" + f + ".webp", raw=True)} {w}w" '
                      f'sizes="(max-width:620px) 100vw, 560px" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{L(az, aj)}">'
                      f'<figcaption>{L(cz, cj)}{" " if big else ""}{f'<a href="{u("sessions")}#report">{L("更多活动现场 →", "イベントの様子をもっと見る →")}</a>' if big else ""}</figcaption></figure>')
    return f'''
<section class="sec"><div class="wrap"><article class="story">
<p class="meta"><span>{L(*s["tag"])}</span><span>{L(*s["schools"])}</span><time datetime="{s["date"]}">{s["date"]}</time></p>
{liner}{photos}{toc}{secs}
<p class="src">{L(*SRC[s.get("from", "wechat")])}</p>
</article></div></section>
{more_guides}<section class="sec bd"><div class="wrap">
{_sh(L, "More", "合格经验谈", "合格体験記", f'<a class="more" href="{u("stories")}">{L("全部 →", "すべて見る →")}</a>')}
{releases(L, u, skip=s["slug"])}
</div></section>'''


# 指南的主题分组（列表页用）。每篇都要归到一组。
GUIDE_TOPICS = [
    ("Majors", "选专业", "専攻を選ぶ", ["music-production-three-directions", "jazz-majors", "music-education", "music-therapy", "arts-management",
                                    "new-majors-without-performance-exam", "career-changers", "music-majors-in-japan"]),
    ("Exam", "选校和考试", "大学選びと入試", ["schools-by-type", "entrance-exam-subjects", "application-steps", "interview"]),
    ("Tokyo", "在东京", "東京での生活", ["tokyo-music-map"]),
]
assert sorted(s for *_, ss in GUIDE_TOPICS for s in ss) == sorted(g["slug"] for g in GUIDES)


# 指南内页的配图：自己活动或校区的照片（都已在「现场与师资」「录音棚与校区」页用过）。
# (文件名, 是否活动照片, 图片说明 中/日, 图注 中/日)。没有合适照片的指南不配，不用无关的图凑。
GUIDE_PHOTOS = {
    "interview": ("ev-senzoku-1", True, "洗足学园音乐大学的老师在面试指导讲座上讲解", "面接指導講座で話す洗足学園音楽大学の教員",
                  "2026 年 10 月，洗足学园音乐大学的老师到知日音乐做面试指导讲座。", "2026年10月、洗足学園音楽大学の教員を招いた面接指導講座。"),
    "application-steps": ("ev-docs-1", True, "学生在教室里听出愿材料讲座", "教室で出願書類の講座を受ける受講生",
                          "2026 年 8 月，高田马场校区的出愿材料系列讲座。", "2026年8月、高田馬場校での出願書類対策講座。"),
    "music-production-three-directions": ("ev-ocsenzoku-1", True, "洗足学园音乐大学的录音棚控制室：大型调音台和监听音箱", "洗足学園音楽大学のスタジオのコントロールルーム。大型ミキシングコンソールとモニタースピーカー",
                                          "2026 年 8 月，老师带学生参加洗足学园音乐大学的开放校园时参观的录音棚。", "2026年8月、講師の引率で参加した洗足学園音楽大学のオープンキャンパスで見学したスタジオ。"),
    "new-majors-without-performance-exam": ("ev-ocsenzoku-2", True, "音响体验用的电脑屏幕和音频设备", "音響体験で使われたパソコン画面とオーディオ機材",
                                            "2026 年 8 月，洗足学园音乐大学开放校园的音响体验。", "2026年8月、洗足学園音楽大学オープンキャンパスの音響体験。"),
    "schools-by-type": ("ev-ocshowa-2", True, "学生在教室里听昭和音乐大学的学校说明会", "教室で昭和音楽大学の大学説明会を聞く受講生",
                        "2026 年 7 月，老师带学生参加昭和音乐大学开放校园的学校说明会。", "2026年7月、講師の引率で参加した昭和音楽大学オープンキャンパスの大学説明会。"),
    "music-majors-in-japan": ("ev-ocmusashino-1", True, "武藏野音乐大学的校名牌", "武蔵野音楽大学の校名プレート",
                              "2026 年 9 月，老师带学生参加武藏野音乐大学的开放校园。", "2026年9月、講師の引率で参加した武蔵野音楽大学のオープンキャンパス。"),
    "jazz-majors": ("ev-live-1", True, "live house 舞台上吹萨克斯的演奏者", "ライブハウスのステージでサックスを吹く奏者",
                    "2024 年 5 月，东京 live house 的乐队演出。", "2024年5月、東京のライブハウスでのバンドライブ。"),
    "entrance-exam-subjects": ("piano", False, "学生在 YAMAHA 钢琴上练习", "YAMAHAのピアノで練習する受講生",
                               "高田马场校区的琴房。", "高田馬場校の練習室。"),
    "tokyo-music-map": ("vinyl", False, "校区里的黑胶唱机和唱片", "校舎にあるレコードプレーヤーとレコード",
                        "高田马场校区里的黑胶唱机和唱片。", "高田馬場校にあるレコードプレーヤーとレコード。"),
}
assert all(k in {g["slug"] for g in GUIDES} for k in GUIDE_PHOTOS)


def guide_list(L, u, n=None, skip=None, only=None, first=(), lead=False):
    """升学指南列表，新的在前。n 限制条数，skip 排除当前这篇，only 只列这些 slug，first 里的排最前，lead 带上导语。"""
    gs = [g for g in sorted(GUIDES, key=lambda g: g["date"], reverse=True) if g["slug"] != skip and (only is None or g["slug"] in only)]
    gs.sort(key=lambda g: g["slug"] not in first)  # 稳定排序：同一组内仍然新的在前
    # 曲目表样式：左边曲序号，右边发布年月
    return '<ul class="lineup tl">' + "".join(
        f'<li><i aria-hidden="true">{i:02d}</i><div><small>{L(*g["tag"])}</small><b><a href="{u("guide/" + g["slug"])}">{L(*g["title"])} →</a></b><p class="mu">{L(*g["schools"])}</p>{f'<p class="dt">{L(*g["lead"])}</p>' if lead else ""}</div>'
        f'<time datetime="{g["date"]}">{g["date"][:7].replace("-", ".")}</time></li>'
        for i, g in enumerate(gs[:n], 1)) + "</ul>"


def guides_index(L, u):
    """升学指南总览：按主题分组，每篇带导语。"""
    return f'''
<section class="sec"><div class="wrap">
{"".join(f'<div class="gt"><h2><span class="d" lang="en">{en}</span>{L(zh, ja)}<i>{len(ss)}</i></h2>{guide_list(L, u, only=ss, lead=True)}</div>' for en, zh, ja, ss in GUIDE_TOPICS)}
<p class="src">{L("各篇里的大学名、专业名和考试内容按发布时的资料整理，报考前请以各校官网的最新募集要项为准。", "各記事の大学名・コース名・試験内容は公開時点の資料にもとづいています。出願の際は各大学の最新の募集要項をご確認ください。")}</p>
</div></section>
<section class="sec bd"><div class="wrap">
{_sh(L, "New Releases", "合格经验谈", "合格体験記", f'<a class="more" href="{u("stories")}">{L("全部 →", "すべて見る →")}</a>')}
{releases(L, u)}
</div></section>'''


def stories_index(L, u):
    return f'''
<section class="sec"><div class="wrap">
{_sh(L, "New Releases", "合格经验谈", "合格体験記", f'<a class="more" href="{u("results")}">{L("合格实绩 →", "合格実績 →")}</a>')}
{releases(L, u)}
</div></section>
<section class="sec bd"><div class="wrap">
{_sh(L, "Guide", "升学指南", "進学ガイド", f'<a class="more" href="{u("guide")}">{L(f"共 {len(GUIDES)} 篇，看带简介的总览 →", f"全{len(GUIDES)}本・概要つきの一覧 →")}</a>')}
{"".join(f'<div class="gt"><h3><span class="d" lang="en">{en}</span>{L(zh, ja)}<i>{len(ss)}</i></h3>{guide_list(L, u, only=ss)}</div>' for en, zh, ja, ss in GUIDE_TOPICS)}
</div></section>'''


# 讲座的时间、地点和内容（来源：公众号的活动预告）。只在「现场与师资」页显示。键是 LINEUP 里的标题。
LINEUP_MORE = {
    "中村月子：想做 Producer？": ("2024 年 8 月 11 日 · 线下 · 限 10 人 · 面向塾生。讲从艺人出道到做 Producer 的从业历程，适合对音乐制作、编曲、流行演唱感兴趣的同学。",
                          "2024年8月11日・対面・定員10名・塾生向け。アーティストとしてのデビューからプロデューサーになるまでの歩みを聞く回。音楽制作、編曲、ポップスボーカルに関心のある人向け。"),
    "Maki Liu × Devout Wang：音乐市场要什么人": ("2024 年 7 月 6 日 · 高田马场校区 102 教室 · 线下 · 面向塾生。内容：日本音乐行业的最新动向、在日音乐生的专业选择建议、各行业的人才需求画像、现场自由提问。",
                                        "2024年7月6日・高田馬場校102教室・対面・塾生向け。内容：日本の音楽業界の最新動向、専攻選びのアドバイス、各業界が求める人材像、質疑応答。"),
    "考上洗足 Media Art，我做对了什么": ("2024 年 9 月 13 日 · 高田马场校区 1F · 线下 · 面向塾生。两位在读前辈讲专业概况、过去问、小论文和面试准备。",
                               "2024年9月13日・高田馬場校1F・対面・塾生向け。在学中の先輩2名が、コースの概要、過去問、小論文、面接準備について話しました。"),
    "音大老师面对面": ("面向塾生，定向邀请，每堂课限制名额。已开过课的老师来自洗足学园音乐大学（音乐制作）、东京艺术大学（作曲）、昭和音乐大学（艺术管理）、桐朋学园大学和国立音乐大学（音乐制作）。",
                 "塾生向け・招待制で、各回の定員を絞っています。これまでに、洗足学園音楽大学（音楽制作）、東京藝術大学（作曲）、昭和音楽大学（アートマネジメント）、桐朋学園大学・国立音楽大学（音楽制作）の教員が登壇しました。"),
}


def lineup(L, u, n=None, more=False):
    def head(zh, ja):
        # 有站内内页的讲座，标题直接链接过去
        if "Media Art" in zh:
            return f'<a href="{u("stories/senzoku-media-arts")}">{L(zh, ja)} →</a>'
        return L(zh, ja)
    return '<ul class="lineup">' + "".join(
        f'<li><small>{L(kz, kj)}</small><b>{head(hz, hj)}</b><p class="mu">{L(sz, sj)}</p>'
        + (f'<p class="dt">{L(*LINEUP_MORE[hz])}</p>' if more and hz in LINEUP_MORE else "") + "</li>"
        for kz, kj, hz, hj, sz, sj in LINEUP[:n]) + "</ul>"


def charts(L):
    top = SCHOOLS_TOTAL[0][2]
    return '<ol class="charts">' + "".join(
        f'<li style="--v:{n / top * 100:.1f}"><i>{i:02d}</i><span>{L(zh, ja)}</span><span>{n}</span></li>' for i, (zh, ja, n) in enumerate(SCHOOLS_TOTAL, 1)) + "</ol>"


def bar_rows(L, rows):
    """年度合格院校表格的行：每行带一条按人数比例的底色条。"""
    top = max(n for _, _, n in rows)
    return "".join(f'<tr style="--v:{n / top * 100:.1f}"><td>{L(zh, ja)}</td><td>{n}</td></tr>' for zh, ja, n in rows)


def stack(L):
    """2021—2026 年累计 341 人次的学历构成。"""
    parts = [("大学院", "大学院", 178, "a"), ("学部", "学部", 149, "b"), ("专门学校", "専門学校", 14, "c")]
    return (f'<div class="stack" role="img" aria-label="{L("累计合格 341 人次的构成：大学院 178、学部 149、专门学校 14", "累計延べ341名の内訳：大学院178、学部149、専門学校14")}">'
            + "".join(f'<span class="{c}" style="flex:{n}"></span>' for _, _, n, c in parts) + "</div>"
            + '<ul class="stack-k">' + "".join(f'<li class="{c}"><b>{n}</b>{L(zh, ja)}</li>' for zh, ja, n, c in parts) + "</ul>")


def voices(L, n=None):
    return '<div class="voices">' + "".join(
        f'<figure><blockquote>{L(qz, qj)}</blockquote><figcaption>{L(cz, cj)}</figcaption></figure>' for qz, qj, cz, cj in VOICES[:n]) + "</div>"


def gmap(L, query):
    """地址下面的 Google 地图：一个外链，加一个点开才加载的内嵌地图（不点不请求 Google，国内访问不受影响）。"""
    from urllib.parse import quote
    q = quote(query)
    return (f'<p class="maplink"><a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">{L("在 Google 地图中打开 →", "Googleマップで開く →")}</a></p>'
            f'<div class="map"><button type="button" data-map="https://www.google.com/maps?q={q}&amp;z=17&amp;output=embed&amp;hl={L("zh-CN", "ja")}" data-title="{L("Google 地图：", "Googleマップ：")}{query}">{L("在本页显示地图", "このページで地図を表示")}</button>'
            f'<p class="sm mu">{L("地图由 Google 提供，中国大陆网络可能无法显示。", "地図はGoogleが提供しています。")}</p></div>')


def campus(L):
    items = [("东京 高田马场 ×2", "東京 高田馬場 ×2", 1), ("大阪", "大阪", 0), ("京都", "京都", 0), ("成都", "成都", 0),
             ("西安", "西安", 0), ("武汉", "武漢", 0), ("上海", "上海", 0), ("广州", "広州", 0)]
    return '<ul class="pills">' + "".join(f'<li{" class=on" if on else ""}>{L(zh, ja)}</li>' for zh, ja, on in items) + "</ul>"


# 服务内容。来源：公众号品牌介绍（升学咨询规划、专业课程辅导、研究计划书个别指导、作品集 / 曲目、面试指导、就职支援、日语学习、海外生活支持）。
SERVICES = [
    ("升学咨询与规划", "進学相談とプランニング", "学部、大学院的选校和时间安排", "学部・大学院の志望校選びとスケジュール"),
    ("专业课辅导", "専門レッスン", "音乐制作、作曲、演奏、演唱和理论课", "音楽制作、作曲、演奏、歌唱、音楽理論"),
    ("作品集和曲目", "作品集・演奏曲", "原创作品指导，可在校内录音", "オリジナル作品の指導、校内での録音"),
    ("研究计划书", "研究計画書", "一对一指导，从定题到日语表达", "テーマ設定から日本語の表現まで個別に指導"),
    ("面试指导", "面接指導", "模拟面试和各校的提问重点", "模擬面接と、各大学の質問の傾向"),
    ("日语", "日本語", "JLPT、EJU 留考日语和口语", "JLPT、EJU日本語、会話"),
    ("就职支援", "就職支援", "就业说明会、行业岗位和项目对接", "キャリア説明会、業界の仕事・プロジェクトの紹介"),
    ("在日生活支持", "日本での生活サポート", "初到日本的生活问题有老师帮忙", "来日直後の生活面も講師がサポート"),
]


# ---------- 页面 ----------

def faces(L, u):
    """首页的师资头像带：知日音乐老师在前，后面是有照片的大学老师和音乐人。"""
    ppl = [(nz, nj, ph) for _, _, nz, nj, _, _, ph in STAFF] + [(t[2], t[3], TEACHER_PHOTOS[t[2]]) for t in TEACHERS if t[2] in TEACHER_PHOTOS]
    return "".join(f'<li><img src="{u("static/img/" + ph, raw=True)}" alt="{L(nz, nj)}" title="{L(nz, nj)}" width="56" height="56" loading="lazy" decoding="async"></li>' for nz, nj, ph in ppl)


def home(L, u):
    return f'''
<div class="ticker" aria-hidden="true"><div class="tk"><span>{L("音乐制作 / 作曲", "音楽制作／作曲")}</span><span>●</span><span>{L("爵士流行", "ジャズ・ポップス")}</span><span>●</span><span>{L("音响设计", "音響デザイン")}</span><span>●</span><span>{L("声乐 / 音乐剧", "声楽／ミュージカル")}</span><span>●</span><span>{L("艺术管理", "アートマネジメント")}</span><span>●</span><span>{L("音乐教育", "音楽教育")}</span><span>●</span></div><div class="tk"><span>{L("音乐制作 / 作曲", "音楽制作／作曲")}</span><span>●</span><span>{L("爵士流行", "ジャズ・ポップス")}</span><span>●</span><span>{L("音响设计", "音響デザイン")}</span><span>●</span><span>{L("声乐 / 音乐剧", "声楽／ミュージカル")}</span><span>●</span><span>{L("艺术管理", "アートマネジメント")}</span><span>●</span><span>{L("音乐教育", "音楽教育")}</span><span>●</span></div></div>
<section class="sec"><div class="wrap">{stats(L)}</div></section>

<section class="sec tight" id="live"><div class="wrap">
{_sh(L, "On stage", "不只在教室里", "教室の外でも", f'<a class="more" href="{u("sessions")}#report">{L("看全部活动现场 →", "イベントの様子を見る →")}</a>')}
</div>
{live_band(L, u)}
</section>

<section class="sec bd" id="partners"><div class="wrap">
{_sh(L, "Official", "和音乐大学的合作", "音楽大学との連携")}
<p class="lead mu" style="margin:-16px 0 32px">{L("和各音乐大学官方的合作与活动。每一项都有当时公开发布的记录或现场照片。", "各音楽大学との公式な連携と行事です。いずれも当時の告知記事や現場の写真が残っています。")}</p>
{partners(L, u)}
</div></section>

<section class="sec tight bd" id="about"><div class="wrap split">
<div><p class="k">SIDE A｜ABOUT</p><h2 style="margin-top:12px;font-size:clamp(28px,3.6vw,46px);font-weight:900;line-height:1.25">{L("从第一次咨询，<br>到入学以后。", "最初の相談から、<br>入学のその先まで。")}</h2>
<p class="lead mu">{L("知日音乐（CHIMUSIC）是知日塾旗下面向留学生的音乐教育品牌，本部在东京高田马场。为目标留学日本的音乐生提供下面这些支持。", "知日音楽（CHIMUSIC）は、知日塾が運営する留学生のための音楽教育ブランドです。本部は東京・高田馬場。日本の音楽大学を目指す学生を、次の内容で支えます。")}</p></div>
<ol class="svc w2">{"".join(f"<li><b>{L(a, b)}</b><span>{L(c, d)}</span></li>" for a, b, c, d in SERVICES)}</ol>
</div></section>

<section class="sec tight" id="flow"><div class="wrap">
{_sh(L, "Session", "备考流程：一条工程做到底", "受験準備の流れ", f'<a class="more" href="{u("course")}">{L("课程详情 →", "コース詳細 →")}</a>')}
{timeline(L)}
<p class="mu sm" style="margin-top:16px">{L("学部、大学院都可选 VIP 一对一或小班；可选日籍老师授课，前期由中国音乐老师陪同翻译。", "学部・大学院とも、VIP個人指導または少人数クラスを選べます。日本人講師のレッスンには、初期は中国人講師が通訳として同席します。")}</p>
</div></section>

<section class="sec" id="releases"><div class="wrap">
{_sh(L, "New Releases", "合格经验谈", "合格体験記", f'<a class="more" href="{u("stories")}">{L("全部经验谈和指南 →", "体験記とガイド一覧 →")}</a>')}
{releases(L, u)}
</div></section>

<section class="sec tight" id="guide"><div class="wrap">
{_sh(L, "Guide", "升学指南", "進学ガイド", f'<a class="more" href="{u("guide")}">{L("全部指南 →", "すべてのガイド →")}</a>')}
{guide_list(L, u, n=4)}
</div></section>

<section class="sec panel"><div class="wrap split" style="align-items:flex-end">
<div><p class="k">MIXER</p><h2 style="margin-top:12px;font-size:clamp(28px,3.6vw,46px);font-weight:900;line-height:1.25">{L("一半的合格，<br>来自音乐制作和作曲。", "合格の半分は、<br>音楽制作と作曲。")}</h2>
<p class="lead mu">{L("2025 年度 108 份合格通知的专业分布。流行、爵士、音响设计、Media Art 这些方向，是我们最熟的路。", "2025年度の合格108件の専攻別内訳です。ポップス、ジャズ、音響デザイン、メディアアートは、私たちが最も得意とする分野です。")}</p></div>
<div class="w2">{meters(L)}</div>
</div></section>

<section class="sec paper" id="lineup"><div class="wrap split">
<div><h2><span class="d" lang="en" style="font-size:clamp(40px,6vw,84px);display:block">Lineup</span></h2>
<p style="margin-top:18px;font-size:22px;font-weight:900;line-height:1.5">{L("希望每位热爱音乐的同学，都能有学上、有饭吃。", "音楽が好きなすべての学生が、学び、音楽で生きていけるように。")}</p>
<p class="mu" style="margin-top:12px">{L("长期和日本及海外音乐产业一线的音乐人、制作人合作。讲座、现场交流、行业岗位和项目对接，帮你从“学音乐”走到“进入音乐行业”。", "日本と海外の音楽業界の第一線で活動するミュージシャン・プロデューサーと継続的に連携。講座、交流会、業界の仕事やプロジェクトの紹介を通じて、「音楽を学ぶ」から「音楽業界で働く」までを支えます。")}</p>
<img src="{u("static/img/vinyl.webp", raw=True)}" srcset="{u("static/img/vinyl-800.webp", raw=True)} 800w, {u("static/img/vinyl.webp", raw=True)} 1280w" sizes="(max-width:760px) 100vw, 40vw" width="1280" height="853" loading="lazy" alt="{L("校区里的黑胶唱机和唱片", "校舎にあるレコードプレーヤーとレコード")}" style="margin-top:28px;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover">
</div>
<div class="w2">{lineup(L, u, 4)}<a class="more" href="{u("sessions")}" style="margin-top:16px">{L("全部现场与师资 →", "イベントと講師を見る →")}</a></div>
</div></section>

<section class="sec panel"><div class="wrap split">
<div><p class="k">FACULTY</p><h2 style="margin-top:12px;font-size:clamp(28px,3.6vw,46px);font-weight:900;line-height:1.25">{L(f"{len(STAFF) + len(TEACHERS)} 位老师", f"講師 {len(STAFF) + len(TEACHERS)} 名")}</h2>
<p class="mu" style="margin-top:14px">{L(f"知日音乐自己的 {len(STAFF)} 位老师，加上 {len(TEACHERS)} 位音乐大学老师和一线音乐人：作曲、音乐制作、爵士、声乐、流行演唱、钢琴、打击乐、艺术管理。", f"知日音楽の講師 {len(STAFF)} 名と、音楽大学の教員・第一線のミュージシャン {len(TEACHERS)} 名。作曲、音楽制作、ジャズ、声楽、ポップスボーカル、ピアノ、打楽器、アートマネジメント。")}</p></div>
<div class="w2"><ul class="faces">{faces(L, u)}</ul><a class="more" href="{u("sessions")}#faculty" style="margin-top:20px">{L("看全部师资 →", "講師紹介を見る →")}</a></div>
</div></section>

<section class="sec" id="charts"><div class="wrap">
{_sh(L, "Charts", "合格院校榜", "合格校ランキング", f'<a class="more" href="{u("results")}">{L("全部数据 →", "すべてのデータ →")}</a>')}
{charts(L)}
<p class="mu sm" style="margin-top:16px">{L("2021—2026 年累计合格人次，不完全统计。", "2021〜2026年の累計合格数（延べ・一部集計）。")}</p>
</div></section>

<section class="sec tight" id="voices"><div class="wrap">
{_sh(L, "Voices", "学员怎么说", "受講生の声", f'<a class="more" href="{u("results")}">{L("更多反馈 →", "もっと見る →")}</a>')}
{voices(L, 3)}
</div></section>

<div class="photos"><figure><img src="{u("static/img/mixer.webp", raw=True)}" srcset="{u("static/img/mixer-800.webp", raw=True)} 800w, {u("static/img/mixer.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="853" loading="lazy" alt="{L("校区的 YAMAHA 调音台和麦克风", "校舎のYAMAHAミキサーとマイク")}"><figcaption aria-hidden="true">{L("MIX｜调音台", "MIX｜ミキサー")}</figcaption></figure><figure><img src="{u("static/img/keys.webp", raw=True)}" srcset="{u("static/img/keys-800.webp", raw=True)} 800w, {u("static/img/keys.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="853" loading="lazy" alt="{L("校区的双层电子键盘", "校舎の2段キーボード")}"><figcaption aria-hidden="true">{L("KEYS｜双层键盘", "KEYS｜2段キーボード")}</figcaption></figure><figure><img src="{u("static/img/window.webp", raw=True)}" srcset="{u("static/img/window-800.webp", raw=True)} 800w, {u("static/img/window.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="960" loading="lazy" alt="{L("贴着 CHIMUSIC 标志的校区玻璃窗", "CHIMUSICのロゴが入った校舎の窓")}"><figcaption aria-hidden="true">{L("ENTRANCE｜校区入口", "ENTRANCE｜校舎入口")}</figcaption></figure></div>

<section class="sec bd"><div class="wrap split">
<h2><span class="d" lang="en" style="font-size:clamp(40px,6vw,84px);display:block">On tour</span><span style="display:block;margin-top:12px;font-size:22px;font-weight:900">{L("中日校区", "日本・中国の校舎")}</span></h2>
<div class="w2">{campus(L)}<a class="more" href="{u("studio")}" style="margin-top:16px">{L("录音棚与校区 →", "スタジオと校舎 →")}</a></div>
</div></section>'''


MAJOR_LINKS = [
    ("音乐制作 / 作曲", "音楽制作／作曲", "三个报考方向，各校看作品集的重点", "3つの方向と、各大学が作品集で見るポイント", "music-production-three-directions"),
    ("爵士流行", "ジャズ・ポップス", "三所大学院的日语要求和考试内容", "3つの大学院の日本語要件と試験内容", "jazz-majors"),
    ("音乐教育", "音楽教育", "和国内有什么不同、考什么、哪些学校可以报", "中国との違い、試験内容、受験できる大学", "music-education"),
    ("艺术管理", "アートマネジメント", "不会乐器也能考", "楽器が弾けなくても受験できる", "arts-management"),
    ("音乐治疗", "音楽療法", "学什么、考什么", "学ぶ内容と受験の準備", "music-therapy"),
    ("没有音乐基础", "音楽経験がない方へ", "三所音大不考实技的新设专业", "実技試験のない3つの新設コース", "new-majors-without-performance-exam"),
]


def majors_links(L, u):
    return "".join(f'<li><a href="{u("guide/" + slug)}"><b>{L(zh, ja)}</b><span>{L(dz, dj)}</span><i aria-hidden="true">→</i></a></li>'
                   for zh, ja, dz, dj, slug in MAJOR_LINKS)


def course_photos(L, u):
    """课程页的三张上课照片：一对一指导、出愿材料讲座、练琴。都是站内已有的照片。"""
    items = [
        ("st-mp-3", None, 900, 600, "老师和学生一起看谱", "講師と受講生が一緒に譜面を確認している", "ONE ON ONE｜一对一指导", "ONE ON ONE｜個人指導"),
        ("ev-docs-1", "ev-docs-1-600", 1200, 800, "出愿材料讲座：老师在教室前面讲解，学生在听", "出願書類の講座：教室で講師の説明を聞く受講生", "WORKSHOP｜出愿材料讲座", "WORKSHOP｜出願書類の講座"),
        ("piano", "piano-800", 1280, 853, "学生在 YAMAHA 钢琴上练习", "YAMAHAのピアノで練習する受講生", "PRACTICE｜练琴", "PRACTICE｜ピアノ練習"),
    ]
    out = ""
    for f, small, w, h, az, aj, cz, cj in items:
        srcset = ""
        if small:
            sw = int(small.rsplit("-", 1)[1])
            srcset = f' srcset="{u("static/img/" + small + ".webp", raw=True)} {sw}w, {u("static/img/" + f + ".webp", raw=True)} {w}w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw"'
        out += (f'<figure><img src="{u("static/img/" + f + ".webp", raw=True)}"{srcset} width="{w}" height="{h}" loading="lazy" decoding="async" alt="{L(az, aj)}">'
                f'<figcaption aria-hidden="true">{L(cz, cj)}</figcaption></figure>')
    return out


def course(L, u):
    def mod(t, d):
        return f"<dt>{t}</dt><dd>{d}</dd>"
    ug = "".join([
        mod(L("音乐专业课", "専門レッスン"), L("综合能力评估、留学升学规划、专业能力提升、作品集指导、专业创作指导、志望理由书指导", "実力診断、進学プランニング、専門力の強化、作品集指導、創作指導、志望理由書の指導")),
        mod(L("理论课", "音楽理論"), L("音乐院校分析、基础乐理、音乐史、视唱练耳", "音楽大学の分析、楽典、音楽史、ソルフェージュ")),
        mod(L("校内考实训", "入試対策"), L("出愿指导、小论文写作、作品发表指导、英语笔试、模拟面试", "出願指導、小論文、作品発表、英語筆記、模擬面接")),
        mod(L("音乐日语", "音楽日本語"), L("JLPT 日语、EJU 留考日语、日语口语", "JLPT、EJU日本語、会話")),
    ])
    gr = "".join([
        mod(L("音乐专业课", "専門レッスン"), L("综合能力评估、留学升学规划、专业能力提升、作品集指导、专业创作指导、研究计划书写作", "実力診断、進学プランニング、専門力の強化、作品集指導、創作指導、研究計画書の作成")),
        mod(L("理论课", "音楽理論"), L("音乐院校分析、和声学、音乐ゼミ", "音楽大学の分析、和声学、音楽ゼミ")),
        mod(L("校内考实训", "入試対策"), L("出愿指导、小论文写作、作品发表指导、英语笔试、模拟面试", "出願指導、小論文、作品発表、英語筆記、模擬面接")),
        mod(L("音乐日语", "音楽日本語"), L("JLPT 日语、日语口语", "JLPT、会話")),
    ])
    return f'''
<section class="sec"><div class="wrap">
{_sh(L, "Two tracks", "学部和大学院，两条路线", "学部と大学院、2つのコース")}
<div class="cards">
<div class="card"><p class="k">UNDERGRADUATE</p><h3>{L("学部课程", "学部コース")}</h3><dl>{ug}</dl></div>
<div class="card"><p class="k">GRADUATE</p><h3>{L("大学院课程", "大学院コース")}</h3><dl>{gr}</dl></div>
</div></div>
<div class="photos" style="margin-top:56px">{course_photos(L, u)}</div></section>

<section class="sec tight"><div class="wrap">
{_sh(L, "Session", "备考流程", "受験準備の流れ")}
{timeline(L)}
</div></section>

<section class="sec panel"><div class="wrap">
{_sh(L, "How it works", "上课方式", "レッスンの形式")}
<div class="cards num">
<div class="card"><h3>{L("VIP 一对一或小班", "VIP個人指導・少人数クラス")}</h3><p>{L("学部、大学院都可以选。零基础、转专业、专业进阶都能接。", "学部・大学院とも選択可能。未経験、専攻変更、レベルアップのいずれにも対応します。")}</p></div>
<div class="card"><h3>{L("日籍老师授课", "日本人講師のレッスン")}</h3><p>{L("可选日籍老师授课，前期由中国音乐老师陪同翻译；还有日籍老师陪练演奏。", "日本人講師のレッスンを選択でき、初期は中国人講師が通訳として同席します。演奏の伴奏・指導も行います。")} <a class="rm" href="{u("sessions")}#faculty">{L("看全部师资 →", "講師紹介を見る →")}</a></p></div>
<div class="card"><h3>{L("线上线下同步", "オンラインと対面を併用")}</h3><p>{L("中日校区课程打通，人在国内也可以先开始。", "日本と中国の校舎でカリキュラムを共有。来日前から学習を始められます。")}</p></div>
<div class="card"><h3>{L("活动与实践", "イベントと実践")}</h3><p>{L("音乐会和作品鉴赏活动、乐段写作应用课、制作人讲座。", "コンサート・作品鑑賞会、フレーズ作成の実践クラス、プロデューサーによる講座。")}</p></div>
</div></div></section>

<section class="sec"><div class="wrap split">
<div><p class="k">MAJORS</p><h2 style="margin-top:12px;font-size:clamp(28px,3.6vw,46px);font-weight:900;line-height:1.25">{L("覆盖的专业方向", "対応する専攻")}</h2>
<p class="lead mu">{L("音乐制作 / 作曲、音乐教育、爵士流行、钢琴 / 打击乐、艺术管理、声乐 / 音乐剧。", "音楽制作／作曲、音楽教育、ジャズ・ポップス、ピアノ／打楽器、アートマネジメント、声楽／ミュージカル。")}</p>
</div>
<div class="w2">{meters(L)}<p class="mu sm" style="margin-top:12px">{L("2025 年度合格专业占比（%）。", "2025年度 合格専攻の割合（%）。")}</p></div>
</div>
<div class="wrap" style="margin-top:56px">
<p class="k">READ MORE</p>
<ul class="mj">{majors_links(L, u)}</ul>
</div></section>'''


def results(L, u):
    rows = bar_rows(L, SCHOOLS_2025)
    rows24 = bar_rows(L, SCHOOLS_2024)
    return f'''
<section class="sec"><div class="wrap">{stats(L)}
<p class="mu" style="margin-top:28px">{L("2021—2026 年累计 341 人次：大学院 178、学部 149、专门学校 14（不完全统计）。2024 年度 83 份，2025 年度 108 份，合格率均为 95%；2026 年度 110 份。", "2021〜2026年の累計は延べ341名：大学院178、学部149、専門学校14（一部集計）。2024年度は83件、2025年度は108件で、合格率はいずれも95%です。2026年度は110件でした。")}</p>
<div style="margin-top:28px;max-width:760px">{stack(L)}</div>
</div></section>

<section class="sec tight"><div class="wrap">
{_sh(L, "Charts", "累计合格院校榜", "累計 合格校ランキング")}
{charts(L)}
</div></section>

<section class="sec"><div class="wrap split">
<div class="w2">
{_sh(L, "2026", "2026 年度合格院校", "2026年度 合格校")}
<table class="tb bar"><thead><tr><th>{L("院校", "学校")}</th><th>{L("份数", "件数")}</th></tr></thead><tbody>{bar_rows(L, SCHOOLS_2026)}</tbody></table>
<p class="mu sm" style="margin-top:12px">{L("2026 年 4 月入学，共 110 份：学部 53、大学院 52、专门学校 5。一位同学合格多所学校会计入多次。", "2026年4月入学、計110件：学部53、大学院52、専門学校5。複数校に合格した場合は、それぞれ1件として数えています。")}</p>
</div>
<div>
<p class="k">MAJORS</p>
<table class="tb bar" style="margin-top:12px"><thead><tr><th>{L("方向", "専攻")}</th><th>{L("份数", "件数")}</th></tr></thead><tbody>{bar_rows(L, MAJORS_2026)}</tbody></table>
<p class="mu sm" style="margin-top:12px">{L("2026 年度按方向统计，音乐制作最多。", "2026年度の専攻別件数。音楽制作が最多です。")}</p>
</div>
</div></section>

<section class="sec panel"><div class="wrap split">
<div class="w2">
{_sh(L, "2025", "2025 年度合格院校", "2025年度 合格校")}
<table class="tb bar"><thead><tr><th>{L("院校", "学校")}</th><th>{L("人数", "人数")}</th></tr></thead><tbody>{rows}</tbody></table>
<p class="mu sm" style="margin-top:12px">{L("统计期间 2024 年 4 月至 2025 年 3 月，共 108 份。", "集計期間：2024年4月〜2025年3月、計108件。")}</p>
</div>
<div>
<p class="k">MAJORS %</p>
<div style="margin-top:12px">{meters(L)}</div>
</div>
</div></section>

<section class="sec tight"><div class="wrap split">
<div class="w2">
{_sh(L, "2024", "2024 年度合格院校", "2024年度 合格校")}
<table class="tb bar"><thead><tr><th>{L("院校", "学校")}</th><th>{L("人数", "人数")}</th></tr></thead><tbody>{rows24}</tbody></table>
<p class="mu sm" style="margin-top:12px">{L("2024 年度共 83 份，合格率 95%。上表是主要院校，统计截止 2024 年 3 月 26 日。", "2024年度は計83件、合格率95%。上の表は主な合格校で、2024年3月26日時点の集計です。")}</p>
</div>
<div>
<p class="k">MAJORS</p>
<p class="mu" style="margin-top:12px">{L("合格专业包括音乐制作、爵士流行、作曲、声乐、艺术管理、钢琴、音乐教育、音乐剧、电子管风琴、大提琴、单簧管、萨克斯、音乐疗法、唱作人等。", "合格した専攻は、音楽制作、ジャズ・ポップス、作曲、声楽、アートマネジメント、ピアノ、音楽教育、ミュージカル、電子オルガン、チェロ、クラリネット、サックス、音楽療法、シンガーソングライターなどです。")}</p>
</div>
</div></section>

<section class="sec"><div class="wrap">
{_sh(L, "New Releases", "合格经验谈", "合格体験記")}
{releases(L, u)}
</div></section>

<section class="sec tight"><div class="wrap">
{_sh(L, "Voices", "学生之声", "受講生の声")}
{voices(L)}
</div></section>'''


# 活动现场照片（王悦颖 2026-12-01 提供的拍摄素材；日期取自相机拍摄时间，只写到月）
EVENTS = [
    ("live", "乐队演出", "バンドライブ", "2024 年 5 月 · 东京的 live house", "2024年5月・東京のライブハウス"),
    ("game", "游戏配乐大师课", "ゲーム音楽マスタークラス", "2026 年 1 月 · 高田马场校区 · 讲师：水上老师", "2026年1月・高田馬場校・講師：水上先生"),
    ("daisuke", "昭和音乐大学 DAISUKE 教授公开课", "昭和音楽大学 DAISUKE教授の特別レッスン", "2025 年 5 月 · 高田马场校区", "2025年5月・高田馬場校"),
    ("senzoku", "洗足学园音乐大学 校方面试指导讲座", "洗足学園音楽大学 教員による面接指導講座", "2026 年 10 月 · 作曲（清水昭夫老师）、爵士（山田拓児老师）、音乐制作（森威功老师）、音乐教育（佐藤昌弘老师）分场指导", "2026年10月・作曲（清水昭夫先生）、ジャズ（山田拓児先生）、音楽制作（森威功先生）、音楽教育（佐藤昌弘先生）の4分野"),
    ("docs", "热门院校出愿材料系列讲座", "人気校の出願書類対策講座", "2026 年 8 月 · 高田马场校区", "2026年8月・高田馬場校"),
    ("ocsenzoku", "洗足学园音乐大学 开放校园", "洗足学園音楽大学 オープンキャンパス", "2026 年 8 月 · 老师带队 · 录音棚和音响体验", "2026年8月・講師が引率・スタジオと音響の体験"),
    ("ocmusashino", "武藏野音乐大学 开放校园", "武蔵野音楽大学 オープンキャンパス", "2026 年 9 月 · 老师带队 · 校区和录音设施参观", "2026年9月・講師が引率・キャンパスと録音設備の見学"),
    ("ocshowa", "昭和音乐大学 开放校园", "昭和音楽大学 オープンキャンパス", "2026 年 7 月 · 老师带队 · 学校说明会和音乐厅参观", "2026年7月・講師が引率・大学説明会とホール見学"),
    ("jobs", "日本音乐行业就职分享", "日本の音楽業界 就職トーク", "2026 年 5 月、6 月 · 高田马场校区", "2026年5月・6月・高田馬場校"),
    ("welcome", "新生欢迎会", "新入生歓迎会", "2026 年 7 月 · 高田马场校区", "2026年7月・高田馬場校"),
]


EVENT_VIDEOS = {"live", "daisuke", "senzoku", "ocsenzoku", "ocmusashino", "ocshowa", "jobs", "welcome"}


def _ev_img(L, u, k, i, tz, tj, sizes):
    b = "static/img/ev-%s-%d" % (k, i)
    return (f'<img src="{u(b + ".webp", raw=True)}" srcset="{u(b + "-600.webp", raw=True)} 600w, {u(b + ".webp", raw=True)} 1200w" '
            f'sizes="{sizes}" width="1200" height="800" loading="lazy" decoding="async" '
            f'alt="{L(tz + "的现场照片 " + str(i), tj + "の写真 " + str(i))}">')


def _ev_video(L, u, k, tz, tj):
    return (f'<video class="av" muted loop playsinline preload="none" width="960" height="540" poster="{u("static/img/evv-" + k + ".webp", raw=True)}" '
            f'data-src="{u("static/video/ev-" + k + ".mp4", raw=True)}" aria-label="{L(tz + "的现场短片（无声）", tj + "の映像（音声なし）")}"></video>')


def events(L, u):
    out = []
    for k, tz, tj, dz, dj in EVENTS:
        big = "(max-width:760px) 66vw, 33vw"; small = "(max-width:760px) 33vw, 17vw"
        if k in EVENT_VIDEOS:
            media = _ev_video(L, u, k, tz, tj) + _ev_img(L, u, k, 1, tz, tj, small) + _ev_img(L, u, k, 2, tz, tj, small)
        else:
            media = _ev_img(L, u, k, 1, tz, tj, big) + _ev_img(L, u, k, 2, tz, tj, small) + _ev_img(L, u, k, 3, tz, tj, small)
        out.append(f'<article><div class="ev3">{media}</div><h3>{L(tz, tj)}</h3><p class="mu sm">{L(dz, dj)}</p></article>')
    return '<div class="evs">' + "".join(out) + '</div>'


def live_band(L, u):
    """首页的现场板块：一条演出短片 + 三张大图"""
    def fig(inner, cz, cj):
        return f'<figure>{inner}<figcaption aria-hidden="true">{L(cz, cj)}</figcaption></figure>'
    sz = "(max-width:600px) 100vw, (max-width:900px) 50vw, 25vw"
    return ('<div class="photos lb">'
            + fig(_ev_video(L, u, "live", "乐队演出", "バンドライブ"), "LIVE｜乐队演出", "LIVE｜バンドライブ")
            + fig(_ev_img(L, u, "game", 2, "游戏配乐大师课", "ゲーム音楽マスタークラス", sz), "MASTER CLASS｜游戏配乐大师课", "MASTER CLASS｜ゲーム音楽")
            + fig(_ev_img(L, u, "senzoku", 2, "洗足学园音乐大学 校方面试指导讲座", "洗足学園音楽大学 面接指導講座", sz), "LECTURE｜音大老师面试指导", "LECTURE｜音大教員の面接指導")
            + fig(_ev_img(L, u, "ocsenzoku", 1, "洗足学园音乐大学 开放校园", "洗足学園音楽大学 オープンキャンパス", sz), "OPEN CAMPUS｜老师带队看学校", "OPEN CAMPUS｜講師と大学見学")
            + '</div>')


# 和音乐大学的官方合作与活动。只写有公开记录的事实；link 是当时发布的公众号原文（没有原文的留空，链到活动现场）。
# 出处：武藏野、桐朋 = 知日塾日本留学公众号 2023-05-16、2023-05-31；东京音乐大学 = 知日音乐公众号 2024-06-01；
# 洗足 = 知日塾日本留学公众号 2021-04-12、知日音乐公众号 2023-08-30；昭和 = 知日塾日本留学公众号 2021-08-26（8 月 14 日说明会回顾）；
# 各校 2025—2026 年的活动 = 王悦颖 2026-12-01 提供的拍摄素材；昭和「2025 年达成合作」沿用常见问题里已有的表述，没找到公开原文。
PARTNERS = [
    ("mu2", "武藏野音乐大学", "武蔵野音楽大学", "2023 年起 · 官方合作", "2023年〜・公式提携",
     "2023 年，武藏野音乐大学与知日教育集团及旗下的知日塾、知日音乐正式达成官方合作。此后每年有知日音乐专场的开放校园，由老师带队参加。",
     "2023年、武蔵野音楽大学と知日教育グループ（知日塾・知日音楽）が公式に提携。以降、毎年のオープンキャンパスに知日音楽の専用枠があり、講師が引率しています。",
     [(2023, "https://mp.weixin.qq.com/s?__biz=MzIxMTQwOTMwMA==&mid=2247771777&idx=1&sn=9b80b98f536dbb7bc00312af9cc24e22&chksm=975b267aa02caf6caed26c3a598c66ab6c287b0899f6cd12c78ab6ef76aeb4cb81eb9b8a0ac9")]),
    ("daisuke", "昭和音乐大学", "昭和音楽大学", "2021 年起 · 官方说明会、合作", "2021年〜・公式説明会、提携",
     "2021 年 8 月举办知日塾×昭和音乐大学官方说明会，由大学负责留学生招生的教授在东京校和成都校主讲。2025 年达成合作，教授来高田马场校区上公开课和大师课，老师每年带队参加开放校园。",
     "2021年8月、知日塾×昭和音楽大学の公式説明会を開催し、留学生入試を担当する教授が東京校と成都校で講演。2025年に提携し、教授が高田馬場校で特別レッスンやマスタークラスを行うほか、毎年のオープンキャンパスには講師が引率しています。",
     [(2021, "https://mp.weixin.qq.com/s?__biz=MzIxMTQwOTMwMA==&mid=2247573482&idx=1&sn=7e4d351d603125f8b17b16e6a22455e7&chksm=97565f11a021d607288438eeb5befc163baf0a92b0223ed4c3fb0df0a00938a4e53ac869f98f")]),
    ("senzoku", "洗足学园音乐大学", "洗足学園音楽大学", "2021 年起 · 官方讲座、定制专场", "2021年〜・公式講座、専用オープンキャンパス",
     "2021 年 4 月举办知日塾×洗足学园音乐大学官方线上讲座，由大学国际交流中心的招生负责人主讲。2023 年 9 月，洗足为知日音乐的学生定制了专场开放校园。2026 年，四位老师来做面试指导讲座。",
     "2021年4月、知日塾×洗足学園音楽大学の公式オンライン講座を開催し、大学の国際交流センターの入試担当者が講演。2023年9月には、知日音楽の受講生向けの専用オープンキャンパスが開かれました。2026年には教員4名による面接指導講座を実施しています。",
     [(2021, "https://mp.weixin.qq.com/s?__biz=MzIxMTQwOTMwMA==&mid=2247531094&idx=1&sn=08102c4441eda4506da8417c172cf6cf&chksm=9757faada02073bb75273577c8c05d92b8d7acc1fd642f351d2096952f0f40e07f54e84516da"), (2023, "https://mp.weixin.qq.com/s?__biz=Mzk0MTUzNjI0NA==&mid=2247484326&idx=1&sn=272a3b0f55cb77cce93e157ff8393551&chksm=c2d1a53df5a62c2bf4d6021bd737cc7d716305f9b971c6e18ba2fe726ec79bf4504df3ebd718")]),
    ("tcm", "东京音乐大学", "東京音楽大学", "2024 年起 · 报考说明会", "2024年〜・入試説明会",
     "2024 年 6 月举办东京音乐大学报考说明会（知日音乐专场，线上），由大学入试课的招生负责人讲解入试；2026 年 6 月在高田马场校区再次举办说明会。",
     "2024年6月、東京音楽大学の入試説明会（知日音楽向け・オンライン）を開催し、大学の入試課の担当者が入試を解説。2026年6月には高田馬場校でも説明会を行いました。",
     [(2024, "https://mp.weixin.qq.com/s?__biz=Mzk0MTUzNjI0NA==&mid=2247501361&idx=1&sn=9862a5c9e06b8258989bf6733a50da54&chksm=c2d260aaf5a5e9bcd81c8d6468f077da4986675928ce21311a72915a66b728f87e8a5ceaad66")]),
    ("", "桐朋学园大学", "桐朋学園大学", "2023 年 · 开放校园", "2023年・オープンキャンパス",
     "2023 年 5 月的开放校园，桐朋学园大学入试科的招生负责人全程陪同知日音乐的学生参观并答疑。",
     "2023年5月のオープンキャンパスでは、桐朋学園大学の入試担当者が知日音楽の受講生に同行し、質問に答えました。",
     [(2023, "https://mp.weixin.qq.com/s?__biz=MzIxMTQwOTMwMA==&mid=2247761968&idx=1&sn=8141ab6acd2f202f2f42bac37ed6dd9b&chksm=975b40cba02cc9dd5cd35ecb04e9d403c60cd19305ad2303f8a3a7a24eea970dff415f975200")]),
]


def partners(L, u):
    out = []
    for k, nz, nj, tz, tj, dz, dj, link in PARTNERS:
        if k:
            b = "static/img/ev-%s-1" % k
            pic = (f'<img src="{u(b + ".webp", raw=True)}" srcset="{u(b + "-600.webp", raw=True)} 600w, {u(b + ".webp", raw=True)} 1200w" '
                   f'sizes="(max-width:600px) 100vw, (max-width:1000px) 50vw, 20vw" width="1200" height="800" loading="lazy" decoding="async" '
                   f'alt="{L("和" + nz + "的活动现场", nj + "とのイベントの様子")}">')
        else:
            pic = f'<div class="ptx" aria-hidden="true">{L(nz, nj)}</div>'
        a = "".join(f'<a class="rm" href="{url}" target="_blank" rel="noopener">{L(str(y) + " 年发布的原文（公众号）→", str(y) + "年の告知記事（WeChat・中国語）→")}</a>' for y, url in link)
        out.append(f'<article>{pic}<p class="k">{L(tz, tj)}</p><h3>{L(nz, nj)}</h3><p class="mu sm">{L(dz, dj)}</p>{a}</article>')
    return '<div class="pts">' + "".join(out) + '</div>'


# 关于页：给搜索引擎和 AI 搜索看的「机构信息和数据一览」。只放站内别处已有、有出处的事实，数字跟着上面的数据走。
FACTS_UPDATED = "2026-12-04"


def about(L, u):
    n_teachers = len(STAFF) + len(TEACHERS)
    schools = L("、".join(f"{z} {n}" for z, _, n in SCHOOLS_TOTAL), "、".join(f"{j} {n}" for _, j, n in SCHOOLS_TOTAL))
    partners_txt = L("；".join(f"{nz}（{tz}）" for _, nz, _, tz, *_ in PARTNERS), "；".join(f"{nj}（{tj}）" for _, _, nj, _, tj, *_ in PARTNERS))
    rows = [
        ("名称", "名称", "知日音乐（CHIMUSIC，日文写作「知日音楽」）", "知日音楽（CHIMUSIC）"),
        ("是什么", "事業内容", "面向留学生的日本音乐大学升学塾，辅导学部和大学院的报考，以流行音乐、音乐制作、作曲为主。", "留学生のための音楽大学受験塾。学部・大学院の受験を指導し、ポップス・音楽制作・作曲を中心としています。"),
        ("运营", "運営", "知日塾（知日株式会社）", "知日塾（知日株式会社）"),
        ("本部", "本部", "日本东京都新宿区高田马场 2-13-12 进和大楼 1F–3F（〒169-0075），JR 高田马场站步行 5 分钟", "〒169-0075 東京都新宿区高田馬場2丁目13-12 進和ビル 1F–3F（JR高田馬場駅から徒歩5分）"),
        ("其他校区", "ほかの校舎", "日本：大阪、京都；中国：成都、西安、武汉、上海、广州。中日校区课程线上线下同步。", "日本：大阪・京都。中国：成都・西安・武漢・上海・広州。日本と中国の校舎でカリキュラムを共有しています。"),
        ("电话", "電話", "日本 080 4340 9963；中国 400 0987 929", "日本 080 4340 9963／中国 400 0987 929"),
        ("方向", "専攻", "音乐制作、作曲、爵士流行、音响设计、声乐与音乐剧、艺术管理、音乐教育", "音楽制作、作曲、ジャズ・ポップス、音響デザイン、声楽・ミュージカル、アートマネジメント、音楽教育"),
        ("课程", "コース", "学部课程和大学院课程：音乐专业课、理论课、校内考实训、音乐日语；VIP 一对一或小班。", "学部コースと大学院コース：専門レッスン、音楽理論、入試対策、音楽日本語。VIP個人指導または少人数クラス。"),
        ("累计合格", "累計合格数", "2021—2026 年累计 341 人次（不完全统计）", "2021〜2026年の累計は延べ341名（一部集計）"),
        ("年度合格", "年度別の合格数", "2026 年度 110 份；2025 年度 108 份；2024 年度 83 份。2024、2025 年度合格率 95%。", "2026年度 110件、2025年度 108件、2024年度 83件。2024・2025年度の合格率は95%。"),
        ("主要合格院校", "主な合格校", f"{schools}（2021—2026 年累计人次）", f"{schools}（2021〜2026年の累計・延べ）"),
        ("老师", "講師", f"{n_teachers} 位：知日音乐自己的老师，和音乐大学的老师、一线音乐人", f"{n_teachers}名：知日音楽の講師と、音楽大学の教員・第一線のミュージシャン"),
        ("和音乐大学的合作", "音楽大学との連携", partners_txt, partners_txt),
        ("官方账号", "公式アカウント", "微信公众号「知日音楽CHIMUSIC」；小红书「知日音乐-日本音乐留学」", "WeChat公式アカウント「知日音楽CHIMUSIC」／小紅書（RED）「知日音乐-日本音乐留学」"),
    ]
    trs = "".join(f"<tr><th scope=\"row\">{L(kz, kj)}</th><td>{L(vz, vj)}</td></tr>" for kz, kj, vz, vj in rows)
    links = [("results", "合格实绩的完整数据", "合格実績の詳しいデータ"), ("course", "课程内容", "コースの内容"), ("sessions", "活动现场和师资", "イベントの様子と講師"),
             ("studio", "录音棚与校区", "スタジオ・校舎"), ("faq", "常见问题", "よくある質問"), ("stories", "合格经验谈和升学指南", "合格体験記と進学ガイド")]
    lk = "".join(f'<li><a href="{u(sl)}">{L(z, j)} →</a></li>' for sl, z, j in links)
    return f'''
<section class="sec"><div class="wrap story">
<p class="lead">{L("知日音乐（CHIMUSIC）是知日塾（知日株式会社）旗下面向留学生的音乐教育品牌，本部在东京高田马场，辅导日本音乐大学学部和大学院的升学。下面是机构的基本信息和公开数据。", "知日音楽（CHIMUSIC）は、知日塾（知日株式会社）が運営する留学生のための音楽教育ブランドです。本部は東京・高田馬場。日本の音楽大学（学部・大学院）への進学を指導しています。以下は基本情報と公開データです。")}</p>
<table class="tb facts"><caption class="sr">{L("知日音乐的机构信息和数据", "知日音楽の基本情報とデータ")}</caption><tbody>{trs}</tbody></table>
<p class="mu sm" style="margin-top:12px">{L(f"数据更新于 {FACTS_UPDATED}。合格数字按合格通知的份数或人次统计，一人合格多所学校时分别计算。", f"データ更新日：{FACTS_UPDATED}。合格数は合格通知の件数（延べ）で、複数校に合格した場合はそれぞれ数えています。")}</p>
<h2>{L("和音乐大学的合作有记录吗？", "音楽大学との連携に記録はありますか？")}</h2>
<p>{L("有。和武藏野音乐大学、昭和音乐大学、洗足学园音乐大学、东京音乐大学、桐朋学园大学的合作与活动，都留有当时公开发布的文章或现场照片。", "あります。武蔵野音楽大学、昭和音楽大学、洗足学園音楽大学、東京音楽大学、桐朋学園大学との連携・行事は、いずれも当時の告知記事や現場の写真が残っています。")} <a class="rm" href="{u("")}#partners">{L("看合作记录和原文 →", "連携の記録と記事を見る →")}</a></p>
<h2>{L("想了解更多", "さらに詳しく")}</h2>
<ul class="lk">{lk}</ul>
</div></section>'''


def sessions(L, u):
    def fam(m):
        return "a" if ("作曲" in m or "制作" in m) else "b" if "爵士" in m else "c" if ("声乐" in m or "演唱" in m) else "d"
    def face(nz, nj):
        f = TEACHER_PHOTOS.get(nz)
        if f:
            cr = f' title="{TEACHER_PHOTO_CREDIT[nz]}"' if nz in TEACHER_PHOTO_CREDIT else ""
            return f'<img class="tp" src="{u("static/img/" + f, raw=True)}" alt="{L(nz + " 老师的照片", nj + " 先生の写真")}" width="72" height="72" loading="lazy" decoding="async"{cr}>'
        return f'<span class="tp" aria-hidden="true">{L(nz, nj)[0]}</span>'
    tg = "".join(f'<li class="{fam(mz)}">{face(nz, nj)}<div><small>{L(mz, mj)}</small><b>{L(nz, nj)}</b><span>{L(az, aj)}</span></div></li>' for mz, mj, nz, nj, az, aj in TEACHERS)
    sg = "".join(f'<li class="{fam(mz)}"><img class="tp" src="{u("static/img/" + ph, raw=True)}" alt="{L(nz + "的照片", nj + "の写真")}" width="72" height="72" loading="lazy" decoding="async"><div><small>{L(mz, mj)}</small><b>{L(nz, nj)}</b><span>{L(az, aj)}</span></div></li>' for mz, mj, nz, nj, az, aj, ph in STAFF[2:])
    cnt = {k: sum(1 for t in TEACHERS if fam(t[0]) == k) for k in "abcd"}
    legend = "".join(f'<li class="{k}">{L(zh, ja)}<b>{cnt[k]}</b></li>' for k, zh, ja in [
        ("a", "作曲 · 音乐制作", "作曲・音楽制作"), ("b", "爵士", "ジャズ"), ("c", "声乐 · 流行演唱", "声楽・ポップスボーカル"), ("d", "钢琴 · 打击乐 · 其他", "ピアノ・打楽器・ほか")])
    return f'''
<section class="sec"><div class="wrap">
{_sh(L, "Lineup", "制作人现场与讲座", "プロデューサー講座・イベント")}
{lineup(L, u, more=True)}
<p class="mu sm" style="margin-top:16px">{L("讲座和说明会是面向塾生的活动，时间和内容以当期通知为准。", "講座・説明会は塾生向けのイベントです。日程と内容は各回の案内をご確認ください。")}</p>
</div></section>

<section class="sec bd" id="report"><div class="wrap">
{_sh(L, "Report", "活动现场", "イベントレポート")}
<p class="lead mu" style="margin:-16px 0 32px">{L("大师课、音乐大学老师的讲座、演出，还有老师带队去的开放校园。下面是近几年的现场照片。", "マスタークラス、音楽大学の先生による講座、ライブ、講師が引率するオープンキャンパス。ここ数年の様子です。")}</p>
{events(L, u)}
</div></section>

<section class="sec panel" id="faculty"><div class="wrap">
{_sh(L, "Faculty", "师资", "講師")}
<p class="lead mu" style="margin:-16px 0 32px">{L("知日音乐的老师，和洗足、昭和、武藏野等音乐大学的老师、一线音乐人一起授课，专业课一对一指导。", "知日音楽の講師と、洗足・昭和・武蔵野などの音楽大学の教員、第一線のミュージシャンが指導します。専門レッスンは1対1です。")}</p>
<h3 class="tsub">{L("知日音乐的老师", "知日音楽の講師")}</h3>
<div class="lead2">
<article><img class="lp" src="{u("static/img/s-hai.webp", raw=True)}" alt="{L("海日娜的照片", "海日娜の写真")}" width="96" height="96" loading="lazy" decoding="async"><p class="k">HEAD OF MUSIC</p><h4>{L("海日娜 · 音乐教研组负责人", "海日娜・音楽教務責任者")}</h4><p>{L("洗足学园音乐大学 音响设计 修士，桐朋学园大学 博士。青年作曲家。", "洗足学園音楽大学 音響デザイン（修士）、桐朋学園大学（博士）。作曲家。")}</p>
<p class="mu" style="margin-top:12px">{L("教授 DAW 基础、电子音乐作曲、流行作编曲与改编、音乐编程、音色设计、即兴伴奏等课程，教学经验 6 年以上。", "DAW基礎、電子音楽の作曲、ポップスの作編曲、音楽プログラミング、音色デザイン、即興伴奏などを担当。指導歴6年以上。")}</p></article>
<article><img class="lp" src="{u("static/img/s-wang.webp", raw=True)}" alt="{L("王老师的照片", "王先生の写真")}" width="96" height="96" loading="lazy" decoding="async"><p class="k">DIRECTOR</p><h4>{L("王老师（Devout Wang）· 知日音乐负责人", "王先生（Devout Wang）・知日音楽 代表")}</h4><p>{L("昭和音乐大学 艺术管理 修士。音乐教育行业从业 10 年以上，艺术管理从业者、音乐经纪人，日本艺术管理学会会员。", "昭和音楽大学 アートマネジメント（修士）。音楽教育の分野で10年以上の経験を持つ、アートマネジメントの実務家・音楽マネージャー。日本アートマネジメント学会会員。")}</p>
<p class="mu" style="margin-top:12px">{L("关注艺术管理和传统音乐的发展，是传统音乐公益项目的发起人。在就业说明会上讲音乐生的专业选择和行业的人才需求。", "アートマネジメントと伝統音楽の振興に取り組み、伝統音楽の公益プロジェクトを立ち上げています。キャリア説明会では、専攻選びと業界が求める人材について話しています。")}</p></article>
</div>
<ul class="tgrid">{sg}</ul>
<h3 class="tsub">{L("音乐大学的老师和一线音乐人", "音楽大学の教員と第一線のミュージシャン")}</h3>
<ul class="tleg">{legend}</ul>
<ul class="tgrid">{tg}</ul>
</div></section>

<section class="sec paper"><div class="wrap split">
<h2 style="font-size:clamp(28px,3.6vw,46px);font-weight:900;line-height:1.3">{L("不只考进去，<br>还要干这行。", "合格の先、<br>音楽を仕事にするまで。")}</h2>
<div class="w2"><p style="font-size:18px">{L("在系统的音乐教育之外，通过行业导向的讲座、现场交流活动，以及音乐行业岗位与项目的推荐和对接，帮助学生理解真实的音乐工作场景。", "体系的な音楽教育に加えて、業界志向の講座や交流イベント、音楽業界の仕事・プロジェクトの紹介を通じて、実際の音楽の現場を理解できるよう支援します。")}</p></div>
</div></section>'''


def studio(L, u):
    gear = "".join(f"<li>{g}</li>" for g in GEAR)
    return f'''
<div class="photos"><figure><img src="{u("static/img/stage-clean.webp", raw=True)}" srcset="{u("static/img/stage-clean-800.webp", raw=True)} 800w, {u("static/img/stage-clean.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="597" fetchpriority="high" alt="{L("高田马场校区的舞台：三角钢琴、架子鼓和低音提琴", "高田馬場校のステージ：グランドピアノ、ドラム、コントラバス")}"><figcaption aria-hidden="true">{L("STAGE｜舞台", "STAGE｜ステージ")}</figcaption></figure><figure><img src="{u("static/img/mixer.webp", raw=True)}" srcset="{u("static/img/mixer-800.webp", raw=True)} 800w, {u("static/img/mixer.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="853" loading="lazy" alt="{L("YAMAHA 调音台和麦克风", "YAMAHAミキサーとマイク")}"><figcaption aria-hidden="true">{L("MIX｜调音台", "MIX｜ミキサー")}</figcaption></figure><figure><img src="{u("static/img/piano.webp", raw=True)}" srcset="{u("static/img/piano-800.webp", raw=True)} 800w, {u("static/img/piano.webp", raw=True)} 1280w" sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 34vw" width="1280" height="853" loading="lazy" alt="{L("学生在 YAMAHA 钢琴上练习", "YAMAHAのピアノで練習する学生")}"><figcaption aria-hidden="true">{L("PRACTICE｜练琴", "PRACTICE｜練習")}</figcaption></figure></div>

<section class="sec"><div class="wrap split">
<div>{_sh(L, "Studio", "接近行业标准的环境", "業界標準に近い環境")}
<p class="mu">{L("高田马场独栋校区，黑白配暖光，阶梯形舞台和大幕布投影。从练习、排练到演出、录音，都在校内完成。还有多架钢琴和多间独立琴房。", "高田馬場の独立校舎。白と黒に暖色の照明、階段状のステージと大型スクリーンを備えています。練習、リハーサルから本番、録音まで校内で完結。ピアノと個室の練習室も複数あります。")}</p></div>
<ul class="gear w2">{gear}</ul>
</div></section>

<section class="sec panel"><div class="wrap">
{_sh(L, "Access", "东京校区", "東京の校舎")}
<div class="cards">
<div class="card"><address class="addr"><b>{L("东京本部（综合 2 号馆）", "東京本部（総合2号館）")}</b>〒169-0075 東京都新宿区高田馬場2丁目13-12 進和ビル 1F / 2F / 3F<br>{L("JR 高田马场站 早稻田口 步行 5 分钟", "JR高田馬場駅 早稲田口 徒歩5分")}</address>{gmap(L, "東京都新宿区高田馬場2丁目13-12")}</div>
<div class="card"><address class="addr"><b>{L("综合 5 号馆（音乐会 · 排练）", "総合5号館（コンサート・リハーサル）")}</b>〒171-0033 東京都豊島区高田3丁目36-4 B1</address>{gmap(L, "東京都豊島区高田3丁目36-4")}</div>
</div></div></section>

<section class="sec"><div class="wrap split">
<h2><span class="d" lang="en" style="font-size:clamp(40px,6vw,84px);display:block">On tour</span><span style="display:block;margin-top:12px;font-size:22px;font-weight:900">{L("中日校区", "日本・中国の校舎")}</span></h2>
<div class="w2">{campus(L)}<p class="mu" style="margin-top:16px">{L("国内的成都、西安、武汉、上海、广州校区，可以不出国门就开始准备日本音乐考学。", "中国の成都・西安・武漢・上海・広州の校舎では、来日前から日本の音大受験の準備を始められます。")}</p></div>
</div></section>'''


FAQ = [
    ("零基础或者转专业，可以报吗？", "未経験や専攻変更でも受講できますか？",
     "可以。课程支持零基础、转专业和专业进阶。合格经验谈里有 30 岁零基础考上东京音乐大学和洗足学园音乐大学音乐制作方向的例子。",
     "はい。未経験、専攻変更、レベルアップのいずれにも対応しています。30歳・未経験から東京音楽大学と洗足学園音楽大学の音楽制作系に合格した例もあります。"),
    ("主要辅导哪些专业？", "どの専攻に対応していますか？",
     "音乐制作 / 作曲、爵士流行、音乐教育、钢琴 / 打击乐、艺术管理、声乐 / 音乐剧。2025 年度合格者里一半是音乐制作 / 作曲方向。",
     "音楽制作／作曲、ジャズ・ポップス、音楽教育、ピアノ／打楽器、アートマネジメント、声楽／ミュージカルです。2025年度は合格者の半数が音楽制作・作曲系でした。"),
    ("学部课程和大学院课程有什么不同？", "学部コースと大学院コースの違いは？",
     "学部课程的理论课是基础乐理、音乐史、视唱练耳，文书是志望理由书，日语包含 EJU 留考日语；大学院课程的理论课是和声学和音乐ゼミ，文书是研究计划书。",
     "学部コースの理論は楽典・音楽史・ソルフェージュ、書類は志望理由書で、日本語にはEJU対策を含みます。大学院コースの理論は和声学と音楽ゼミ、書類は研究計画書です。"),
    ("日语不好可以吗？", "日本語に自信がなくても大丈夫ですか？",
     "课程里有音乐日语（JLPT、EJU 留考日语、口语）。日籍老师授课时，前期有中国音乐老师陪同翻译。",
     "コースに音楽日本語（JLPT、EJU日本語、会話）が含まれます。日本人講師のレッスンには、初期は中国人講師が通訳として同席します。"),
    ("上课是一对一还是班课？", "個人指導とクラス、どちらですか？",
     "学部和大学院都可以选 VIP 一对一或小班。",
     "学部・大学院とも、VIP個人指導または少人数クラスを選べます。"),
    ("人在国内可以先开始吗？", "中国にいるうちから始められますか？",
     "可以。国内有成都、西安、武汉、上海、广州校区，中日校区课程线上线下同步。",
     "はい。中国には成都・西安・武漢・上海・広州に校舎があり、日本の校舎とオンライン・対面でカリキュラムを共有しています。"),
    ("主要合格哪些学校？", "主な合格校は？",
     "2021—2026 年累计合格人次：昭和音乐大学 100、洗足学园音乐大学 97、武藏野音乐大学 62、东京音乐大学 26、桐朋学园大学 17、东京艺术大学 4（不完全统计）。",
     "2021〜2026年の累計（延べ・一部集計）：昭和音楽大学100、洗足学園音楽大学97、武蔵野音楽大学62、東京音楽大学26、桐朋学園大学17、東京藝術大学4。"),
    ("毕业以后的就业有支持吗？", "卒業後の就職支援はありますか？",
     "有。知日音乐长期和音乐产业一线的音乐人、制作人合作，举办就业说明会和制作人讲座，并提供音乐行业岗位与项目的推荐和对接。2026 年起还开设了面向游戏音频岗位的 Wwise 课程。",
     "あります。音楽業界の第一線のミュージシャン・プロデューサーと連携し、キャリア説明会やプロデューサー講座を開催。音楽業界の仕事やプロジェクトの紹介も行っています。2026年からは、ゲームオーディオ職を目指す人向けのWwise講座も開講しています。"),
    ("知日音乐和日本的音乐大学有合作吗？", "日本の音楽大学と提携していますか？",
     "有。2023 年和武藏野音乐大学正式达成官方合作，2025 年和昭和音乐大学达成合作；和洗足学园音乐大学、昭和音乐大学从 2021 年起办官方讲座和说明会，东京音乐大学从 2024 年起办知日音乐专场的报考说明会。音乐大学的老师也来授课和做面试指导。",
     "はい。2023年に武蔵野音楽大学と公式に提携し、2025年に昭和音楽大学と提携しました。洗足学園音楽大学・昭和音楽大学とは2021年から公式の講座・説明会を、東京音楽大学とは2024年から知日音楽向けの入試説明会を行っています。音楽大学の教員によるレッスンや面接指導もあります。"),
    ("募集要项没写日语要求，是不是就不用考日语？", "募集要項に日本語の基準がなければ、日本語は不要ですか？",
     "不是。有些学校的募集要项没有标明日语等级，但面试和入学后的课程都用日语，面试时日语表达也在考察范围里。学部和大学院一般需要 N2 或 EJU 日语 240 分以上，部分学校要求 N1，以各校最新要项为准。",
     "いいえ。募集要項に日本語のレベルを明記していない大学もありますが、面接も入学後の授業も日本語で行われ、面接では日本語で話す力も見られます。学部・大学院とも一般にN2またはEJU日本語240点以上が必要で、N1を求める大学もあります。各大学の最新の募集要項をご確認ください。"),
    ("音乐私塾和作品集机构有什么不同？", "音楽塾とポートフォリオ指導機関の違いは？",
     "私塾只做日本音乐留学，除了作品指导，还包括专业课、面试辅导、出愿流程、研究计划书和志望理由书，老师有日本音乐大学的背景，按日本的考学体系来教。作品集机构面向各个国家的艺术留学，主要做作品集。确定去日本、需要全程支持的，更适合私塾。",
     "音楽塾は日本の音大留学に特化しており、作品指導に加えて専門レッスン、面接対策、出願手続き、研究計画書・志望理由書の指導まで行います。講師は日本の音楽大学の出身で、日本の入試に沿って指導します。ポートフォリオ指導機関は各国の芸術留学を対象に、主に作品集を扱います。日本への留学を決めていて、出願まで一貫した支援が必要な方には音楽塾が向いています。"),
    ("日本音乐大学的学历国内认可吗？", "日本の音楽大学の学位は中国で認められますか？",
     "大部分主要的音乐大学都在认可范围内。按知日音乐 2023 年 6 月的整理，中国教育部认可的日本大学里，开设音乐类专业的有 61 所，其中音乐类大学 16 所、综合类大学 45 所。选校前请在教育部留学服务中心公布的名单里确认。",
     "主な音楽大学の多くは認定の対象です。知日音楽の2023年6月時点の整理では、中国教育部が認定する日本の大学のうち、音楽系の専攻を置く大学は61校（音楽大学16校、総合大学45校）です。志望校を決める前に、中国教育部留学服務中心が公表するリストでご確認ください。"),
    ("知日音乐和知日塾是什么关系？", "知日音楽と知日塾の関係は？",
     "知日音乐（CHIMUSIC）是知日塾（知日株式会社）旗下面向留学生的音乐教育品牌。",
     "知日音楽（CHIMUSIC）は、知日塾（知日株式会社）が運営する留学生向けの音楽教育ブランドです。"),
    ("日本音乐大学有哪几种入试方式？留学生一般走哪种？", "日本の音楽大学にはどんな入試方式がありますか？留学生はどれで受験しますか？",
     "常见的有综合型选拔、学校推荐型选拔、一般选拔三种。学校推荐型选拔主要面向该大学合作高中的学生；中国留学生普遍走综合型选拔和留学生入试。私立大学的综合型选拔一般从 8 月左右开始，一般选拔在 2 月到 3 月。",
     "主な方式は、総合型選抜、学校推薦型選抜、一般選抜の3つです。学校推薦型選抜は主に指定校・提携校の生徒が対象で、中国からの留学生の多くは総合型選抜と留学生入試で受験します。私立大学の総合型選抜は8月ごろから、一般選抜は2〜3月に行われます。"),
    ("入学考试一般考哪些科目？", "入試ではどんな科目がありますか？",
     "大致分四类：专攻实技（声乐、乐器演奏、作曲课题等）、音乐类科目（乐典、听音、新曲视唱、副科钢琴等）、学科（国语、英语等）和面试。专攻实技最重要；具体考哪几科，每所学校、每个专业都不一样。",
     "大きく4つに分かれます。専攻実技（声楽、楽器演奏、作曲課題など）、音楽系科目（楽典、聴音、新曲視唱、副科ピアノなど）、学科（国語、英語など）、面接です。もっとも重要なのは専攻実技で、実際の科目は大学・専攻によって異なります。"),
    ("去日本学音乐，是不是只有不到 10 所学校可以选？", "日本で音楽を学べる大学は10校もないのですか？",
     "不是。按知日音乐 2022 年的整理，开设音乐类专业的院校约有 100 所：国公立 49 所、私立 36 所、短期大学 15 所。除了音乐大学，综合大学的教育学部和艺术学部里也有音乐专业。",
     "いいえ。知日音楽の2022年時点の整理では、音楽系の専攻を置く大学・短期大学は約100校（国公立49、私立36、短期大学15）あります。音楽大学のほか、総合大学の教育学部や芸術学部にも音楽系の専攻があります。"),
    ("上课的老师是谁？", "どんな講師が教えますか？",
     f"两部分。知日音乐自己的老师 {len(STAFF)} 位，毕业于桐朋学园大学、东京艺术大学、昭和音乐大学，方向有作曲、音乐制作、音响设计、爵士和艺术管理；另有 {len(TEACHERS)} 位音乐大学老师和一线音乐人，来自洗足学园、昭和、武藏野等音乐大学。专业课一对一。每位老师的方向和所属写在师资页。",
     f"2つのグループがあります。知日音楽の講師は {len(STAFF)} 名で、桐朋学園大学・東京藝術大学・昭和音楽大学の出身。作曲、音楽制作、音響デザイン、ジャズ、アートマネジメントを担当します。ほかに、洗足学園・昭和・武蔵野などの音楽大学の教員と第一線のミュージシャン {len(TEACHERS)} 名が指導します。専門レッスンは1対1です。講師ごとの専門と所属は講師紹介ページをご覧ください。"),
]

# 常见问题的分组：(英文标签, 中文, 日文, FAQ 里的序号)。每条都要出现一次。
FAQ_GROUPS = [
    ("Course", "课程和上课方式", "コースとレッスン", [0, 1, 2, 4, 5]),
    ("Exam", "考试和日语", "入試と日本語", [13, 14, 3, 9]),
    ("Schools", "选校和合格", "大学選びと合格実績", [15, 6, 11, 10]),
    ("About", "关于知日音乐", "知日音楽について", [16, 8, 7, 12]),
]
assert sorted(i for *_, ids in FAQ_GROUPS for i in ids) == list(range(len(FAQ)))
# 答案后面的延伸阅读：FAQ 序号 → 指南 slug
FAQ_LINKS = {1: "music-majors-in-japan", 13: "entrance-exam-subjects", 14: "entrance-exam-subjects", 15: "schools-by-type",
             3: "application-steps", 0: "new-majors-without-performance-exam"}


# 答案后面链到站内页面的：FAQ 序号 → (页面 slug, 链接文字中, 日)
FAQ_PAGES = {16: ("sessions", "看全部师资 →", "講師紹介を見る →", "#faculty"),
             8: ("", "看合作记录和原文 →", "連携の記録と記事を見る →", "#partners")}


def faq(L, u):
    def item(i):
        qz, qj, az, aj = FAQ[i]
        more = f' <a class="rm" href="{u("guide/" + FAQ_LINKS[i])}">{L("看相关指南 →", "関連ガイドを読む →")}</a>' if i in FAQ_LINKS else ""
        if i in FAQ_PAGES:
            slug, zh, ja, frag = FAQ_PAGES[i]
            more = f' <a class="rm" href="{u(slug)}{frag}">{L(zh, ja)}</a>'
        return f"<details><summary>{L(qz, qj)}</summary><p>{L(az, aj)}{more}</p></details>"
    idx = "".join(f'<li><a href="#faq-{en.lower()}"><b>{L(zh, ja)}</b><span>{len(ids)}</span></a></li>' for en, zh, ja, ids in FAQ_GROUPS)
    groups = "".join(
        f'<div class="fg" id="faq-{en.lower()}"><h2><span class="d" lang="en">{en}</span>{L(zh, ja)}</h2>{"".join(item(i) for i in ids)}</div>'
        for en, zh, ja, ids in FAQ_GROUPS)
    return f'''<section class="sec"><div class="wrap faq2">
<nav aria-label="{L("问题分类", "カテゴリー")}"><ul class="fidx">{idx}</ul></nav>
<div class="faq">{groups}</div>
</div></section>'''


LEAD_ENDPOINT = ""  # 由 build.py 写入；为空时咨询页不显示表单


def lead_form(L):
    if not LEAD_ENDPOINT:
        return ""
    opts = [("音乐制作 / 作曲", "音楽制作／作曲"), ("爵士流行", "ジャズ・ポップス"), ("钢琴 / 打击乐", "ピアノ／打楽器"),
            ("声乐 / 音乐剧", "声楽／ミュージカル"), ("音乐教育", "音楽教育"), ("艺术管理", "アートマネジメント"), ("还没想好", "まだ決めていない")]
    interest = "".join(f'<option value="{zh}">{L(zh, ja)}</option>' for zh, ja in opts)
    where = "".join(f'<option value="{zh}">{L(zh, ja)}</option>' for zh, ja in [("中国", "中国"), ("日本", "日本"), ("其他", "その他")])
    return f'''
<section class="sec tight" id="form"><div class="wrap">
{_sh(L, "Message", "留下联系方式，老师联系你", "連絡先を残す")}
<form class="lead" data-endpoint="{LEAD_ENDPOINT}" data-site="chimusic" data-lang="{L("zh", "ja")}" novalidate>
<fieldset class="who"><legend>{L("你是", "ご記入者")} <span class="req">{L("必填", "必須")}</span></legend>
<label><input type="radio" name="role" value="student" required><span>{L("学生本人", "ご本人（学生）")}</span></label>
<label><input type="radio" name="role" value="parent" required><span>{L("家长", "保護者")}</span></label>
</fieldset>
<div class="row">
<p><label for="lf-name">{L("称呼", "お名前")} <span class="req">{L("必填", "必須")}</span></label><input id="lf-name" name="name" type="text" autocomplete="name" maxlength="40" required></p>
<p><label for="lf-wechat">{L("微信号", "WeChat ID")} <span class="req">{L("必填", "必須")}</span></label><input id="lf-wechat" name="wechat" type="text" autocomplete="off" maxlength="40" required></p>
</div>
<p class="hint">{L("选好身份、填这两项就可以提交。老师用微信联系你，请填能搜到的微信号。", "ご記入者を選び、この2項目を入力すれば送信できます。WeChatでご連絡しますので、検索できるWeChat IDをご記入ください。")}</p>
<details class="opt"><summary>{L("补充信息（选填）：方向、手机号、所在地、留言", "追加情報（任意）：専攻、電話番号、お住まい、メッセージ")}</summary>
<div class="row">
<p><label for="lf-interest">{L("想学的方向", "希望する専攻")}</label><select id="lf-interest" name="interest"><option value="">{L("不选", "選択しない")}</option>{interest}</select></p>
<p><label for="lf-location">{L("目前所在地", "現在のお住まい")}</label><select id="lf-location" name="location"><option value="">{L("不选", "選択しない")}</option>{where}</select></p>
</div>
<p><label for="lf-phone">{L("手机号", "電話番号")}</label><input id="lf-phone" name="phone" type="tel" autocomplete="tel" maxlength="24"></p>
<p><label for="lf-message">{L("留言：目前的水平、目标院校等", "メッセージ：現在のレベル、志望校など")}</label><textarea id="lf-message" name="message" rows="4" maxlength="800"></textarea></p>
</details>
<p class="hp" aria-hidden="true"><label for="lf-hp">Leave this empty</label><input id="lf-hp" name="hp" type="text" tabindex="-1" autocomplete="off"></p>
<p class="consent"><input id="lf-consent" name="consent" type="checkbox" required><label for="lf-consent">{L("我同意：填写的信息只用于知日音乐和知日塾的老师与我联系、提供升学咨询，不会提供给无关的第三方。", "入力した情報は、知日音楽および知日塾の担当者からの連絡と進学相談のためにのみ利用され、関係のない第三者には提供されないことに同意します。")}</label></p>
<p><button class="btn" type="submit">{L("提交", "送信する")}</button></p>
<p class="status" role="status" aria-live="polite"
 data-need-role="{L("请选择你是学生本人还是家长。", "ご本人か保護者かをお選びください。")}"
 data-need-name="{L("请填写称呼。", "お名前をご記入ください。")}"
 data-need-contact="{L("请填写微信号。", "WeChat IDをご記入ください。")}"
 data-need-wechat-id="{L("这里要填微信号（字母、数字），不是昵称。微信号在微信「我」页面、头像旁边。", "ニックネームではなく、WeChat ID（英数字）をご記入ください。WeChatの「自分」画面、アイコンの横に表示されています。")}"
 data-need-consent="{L("请先勾选同意。", "同意にチェックを入れてください。")}"
 data-sending="{L("正在提交…", "送信中…")}"
 data-ok="{L("已收到，老师会尽快加你微信。请打开微信「我 → 设置 → 朋友权限 → 添加我的方式」，把「微信号」打开，不然老师搜不到你。", "受け付けました。担当者よりWeChatでご連絡いたします。WeChatの設定で、WeChat IDによる友だち追加を許可しておいてください。")}"
 data-fail="{L("没有提交成功，你的信息还没有发出去。请稍后再试，或直接拨打上面的电话、在微信公众号「知日音楽CHIMUSIC」留言。", "送信できませんでした。情報はまだ届いていません。しばらくしてからもう一度お試しいただくか、上記のお電話でご連絡ください。")}"></p>
</form>
</div></section>'''


def contact(L, u):
    return f'''
<section class="sec tight"><div class="wrap">
<p class="lead mu">{L("告诉我们你的专业、目前的水平和目标院校，老师会先做一次免费的能力评估和升学规划。带上你的 demo 更好。", "専攻、現在のレベル、志望校をお知らせください。まず無料の実力診断と進学プランニングを行います。デモ音源があればぜひお持ちください。")}</p>
<ol class="steps3">
<li><b>{L("联系我们", "お問い合わせ")}</b><span>{L("在线留言、电话或公众号留言都可以", "フォーム、電話、WeChat公式アカウントのいずれでも")}</span></li>
<li><b>{L("免费能力评估", "無料の実力診断")}</b><span>{L("老师了解你的专业、水平和目标院校，带上 demo 更好", "専攻、現在のレベル、志望校を伺います。デモ音源があればぜひ")}</span></li>
<li><b>{L("升学规划", "進学プランニング")}</b><span>{L("给出选校和备考时间的建议", "志望校と準備スケジュールをご提案します")}</span></li>
</ol>
</div></section>
{lead_form(L)}
<section class="sec tight"><div class="wrap">
<div class="cards">
<div class="card"><p class="k">CHINA</p><h2 class="ct"><a href="tel:4000987929">400 0987 929</a></h2><p>{L("中国统一咨询热线", "中国からのお問い合わせ")}</p></div>
<div class="card"><p class="k">JAPAN</p><h2 class="ct"><a href="tel:+818043409963">080 4340 9963</a></h2><p>{L("日本统一咨询热线", "日本国内のお問い合わせ")}</p></div>
<div class="card"><p class="k">WECHAT</p><h2 class="ct">{L("知日音楽CHIMUSIC", "知日音楽CHIMUSIC")}</h2><p>{L("微信公众号，搜索名称关注后留言咨询。", "WeChat公式アカウント。アカウント名で検索してフォローのうえ、メッセージでお問い合わせください。")}</p></div>
</div>
</div></section>
<section class="sec panel"><div class="wrap">
{_sh(L, "Access", "到校咨询", "来校でのご相談")}
<div class="cards">
<div class="card"><address class="addr"><b>{L("知日音乐 东京本部（综合 2 号馆）", "知日音楽 東京本部（総合2号館）")}</b>〒169-0075 東京都新宿区高田馬場2丁目13-12 進和ビル 1F / 2F / 3F<br>{L("JR 高田马场站 早稻田口 步行 5 分钟", "JR高田馬場駅 早稲田口 徒歩5分")}</address>{gmap(L, "東京都新宿区高田馬場2丁目13-12")}</div>
<figure class="acc"><img src="{u("static/img/window.webp", raw=True)}" srcset="{u("static/img/window-800.webp", raw=True)} 800w, {u("static/img/window.webp", raw=True)} 1280w" sizes="(max-width:700px) 100vw, 50vw" width="1280" height="960" loading="lazy" decoding="async" alt="{L("从 1F 室内看出去的玻璃窗，窗上有 CHIMUSIC 知日音乐的圆形标志", "1Fの室内から見たガラス窓。CHIMUSIC 知日音楽の円形ロゴが入っている")}"><figcaption>{L("1F 临街的玻璃窗上有 CHIMUSIC 的圆形标志，到了认这个。", "1Fの通りに面したガラス窓にCHIMUSICの円形ロゴがあります。")}</figcaption></figure>
</div></div></section>'''


def all_pages(L, u):
    """(slug, 导航名, 页面大标题英文, 标题, 描述, 正文)"""
    return [
        ("", L("首页", "ホーム"), "", L("知日音乐 CHIMUSIC｜日本音乐留学·音大升学辅导｜音乐制作·作曲·流行", "知日音楽 CHIMUSIC｜留学生のための音大受験塾（音楽制作・ポップス）"),
         L("知日音乐（CHIMUSIC）是做日本音乐留学的音乐大学升学塾，面向留学生，以流行音乐、音乐制作、作曲为主。2021—2026 年累计合格 341 人次，2026 年度合格 110 份。东京高田马场。",
           "知日音楽（CHIMUSIC）は、留学生のための音楽大学受験塾です。音楽制作・作曲・ポップスを中心に、2021〜2026年の累計合格数は延べ341名、2026年度は110件。東京・高田馬場。"), home(L, u)),
        ("course", L("课程", "コース"), "Course", L("课程｜学部与大学院的日本音大升学课程", "コース｜学部・大学院の音大受験コース"),
         L("知日音乐的学部课程和大学院课程：音乐专业课、理论课、校内考实训、音乐日语，VIP 一对一或小班，可选日籍老师授课。", "知日音楽の学部コース・大学院コース。専門レッスン、音楽理論、入試対策、音楽日本語。VIP個人指導または少人数クラス。"), course(L, u)),
        ("results", L("合格实绩", "合格実績"), "Results", L("合格实绩｜2021—2026 年累计 341 人次", "合格実績｜2021〜2026年 累計延べ341名"),
         L("知日音乐合格实绩：昭和音乐大学、洗足学园音乐大学、武藏野音乐大学、东京音乐大学、桐朋学园大学、东京艺术大学等。2026 年度 110 份；2025 年度 108 份，合格率 95%。", "知日音楽の合格実績：昭和音楽大学、洗足学園音楽大学、武蔵野音楽大学、東京音楽大学、桐朋学園大学、東京藝術大学など。2026年度は110件。2025年度は108件、合格率95%。"), results(L, u)),
        ("sessions", L("现场与师资", "講座・講師"), "Lineup", L("现场与师资｜活动现场、大师课和授课老师", "講座・講師｜イベントの様子、マスタークラス、講師紹介"),
         L(f"知日音乐的活动现场照片和短片：大师课、音乐大学老师的讲座、开放校园、演出；以及 {len(STAFF) + len(TEACHERS)} 位老师：知日音乐自己的老师，和洗足、昭和、武藏野等音乐大学的老师、一线音乐人。", f"知日音楽のイベントの写真と映像（マスタークラス、音楽大学の教員による講座、オープンキャンパス、ライブ）と、講師 {len(STAFF) + len(TEACHERS)} 名（知日音楽の講師、洗足・昭和・武蔵野など音楽大学の教員、第一線のミュージシャン）の紹介。"), sessions(L, u)),
        ("studio", L("录音棚与校区", "スタジオ・校舎"), "Studio", L("录音棚与校区｜东京高田马场", "スタジオ・校舎｜東京・高田馬場"),
         L("知日音乐东京高田马场校区：阶梯形舞台、调音台和监听等录音设备、多间独立琴房，JR 高田马场站步行 5 分钟。另有大阪、京都和国内成都、西安、武汉、上海、广州校区。", "知日音楽 東京・高田馬場校：階段状のステージ、ミキサーやモニターなどの録音機材、個室の練習室。JR高田馬場駅から徒歩5分。大阪・京都と、中国の成都・西安・武漢・上海・広州にも校舎があります。"), studio(L, u)),
        ("about", L("关于", "知日音楽について"), "About", L("关于知日音乐｜机构信息和数据一览", "知日音楽について｜基本情報とデータ"),
         L("知日音乐（CHIMUSIC）是知日塾（知日株式会社）旗下面向留学生的日本音乐大学升学塾：本部地址、校区、课程方向、2021—2026 年合格数据、师资人数，以及和音乐大学的合作记录。",
           "知日音楽（CHIMUSIC）は知日塾（知日株式会社）が運営する、留学生のための音楽大学受験塾です。所在地、校舎、コース、2021〜2026年の合格データ、講師数、音楽大学との連携をまとめています。"), about(L, u)),
        ("faq", L("常见问题", "よくある質問"), "FAQ", L("常见问题｜日本音乐留学与知日音乐", "よくある質問｜日本の音大留学と知日音楽"),
         L(f"日本音乐留学的 {len(FAQ)} 个常见问题：零基础能不能报、辅导哪些专业、学部和大学院课程的区别、入试方式和考试科目、日语要求、可以报考的院校、学历认证和就业支持。", f"日本の音大留学についての{len(FAQ)}の質問：未経験でも受講できるか、対応専攻、学部と大学院の違い、入試方式と試験科目、日本語の基準、受験できる大学、学位の認証、就職支援。"), faq(L, u)),
        ("contact", L("咨询", "お問い合わせ"), "Contact", L("咨询｜预约免费评估", "お問い合わせ｜無料診断のご予約"),
         L("知日音乐咨询方式：中国热线 400 0987 929，日本热线 080 4340 9963，东京高田马场校区。", "知日音楽へのお問い合わせ：中国 400 0987 929、日本 080 4340 9963、東京・高田馬場校。"), contact(L, u)),
    ] + [
        ("stories/" + s["slug"], "", "Story", L(*s["title"]) + L("｜合格经验谈", "｜合格体験記"), L(*s["lead"]), story(L, u, s))
        for s in STORIES
    ] + [
        ("guide/" + g["slug"], "", "Guide", L(*g["title"]) + L("｜升学指南", "｜進学ガイド"), L(*g["lead"]), story(L, u, g))
        for g in GUIDES
    ] + [
        ("guide", "", "Guide", L("日本音乐留学升学指南｜选专业、选校、入试和面试", "日本の音大留学 進学ガイド｜専攻選び・大学選び・入試・面接"),
         L(f"知日音乐整理的 {len(GUIDES)} 篇日本音乐留学指南：音乐制作、爵士、音乐教育、音乐治疗、艺术管理等专业怎么选，可以报哪些大学，入试考什么，面试怎么准备，以及东京的音乐生活。",
           f"知日音楽がまとめた日本の音大留学ガイド{len(GUIDES)}本。音楽制作、ジャズ、音楽教育、音楽療法、アートマネジメントなどの専攻選び、受験できる大学、入試の内容、面接の準備、東京での音楽生活。"), guides_index(L, u)),
        ("stories", L("指南", "ガイド"), "Stories", L("合格经验谈与升学指南｜知日音乐", "合格体験記と進学ガイド｜知日音楽"),
         L(f"知日音乐学生的合格经验谈，以及 {len(GUIDES)} 篇日本音乐留学指南：音乐制作、爵士、音乐教育、音乐治疗、艺术管理等专业怎么选，可以报哪些大学，入试考什么，面试怎么准备。", f"知日音楽の受講生による合格体験記と、日本の音大留学ガイド{len(GUIDES)}本。音楽制作、ジャズ、音楽教育、音楽療法、アートマネジメントなどの専攻選び、受験できる大学、入試の内容、面接の準備について。"), stories_index(L, u)),
    ]
