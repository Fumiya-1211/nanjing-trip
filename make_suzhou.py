# -*- coding: utf-8 -*-
"""苏州 1泊2日のページ（日本語・韓国語）を作る。

中身はこのファイルだけに書く（日本語と韓国語を並べて書く）。
実行すると suzhou-ja.html と suzhou-ko.html を作り直す。
  python make_suzhou.py
"""
import pathlib
from urllib.parse import quote

HERE = pathlib.Path(__file__).resolve().parent
LANGS = ("ja", "ko")


def tx(v, L):
    """(日本語, 韓国語) のどちらかを返す。文字列ならそのまま。"""
    if isinstance(v, tuple):
        return v[0] if L == "ja" else v[1]
    return v


def tl(s, L):
    """韓国語では 〜 を ~ にする。"""
    return s.replace("〜", "~") if L == "ko" else s


def money(a, b, L):
    if b is None:
        s = f"{a:,}"
    else:
        s = f"{a:,}〜{b:,}"
    return f"¥{s}" if L == "ja" else tl(s, L) + "위안"


def amap(kw):
    return f"https://uri.amap.com/search?keyword={quote(kw)}&callnative=1"


def xweb(kw):
    return f"https://www.xiaohongshu.com/search_result?keyword={quote(kw)}"


UI = {
    "map": ("地図", "지도"),
    "xhs": ("小红书", "샤오홍슈"),
    "back": ("↑ プランの比べ表に戻る", "↑ 플랜 비교로 돌아가기"),
    "train": ("高鉄 往復", "고속철 왕복"),
    "food": ("食事", "식사"),
    "move": ("市内の移動", "시내 교통"),
    "total": ("合計（1人）", "합계(1인)"),
    "two": ("2人で", "2인"),
    "book": ("このプランで予約するもの", "이 플랜에서 예약할 것"),
    "pick": ("推し", "추천"),
}


# ---------------------------------------------------------------- 時間割の部品
def item(t, h, p=None, t2=None, zh=None, m=None, x=None, key=False):
    return dict(t=t, t2=t2, h=h, p=p, zh=zh, m=m, x=x, key=key)


FRI_1 = [
    item("16:40", ("观前街を歩く", "관첸제 걷기"), t2="〜17:20", zh="观前街", m="苏州 观前街", x="观前街 美食",
         p=("宿の西にある繁華街です。店をのぞいて、おやつを買います。",
            "숙소 서쪽의 번화가입니다. 가게를 구경하고 간식을 삽니다.")),
    item("17:20", ("平江路で、運河と写真", "핑장루에서 운하와 사진"), t2="〜18:30", zh="平江路", m="苏州 平江路", x="平江路 拍照", key=True,
         p=("日の入りは17時少し前です。提灯が運河に映る時間に、路地とカフェを歩いて写真を撮ります。無料。",
            "해는 17시 조금 전에 집니다. 등불이 운하에 비치는 시간에 골목과 카페를 걸으며 사진을 찍습니다. 무료.")),
    item("18:30", ("夕食は苏州料理", "저녁은 쑤저우 요리"), t2="〜19:30", zh="松鹤楼 山塘街店 · 香雪海", m="松鹤楼 山塘街", x="苏州 松鼠桂鱼",
         p=("松鼠桂鱼（揚げた魚の甘酢あん）と咸肉菜饭（塩漬け豚肉と青菜の炊き込みご飯）。山塘街の中の松鹤楼なら、次の山塘街まで歩けます。香雪海にするなら人民桥店（人民路8号）へタクシーで。",
            "松鼠桂鱼(튀긴 생선에 새콤달콤한 소스)와 咸肉菜饭(소금에 절인 돼지고기와 채소를 넣은 밥). 산탕제 안의 松鹤楼라면 다음 장소까지 걸어갈 수 있습니다. 香雪海로 간다면 人民桥店(人民路 8号)까지 택시로.")),
    item("20:00", ("夜の七里山塘と船", "밤의 치리산탕과 배"), t2="〜21:30", zh="七里山塘", m="苏州 山塘街", x="七里山塘 夜游船", key=True,
         p=("赤い提灯が並ぶ運河の通りです。船は¥40〜60で20〜40分。おもな乗り場は白居易码头です。",
            "붉은 등불이 늘어선 운하 거리입니다. 배는 40~60위안, 20~40분. 주요 승선장은 白居易码头입니다.")),
    item("22:00", ("タクシーで宿へ", "택시로 숙소로"), p=("15分前後です。", "15분 안팎입니다.")),
]

NIGHT = [
    item("17:15", ("地下鉄で金鸡湖へ", "지하철로 진지후에"), zh="东方之门站", m="苏州 东方之门站",
         p=("1号線「临顿路」から「东方之门」まで乗り換えなしで約15分。3番出口から、湖滨新天地の西側の城市广场へ歩きます。",
            "1호선 \"临顿路\"에서 \"东方之门\"까지 환승 없이 약 15분. 3번 출구에서 湖滨新天地 서쪽의 城市广场으로 걸어갑니다.")),
    item("17:30", ("湖の夜景と夕食", "호수 야경과 저녁"), t2="〜19:00", zh="湖滨新天地 · 苏州中心", m="苏州 湖滨新天地", x="金鸡湖 夜景", key=True,
         p=("ズボンの形のビル「东方之门」と、湖に映る高層ビルの夜景。夕食は湖滨新天地や苏州中心のショッピングモールで。",
            "바지 모양 빌딩 \"东方之门\"과 호수에 비친 고층 빌딩 야경. 저녁은 湖滨新天地나 苏州中心 쇼핑몰에서.")),
    item("19:30", ("金鸡湖の音楽噴水", "진지후 음악 분수"), t2="〜20:00", zh="金鸡湖音乐喷泉", m="苏州 金鸡湖音乐喷泉", x="金鸡湖音乐喷泉", key=True,
         p=("12月〜2月は土曜だけ、19:30からの30分の1回だけです（公式発表）。無料。雨や強い風の日は中止になります。19時には見る場所を決めておきます。",
            "12월~2월은 토요일에만, 19:30부터 30분 1회뿐입니다(공식 발표). 무료. 비나 강풍이 부는 날은 취소됩니다. 19시까지는 볼 자리를 잡아 둡니다.")),
    item("20:05", ("DiDi で苏州园区站へ", "DiDi로 苏州园区站에"), p=("15〜25分・¥20〜30です。", "15~25분, 20~30위안입니다.")),
    item("21:12", ("高鉄で南京へ", "고속철로 난징으로"),
         p=("G7030 苏州园区 21:12 → 南京站 22:34（または G7070 21:20 → 南京南 22:48）。乗り遅れたら 苏州站 22:17 の G7068 → 南京 23:23。",
            "G7030 苏州园区 21:12 → 南京站 22:34 (또는 G7070 21:20 → 南京南 22:48). 놓치면 苏州站 22:17 G7068 → 南京 23:23.")),
]

PLANS = [
    dict(
        id="p1",
        name=("1 彼女の案（整えた版）", "1 원래 일정 (다듬은 버전)"),
        sub=("観前街・平江路・夜の七里山塘。土曜は名園と猫のお寺と虎丘、最後に金鸡湖の噴水。元の流れはそのままに、予約と移動だけ直しました",
             "관첸제·핑장루·밤의 치리산탕. 토요일은 명원과 고양이 절과 후추, 마지막은 진지후 분수. 원래 흐름은 그대로 두고 예약과 이동만 다듬었습니다"),
        what=("金：观前街 → 平江路 → 苏州料理 → 夜の七里山塘と船 ／ 土：拙政園 → 苏州博物館 → 西园寺の猫 → 虎丘 → 金鸡湖の噴水",
              "금: 관첸제 → 핑장루 → 쑤저우 요리 → 밤의 치리산탕과 배 / 토: 졸정원 → 쑤저우 박물관 → 시위안쓰 고양이 → 후추 → 진지후 분수"),
        cost=[("train", (190, 250)), (("入場・船", "입장·배"), (175, 195)), ("food", (290, 360)), ("move", (80, 110))],
        total=(730, 920),
        note=("入場の内訳：拙政園 ¥70・虎丘 ¥60・西园寺 ¥5・山塘の夜の船 ¥40〜60。タクシー代は2人で割った額です。",
              "입장 내역: 졸정원 70위안·후추 60위안·시위안쓰 5위안·산탕 밤배 40~60위안. 택시비는 2명이 나눈 금액입니다."),
        book=[
            ("p1-1", ("拙政園　12/5（土）9:00", "拙政园(졸정원) 12/5(토) 9:00"),
             ("WeChat「苏州园林旅游」で、パスポートを使って実名予約します（1〜7日前まで）。入口でパスポートの実物を見せます。¥70",
              "WeChat \"苏州园林旅游\"에서 여권으로 실명 예약합니다(1~7일 전까지). 입구에서 여권 실물을 보여 줍니다. 70위안")),
            ("p1-2", ("苏州博物館　12/5（土）10:30〜の枠", "苏州博物馆 12/5(토) 10:30~ 회차"),
             ("小程序「苏州博物馆全预约」で、証件は「护照」を選びます。別館の「西馆」と間違えないように。無料",
              "미니프로그램 \"苏州博物馆全预约\"에서 신분증은 \"护照(여권)\"를 고릅니다. 별관 \"西馆\"과 헷갈리지 마세요. 무료")),
            ("p1-3", ("虎丘　12/5（土）", "虎丘(후추) 12/5(토)"),
             ("「苏州园林旅游」で実名予約します。¥60。冬は16:30で入場が締め切られます。",
              "\"苏州园林旅游\"에서 실명 예약합니다. 60위안. 겨울에는 16:30에 입장이 마감됩니다.")),
            ("p1-4", ("七里山塘の夜の船　12/4（金）", "치리산탕 밤배 12/4(금)"),
             ("去哪儿や携程で前日までに買うと安くなります（¥40前後〜）。",
              "去哪儿나 携程에서 전날까지 사면 더 쌉니다(40위안 안팎부터).")),
        ],
        changes=[
            ("香雪海は、平江路・山塘街の近くに店がありません。近いのは人民桥店（人民路8号）で、山塘街とは反対の南側です。移動を減らすなら、山塘街の中の松鹤楼で同じ松鼠桂鱼が食べられます。",
             "香雪海는 핑장루·산탕제 근처에 매장이 없습니다. 가까운 곳은 人民桥店(人民路 8号)인데 산탕제와 반대인 남쪽입니다. 이동을 줄이려면 산탕제 안의 松鹤楼에서도 같은 松鼠桂鱼를 먹을 수 있습니다."),
            ("拙政園・苏州博物館・虎丘は、どれも前もっての実名予約が要ります。",
             "졸정원·쑤저우 박물관·후추는 모두 사전 실명 예약이 필요합니다."),
            ("虎丘は冬は16:30で入場が締め切られます。15:30に着けば十分ですが、遅れないように。",
             "후추는 겨울에 16:30에 입장이 마감됩니다. 15:30에 도착하면 충분하지만 늦지 않도록 하세요."),
            ("西园寺は、猫にエサをあげないよう呼びかけています。草でじゃらす程度にします。",
             "시위안쓰는 고양이에게 먹이를 주지 말아 달라고 안내하고 있습니다. 풀로 놀아 주는 정도로 합니다."),
            ("噴水のあとの帰りの列車は、苏州园区 21:12発か苏州站 22:17発です。今のうちに買います。",
             "분수 뒤 돌아가는 열차는 苏州园区 21:12발이나 苏州站 22:17발입니다. 지금 사 둡니다."),
        ],
        days=[
            (("金曜日 12/4　街と運河と、夜の山塘", "금요일 12/4 거리와 운하, 밤의 산탕"), FRI_1),
            (("土曜日 12/5　名園と猫のお寺と斜塔", "토요일 12/5 명원과 고양이 절과 기울어진 탑"), [
                item("8:00", ("朝ごはんは生煎、チェックアウト", "아침은 성젠, 체크아웃"), zh="哑巴生煎", m="哑巴生煎 临顿路", x="哑巴生煎",
                     p=("週末の朝は並ぶので早めに。食べたらチェックアウトして、荷物を宿に預けます。",
                        "주말 아침에는 줄을 서므로 일찍 갑니다. 먹고 나서 체크아웃하고 짐을 숙소에 맡깁니다.")),
                item("9:00", ("拙政園", "졸정원"), t2="〜10:30", zh="拙政园", m="苏州 拙政园", x="拙政园 攻略", key=True,
                     p=("苏州でいちばん有名な庭園です。土曜は9時台から混み始めます。¥70",
                        "쑤저우에서 가장 유명한 정원입니다. 토요일은 9시대부터 붐비기 시작합니다. 70위안")),
                item("10:30", ("苏州博物館", "쑤저우 박물관"), t2="〜12:00", zh="苏州博物馆 本馆", m="苏州博物馆 本馆", x="苏州博物馆 本馆",
                     p=("拙政園のすぐ隣です。ルーブル美術館のガラスのピラミッドを設計した建築家の作品。無料・要予約",
                        "졸정원 바로 옆입니다. 루브르 박물관 유리 피라미드를 설계한 건축가의 작품. 무료, 예약 필수")),
                item("12:00", ("昼ごはん", "점심"), t2="〜13:00", zh="万福兴 · 鑫震源", m="鑫震源 苏式大虾生煎", x="鑫震源 生煎",
                     p=("苏式面の万福兴か、大きな海老入り生煎の鑫震源（山塘街店・彩香店）。万福兴は店の場所を調べきれなかったので、地図で確かめてください。",
                        "苏式面의 万福兴이나, 큰 새우가 든 성젠의 鑫震源(山塘街店·彩香店). 万福兴은 위치를 확인하지 못했으니 지도에서 확인하세요.")),
                item("13:30", ("西园寺の猫", "시위안쓰 고양이"), t2="〜15:00", zh="西园戒幢律寺", m="苏州 西园寺", x="西园寺 猫", key=True,
                     p=("たくさんの猫が暮らすお寺です。¥5（線香3本つき）。留园のすぐ隣です。",
                        "고양이가 많이 사는 절입니다. 5위안(향 3개 포함). 유원 바로 옆입니다.")),
                item("15:30", ("虎丘の斜塔と銀杏", "후추의 기울어진 탑과 은행나무"), t2="〜16:30", zh="虎丘", m="苏州 虎丘", x="虎丘 银杏", key=True,
                     p=("千年前に建てられた傾いた塔と、初冬の銀杏。西园寺からタクシーで10分ほど。¥60・要予約。",
                        "천 년 전에 세워진 기울어진 탑과 초겨울 은행나무. 시위안쓰에서 택시로 10분 정도. 60위안, 예약 필수.")),
                item("16:40", ("タクシーで宿へ、荷物を受け取る", "택시로 숙소에 가서 짐 찾기"), p=("25分前後です。このあとは下の「土曜の夜」へ。", "25분 안팎입니다. 이후는 아래 \"토요일 밤\"으로.")),
            ]),
        ],
    ),
    dict(
        id="p2",
        pick=True,
        name=("2 ふたりの案を合わせた版", "2 두 일정을 합친 버전"),
        sub=("金曜は彼女の案のまま。土曜は朝いちばんの拙政園と、今だけの天平山の紅葉を入れて、夜は金鸡湖の噴水",
             "금요일은 원래 일정 그대로. 토요일은 아침 일찍 졸정원과 지금뿐인 톈핑산 단풍을 넣고, 밤은 진지후 분수"),
        what=("金：プラン1と同じ（观前街・平江路・夜の山塘） ／ 土：7:30の拙政園 → 苏州博物館 → 天平山の紅葉 → 金鸡湖の噴水",
              "금: 플랜 1과 같음(관첸제·핑장루·밤의 산탕) / 토: 7:30 졸정원 → 쑤저우 박물관 → 톈핑산 단풍 → 진지후 분수"),
        cost=[("train", (190, 250)), (("入場・船", "입장·배"), (140, 160)), ("food", (270, 350)), ("move", (80, 110))],
        total=(680, 870),
        note=("入場の内訳：拙政園 ¥70・天平山 ¥30・山塘の夜の船 ¥40〜60。天平山の紅葉は今年「ここ3年でいちばん」と報じられ、見頃は12月中旬まで。",
              "입장 내역: 졸정원 70위안·톈핑산 30위안·산탕 밤배 40~60위안. 올해 톈핑산 단풍은 \"최근 3년 중 최고\"라는 보도가 있었고, 절정은 12월 중순까지입니다."),
        book=[
            ("p2-1", ("拙政園　12/5（土）7:30", "拙政园(졸정원) 12/5(토) 7:30"),
             ("WeChat「苏州园林旅游」でパスポートを使って実名予約します。開いてすぐの7:30がいちばん空いています。¥70",
              "WeChat \"苏州园林旅游\"에서 여권으로 실명 예약합니다. 문을 연 직후인 7:30이 가장 한산합니다. 70위안")),
            ("p2-2", ("苏州博物館　12/5（土）9:30〜の枠", "苏州博物馆 12/5(토) 9:30~ 회차"),
             ("小程序「苏州博物馆全预约」で、証件は「护照」。無料", "미니프로그램 \"苏州博物馆全预约\", 신분증은 \"护照\". 무료")),
            ("p2-3", ("七里山塘の夜の船　12/4（金）", "치리산탕 밤배 12/4(금)"),
             ("去哪儿や携程で前日までに買うと安くなります。", "去哪儿나 携程에서 전날까지 사면 더 쌉니다.")),
        ],
        same=(("金曜日はプラン1と同じです（观前街 → 平江路 → 苏州料理 → 夜の七里山塘と船）。", "금요일은 플랜 1과 같습니다(관첸제 → 핑장루 → 쑤저우 요리 → 밤의 치리산탕과 배)."), "p1"),
        days=[
            (("土曜日 12/5　朝の名園から、紅葉の山へ", "토요일 12/5 아침의 명원에서 단풍의 산으로"), [
                item("7:00", ("朝ごはんは生煎、チェックアウト", "아침은 성젠, 체크아웃"), zh="哑巴生煎", m="哑巴生煎 临顿路", x="哑巴生煎",
                     p=("朝6時から開いています。食べたらチェックアウトして、荷物を宿に預けます。", "아침 6시부터 엽니다. 먹고 나서 체크아웃하고 짐을 숙소에 맡깁니다.")),
                item("7:30", ("拙政園", "졸정원"), t2="〜9:30", zh="拙政园", m="苏州 拙政园", x="拙政园 攻略", key=True,
                     p=("開いてすぐのこの時間がいちばん空いています。人の少ない庭で、ふたりの写真を撮るならこの時間です。",
                        "문을 연 직후인 이 시간이 가장 한산합니다. 사람이 적은 정원에서 둘이 사진을 찍기에 좋은 시간입니다.")),
                item("9:30", ("苏州博物館", "쑤저우 박물관"), t2="〜11:00", zh="苏州博物馆 本馆", m="苏州博物馆 本馆", x="苏州博物馆 本馆",
                     p=("拙政園の隣です。無料・要予約", "졸정원 옆입니다. 무료, 예약 필수")),
                item("11:00", ("昼ごはんは苏式面", "점심은 苏式面"), t2="〜12:00", x="苏州 苏式汤面",
                     p=("澄んだスープの細い麺（¥20〜40）。", "맑은 국물의 가는 국수(20~40위안).")),
                item("12:00", ("天平山へ", "톈핑산으로"), t2="〜13:00", m="苏州 木渎站",
                     p=("1号線「临顿路」から「木渎」まで乗り換えなし。5番出口から4路バスで「天平山」へ。",
                        "1호선 \"临顿路\"에서 \"木渎\"까지 환승 없이. 5번 출구에서 4번 버스(4路)로 \"天平山\"까지.")),
                item("13:00", ("天平山の紅葉", "톈핑산 단풍"), t2="〜15:15", zh="天平山", m="苏州 天平山风景名胜区", x="天平山红枫", key=True,
                     p=("望枫台・古枫林・池に映る紅葉が見どころ。¥30。週末は昼が混むので、写真は奥のほうで。",
                        "望枫台·古枫林·연못에 비친 단풍이 볼거리. 30위안. 주말 낮은 붐비니 사진은 안쪽에서.")),
                item("15:30", ("DiDi で宿へ、荷物を受け取る", "DiDi로 숙소에 가서 짐 찾기"),
                     p=("40〜50分・¥60〜70（2人で割って¥30〜35）。このあとは下の「土曜の夜」へ。",
                        "40~50분, 60~70위안(2명이 나누면 30~35위안). 이후는 아래 \"토요일 밤\"으로.")),
            ]),
        ],
    ),
    dict(
        id="p3",
        name=("3 夜の昆曲と猫のお寺", "3 밤의 곤곡과 고양이 절"),
        sub=("金曜の夜は、夜の拙政園で昆曲（中国の古い歌劇）を見る「拙政问雅」。土曜は狮子林、西园寺の猫、すぐ隣の留园",
             "금요일 밤은 밤의 졸정원에서 곤곡(중국 전통 가극)을 보는 \"拙政问雅\". 토요일은 사자림, 시위안쓰 고양이, 바로 옆 유원"),
        what=("金：观前街 → 平江路 → 夕食 → 拙政问雅 ／ 土：狮子林 → 苏州博物館 → 西园寺の猫 → 留园 → 昼の山塘街 → 金鸡湖の噴水",
              "금: 관첸제 → 핑장루 → 저녁 → 拙政问雅 / 토: 사자림 → 쑤저우 박물관 → 시위안쓰 고양이 → 유원 → 낮의 산탕제 → 진지후 분수"),
        cost=[("train", (190, 250)), (("入場", "입장"), (308, None)), ("food", (270, 350)), ("move", (60, 90))],
        total=(830, 1000),
        note=("入場の内訳：拙政问雅 ¥228（金〜日の料金）・狮子林 ¥30・留园 ¥45・西园寺 ¥5。",
              "입장 내역: 拙政问雅 228위안(금~일 요금)·사자림 30위안·유원 45위안·시위안쓰 5위안."),
        book=[
            ("p3-1", ("拙政问雅　12/4（金）19:00ごろの枠", "拙政问雅 12/4(금) 19:00 무렵 회차"),
             ("携程（Trip.com）か去哪儿で、時間指定のチケットを買います。約1時間。", "携程(Trip.com)이나 去哪儿에서 시간 지정 티켓을 삽니다. 약 1시간.")),
            ("p3-2", ("狮子林　12/5（土）7:30", "狮子林(사자림) 12/5(토) 7:30"),
             ("WeChat「苏州园林旅游」でパスポートを使って実名予約。¥30", "WeChat \"苏州园林旅游\"에서 여권으로 실명 예약. 30위안")),
            ("p3-3", ("苏州博物館　12/5（土）9:00〜の枠", "苏州博物馆 12/5(토) 9:00~ 회차"),
             ("小程序「苏州博物馆全预约」で、証件は「护照」。無料", "미니프로그램 \"苏州博物馆全预约\", 신분증은 \"护照\". 무료")),
            ("p3-4", ("留园　12/5（土）", "留园(유원) 12/5(토)"),
             ("「苏州园林旅游」で予約。¥45", "\"苏州园林旅游\"에서 예약. 45위안")),
        ],
        days=[
            (("金曜日 12/4　夜の庭園で昆曲", "금요일 12/4 밤의 정원에서 곤곡"), [
                item("16:40", ("观前街を歩く", "관첸제 걷기"), t2="〜17:20", zh="观前街", m="苏州 观前街", x="观前街 美食"),
                item("17:20", ("平江路で、運河と写真", "핑장루에서 운하와 사진"), t2="〜18:00", zh="平江路", m="苏州 平江路", x="平江路 拍照", key=True),
                item("18:00", ("早めの夕食", "이른 저녁"), zh="松鹤楼 平江路店", m="松鹤楼 平江路", x="苏州 松鼠桂鱼",
                     p=("松鼠桂鱼か、冬だけの藏书羊肉（羊のスープ）。", "松鼠桂鱼나 겨울에만 먹는 藏书羊肉(양고기 수프).")),
                item("19:00", ("拙政问雅", "拙政问雅"), t2="〜20:00", zh="夜游拙政园", m="苏州 拙政园", x="拙政问雅", key=True,
                     p=("20〜30人ずつ夜の拙政園を歩き、すぐそばで昆曲を見ます。入口は东北街178号。",
                        "20~30명씩 밤의 졸정원을 걸으며 바로 앞에서 곤곡을 봅니다. 입구는 东北街 178号.")),
                item("20:15", ("夜の平江路を歩いて宿へ", "밤의 핑장루를 걸어 숙소로")),
            ]),
            (("土曜日 12/5　石の迷路、猫のお寺、運河の街", "토요일 12/5 돌의 미로, 고양이 절, 운하 거리"), [
                item("7:00", ("朝ごはんは生煎", "아침은 성젠"), zh="哑巴生煎", m="哑巴生煎 临顿路", x="哑巴生煎"),
                item("7:30", ("狮子林", "사자림"), t2="〜9:00", zh="狮子林", m="苏州 狮子林", x="狮子林 攻略", key=True,
                     p=("穴だらけの奇岩が迷路のように積まれた庭園。拙政園は前の夜に見たので、朝はこちら。",
                        "구멍투성이 기암을 미로처럼 쌓은 정원. 졸정원은 전날 밤에 봤으니 아침은 이쪽.")),
                item("9:00", ("苏州博物館", "쑤저우 박물관"), t2="〜10:30", zh="苏州博物馆 本馆", m="苏州博物馆 本馆", x="苏州博物馆 本馆"),
                item("10:30", ("チェックアウトして昼ごはん", "체크아웃 후 점심"), t2="〜11:45",
                     p=("荷物は宿に預けます。昼は苏式面（¥20〜40）。", "짐은 숙소에 맡깁니다. 점심은 苏式面(20~40위안).")),
                item("12:00", ("西园寺の猫", "시위안쓰 고양이"), t2="〜13:00", zh="西园戒幢律寺", m="苏州 西园寺", x="西园寺 猫", key=True,
                     p=("¥5。エサはあげず、そっと見るだけに。", "5위안. 먹이는 주지 말고 조용히 보기만.")),
                item("13:00", ("留园", "유원"), t2="〜14:30", zh="留园", m="苏州 留园", x="留园 攻略", key=True,
                     p=("西园寺から歩いて10分。窓の向こうの景色を額縁のように見せる庭園です。", "시위안쓰에서 걸어서 10분. 창 너머 풍경을 액자처럼 보여 주는 정원입니다.")),
                item("14:45", ("昼の山塘街", "낮의 산탕제"), t2="〜16:00", zh="山塘街", m="苏州 山塘街", x="鑫震源 生煎",
                     p=("運河沿いを歩き、鑫震源（山塘街店）の海老の生煎をおやつに。", "운하를 따라 걷고 鑫震源(山塘街店)의 새우 성젠을 간식으로.")),
                item("16:15", ("宿で荷物を受け取る", "숙소에서 짐 찾기"), p=("このあとは下の「土曜の夜」へ。", "이후는 아래 \"토요일 밤\"으로.")),
            ]),
        ],
    ),
    dict(
        id="p4",
        name=("4 節約", "4 절약"),
        sub=("無料の通りと博物館、¥5の猫のお寺、無料の噴水。入場料は2日で¥40",
             "무료 거리와 박물관, 5위안 고양이 절, 무료 분수. 입장료는 이틀에 40위안"),
        what=("金：观前街 → 平江路 → 麺と小吃 → 夜の山塘街を歩く ／ 土：耦园 → 苏州博物館 → 西园寺の猫 → 沧浪亭 → 金鸡湖の噴水",
              "금: 관첸제 → 핑장루 → 국수와 샤오츠 → 밤의 산탕제 산책 / 토: 우원 → 쑤저우 박물관 → 시위안쓰 고양이 → 창랑정 → 진지후 분수"),
        cost=[("train", (190, 250)), (("入場", "입장"), (40, None)), ("food", (120, 180)), ("move", (25, 45))],
        total=(380, 520),
        note=("入場の内訳：耦园 ¥20・沧浪亭 ¥15・西园寺 ¥5。移動は地下鉄とバスが中心です。",
              "입장 내역: 우원 20위안·창랑정 15위안·시위안쓰 5위안. 이동은 지하철과 버스 위주입니다."),
        book=[
            ("p4-1", ("苏州博物館　12/5（土）9:30〜の枠", "苏州博物馆 12/5(토) 9:30~ 회차"),
             ("小程序「苏州博物馆全预约」で、証件は「护照」。無料", "미니프로그램 \"苏州博物馆全预约\", 신분증은 \"护照\". 무료")),
            ("p4-2", ("耦园・沧浪亭・西园寺", "耦园·沧浪亭·西园寺"),
             ("前もっての予約は要らず、当日に WeChat か窓口で買えます。", "미리 예약할 필요 없이 당일 WeChat이나 매표소에서 살 수 있습니다.")),
        ],
        days=[
            (("金曜日 12/4　歩いて、屋台の味", "금요일 12/4 걸으며 길거리 음식"), [
                item("16:40", ("观前街を歩く", "관첸제 걷기"), t2="〜17:20", zh="观前街", m="苏州 观前街", x="观前街 美食"),
                item("17:20", ("平江路で、運河と写真", "핑장루에서 운하와 사진"), t2="〜18:30", zh="平江路", m="苏州 平江路", x="平江路 拍照", key=True),
                item("18:30", ("夕食は麺と小吃", "저녁은 국수와 샤오츠"), x="平江路 小吃",
                     p=("苏式面や、平江路・临顿路の小吃（軽食）で¥30〜50。", "苏式面이나 핑장루·临顿路의 샤오츠(간단한 먹거리)로 30~50위안.")),
                item("19:30", ("夜の山塘街を歩く", "밤의 산탕제 걷기"), t2="〜21:00", zh="山塘街", m="苏州 山塘街", x="七里山塘 夜景", key=True,
                     p=("通りは無料です。船には乗らず、橋の上から提灯の運河を眺めます。地下鉄で行き来（¥2〜4）。",
                        "거리는 무료입니다. 배는 타지 않고 다리 위에서 등불 운하를 바라봅니다. 지하철로 오갑니다(2~4위안).")),
                item("21:30", ("宿へ", "숙소로")),
            ]),
            (("土曜日 12/5　小さな名園と猫のお寺", "토요일 12/5 작은 명원과 고양이 절"), [
                item("7:00", ("朝ごはんは生煎、チェックアウト", "아침은 성젠, 체크아웃"), zh="哑巴生煎", m="哑巴生煎 临顿路", x="哑巴生煎",
                     p=("荷物は宿に預けます。", "짐은 숙소에 맡깁니다.")),
                item("8:00", ("耦园", "우원"), t2="〜9:15", zh="耦园", m="苏州 耦园", x="耦园", key=True,
                     p=("平江路の東、三方を水に囲まれた静かな庭園。世界遺産なのに人が少なく、宿から歩けます。¥20",
                        "핑장루 동쪽, 삼면이 물로 둘러싸인 조용한 정원. 세계유산인데도 사람이 적고 숙소에서 걸어갈 수 있습니다. 20위안")),
                item("9:30", ("苏州博物館", "쑤저우 박물관"), t2="〜11:00", zh="苏州博物馆 本馆", m="苏州博物馆 本馆", x="苏州博物馆 本馆"),
                item("11:00", ("昼ごはんは苏式面", "점심은 苏式面"), t2="〜12:00", x="苏州 苏式汤面"),
                item("12:30", ("西园寺の猫", "시위안쓰 고양이"), t2="〜13:30", zh="西园戒幢律寺", m="苏州 西园寺", x="西园寺 猫", key=True,
                     p=("¥5。エサはあげず、そっと見るだけに。", "5위안. 먹이는 주지 말고 조용히 보기만.")),
                item("14:00", ("沧浪亭", "창랑정"), t2="〜15:15", zh="沧浪亭", m="苏州 沧浪亭", x="沧浪亭",
                     p=("苏州に残るいちばん古い庭園。100以上ある形の違う窓が見どころ。¥15", "쑤저우에 남은 가장 오래된 정원. 100개가 넘는 모양이 다른 창이 볼거리. 15위안")),
                item("16:00", ("宿で荷物を受け取る", "숙소에서 짐 찾기"),
                     p=("このあとは下の「土曜の夜」へ。噴水のあとは、タクシーの代わりに137路バス（¥2）でも苏州园区站へ行けます。",
                        "이후는 아래 \"토요일 밤\"으로. 분수 뒤에는 택시 대신 137번 버스(2위안)로도 苏州园区站에 갈 수 있습니다.")),
            ]),
        ],
    ),
]

XHS = [
    ("金鸡湖音乐喷泉", ("土曜だけの噴水", "토요일에만 하는 분수")),
    ("天平山红枫", ("紅葉の今の色づき", "지금 단풍 상태")),
    ("西园寺 猫", ("猫のお寺", "고양이 절")),
    ("虎丘 银杏", ("斜塔と銀杏", "기울어진 탑과 은행나무")),
    ("七里山塘 夜游船", ("夜の運河と船", "밤 운하와 배")),
    ("平江路 拍照", ("写真の撮れる場所", "사진 명소")),
    ("拙政园 攻略", ("回り方", "둘러보는 법")),
    ("拙政问雅", ("夜の昆曲（プラン3）", "밤의 곤곡(플랜 3)")),
    ("苏州博物馆 本馆", ("展示と建物", "전시와 건물")),
    ("观前街 美食", ("観前街の食べ歩き", "관첸제 먹거리")),
    ("苏州 松鼠桂鱼", ("名物の魚料理", "명물 생선 요리")),
    ("鑫震源 生煎", ("海老の生煎", "새우 성젠")),
    ("哑巴生煎", ("朝の生煎", "아침 성젠")),
    ("泊云居 苏州", ("泊まる宿の口コミ", "묵을 숙소 후기")),
]

SOURCES = [
    ("https://www.thepaper.cn/newsDetail_forward_34575957", ("金鸡湖の噴水は12月〜2月は土曜19:30だけ（澎湃新聞）", "진지후 분수는 12~2월 토요일 19:30만 (澎湃新闻)")),
    ("https://ylj.suzhou.gov.cn/szsylj/mpjg/wztt.shtml", ("苏州の庭園の料金表（苏州市园林和绿化管理局）", "쑤저우 정원 요금표 (苏州市园林和绿化管理局)")),
    ("https://www.thepaper.cn/newsDetail_forward_34554381", ("天平山の紅葉は12月中旬まで見頃（澎湃新聞）", "톈핑산 단풍은 12월 중순까지 절정 (澎湃新闻)")),
    ("https://suzhou.bendibao.com/tour/20261112/139929.shtm", ("天平山の行き方・料金（苏州本地宝）", "톈핑산 가는 법·요금 (苏州本地宝)")),
    ("https://you.ctrip.com/sight/suzhou11/3764.html", ("西园寺（携程）", "西园寺 (携程)")),
    ("https://m.suzhou.bendibao.com/tour/ly129520.shtm", ("虎丘の開園時間と予約（苏州本地宝）", "후추 개원 시간과 예약 (苏州本地宝)")),
    ("https://www.zhunaqu.com/su/article/17501", ("七里山塘の夜の船（実地の記録）", "치리산탕 밤배 (현장 기록)")),
    ("https://you.ctrip.com/sight/suzhou11/134063442.html", ("拙政问雅（携程）", "拙政问雅 (携程)")),
    ("https://trains.ctrip.com/trainbooking/suzhouyuanqu-nanjing/gaotie", ("苏州园区→南京の高鉄（携程）", "苏州园区→南京 고속철 (携程)")),
    ("https://you.ctrip.com/food/11/441125.html", ("香雪海 人民桥店（携程）", "香雪海 人民桥店 (携程)")),
    ("https://you.ctrip.com/food/11/15607856.html", ("鑫震源（携程）", "鑫震源 (携程)")),
    ("https://hotels.ctrip.com/hotels/60664635.html", ("泊云居酒店（携程）", "泊云居酒店 (携程)")),
]


# ---------------------------------------------------------------- HTML を組む
def a_links(m, x, L):
    out = []
    if m:
        out.append(f'<a href="{amap(m)}" target="_blank" rel="noopener">{tx(UI["map"], L)}</a>')
    if x:
        out.append(f'<a class="xhs" data-kw="{x}" href="{xweb(x)}" target="_blank" rel="noopener">{tx(UI["xhs"], L)}</a>')
    return f'<span class="links">{"".join(out)}</span>' if out else ""


def render_items(items, L):
    rows = []
    for it in items:
        cls = ' class="key"' if it["key"] else ""
        t2 = f'<small>{tl(it["t2"], L)}</small>' if it["t2"] else ""
        zh = f' <span class="zh">{it["zh"]}</span>' if it["zh"] else ""
        p = f'<p>{tx(it["p"], L)}</p>' if it["p"] else ""
        rows.append(f'<li{cls}><span class="t">{it["t"]}{t2}</span><div class="b"><h4>{tx(it["h"], L)}{zh}{a_links(it["m"], it["x"], L)}</h4>{p}</div></li>')
    return '<ol class="tl">' + "".join(rows) + "</ol>"


def render_book(book, L, title=None):
    lis = "".join(
        f'<li><label><input type="checkbox" data-k="{k}"><div><b>{tx(b, L)}</b><span>{tx(s, L)}</span></div></label></li>'
        for k, b, s in book)
    return f'<div class="book"><h4>{title or tx(UI["book"], L)}</h4><ol>{lis}</ol></div>'


def render_plan(pl, L):
    pick = pl.get("pick")
    tag = f'<span class="tag">{tx(UI["pick"], L)}</span>' if pick else ""
    cells = []
    for lab, (a, b) in pl["cost"]:
        lab = tx(UI[lab], L) if isinstance(lab, str) else tx(lab, L)
        cells.append(f"<div><dt>{lab}</dt><dd>{money(a, b, L)}</dd></div>")
    a, b = pl["total"]
    cells.append(f'<div><dt>{tx(UI["total"], L)}</dt><dd>{money(a, b, L)}<small>{tx(UI["two"], L)} {money(a * 2, b * 2, L)}</small></dd></div>')
    parts = [
        f'<section id="{pl["id"]}" aria-labelledby="{pl["id"]}-h">',
        f'<div class="plan-h{" pick" if pick else ""}"><h2 id="{pl["id"]}-h">{tx(pl["name"], L)}{tag}<small>{tx(pl["sub"], L)}</small></h2></div>',
        f'<dl class="cost">{"".join(cells)}</dl>',
        f'<p class="note">{tx(pl["note"], L)}</p>',
        render_book(pl["book"], L),
    ]
    if pl.get("changes"):
        title = ("元の案から直したところ", "원래 일정에서 다듬은 부분")
        lis = "".join(f"<li>{tx(c, L)}</li>" for c in pl["changes"])
        parts.append(f'<div class="aside"><h4>{tx(title, L)}</h4><ul>{lis}</ul></div>')
    if pl.get("same"):
        txt, ref = pl["same"]
        see = ("時間割を見る", "일정 보기")
        parts.append(f'<p class="same">{tx(txt, L)} <a href="#{ref}">{tx(see, L)}</a></p>')
    for title, items in pl["days"]:
        parts.append(f'<h3 class="day">{tl(tx(title, L), L)}</h3>')
        parts.append(render_items(items, L))
    parts.append(f'<p class="back"><a href="#pick-h">{tx(UI["back"], L)}</a></p>')
    parts.append("</section>")
    return "\n".join(parts)


def render_compare(L):
    lis = []
    for pl in PLANS:
        tag = f'<span class="tag">{tx(UI["pick"], L)}</span>' if pl.get("pick") else ""
        a, b = pl["total"]
        lis.append(
            f'<li><a href="#{pl["id"]}"><span class="nm">{tx(pl["name"], L)}{tag}</span>'
            f'<span class="yen">{money(a, b, L)}<small>{tx(UI["two"], L)} {money(a * 2, b * 2, L)}</small></span>'
            f'<span class="what">{tl(tx(pl["what"], L), L)}</span></a></li>')
    return '<ul class="compare">' + "".join(lis) + "</ul>"


def render_xhs(L):
    app_l, web_l = ("アプリ", "ウェブ") if L == "ja" else ("앱", "웹")
    lis = "".join(
        f'<li><span class="kw">{kw}<small>{tx(d, L)}</small></span><span class="go">'
        f'<a class="app" data-app="{kw}" href="{xweb(kw)}">{app_l}</a>'
        f'<a href="{xweb(kw)}" target="_blank" rel="noopener">{web_l}</a></span></li>'
        for kw, d in XHS)
    return '<ul class="xlist">' + lis + "</ul>"


T = {
    "title": ("苏州 1泊2日 · 12/4〜5", "쑤저우 1박 2일 · 12/4~5"),
    "top": ("← 旅プランのトップ", "← 여행 플랜 처음으로"),
    "other": ('<a href="suzhou-ko.html" hreflang="ko" lang="ko">한국어</a>', '<a href="suzhou-ja.html" hreflang="ja" lang="ja">日本語</a>'),
    "h1": ("苏州 1泊2日<span class=\"dot\">。</span>", "쑤저우 1박 2일<span class=\"dot\">.</span>"),
    "when": ("12月4日（金）〜 5日（土）· ふたり旅 · 南京から高鉄 · 苏州站 16:00着",
             "12월 4일(금) ~ 5일(토) · 둘이서 · 난징에서 고속철 · 苏州站 16:00 도착"),
    "lead1": ("彼女が作ってくれた案をもとに、<b>4つのプラン</b>にしました。金額は<b>1人分</b>で、往復の高鉄・入場料・食事・市内の移動を足したものです（2人分も並べています）。宿代は予約済みなので入れていません。",
              "처음 짠 일정을 바탕으로 <b>4가지 플랜</b>으로 만들었습니다. 금액은 <b>1인 기준</b>이며 왕복 고속철·입장료·식사·시내 교통을 합친 것입니다(2인 금액도 같이 적었습니다). 숙소는 이미 예약했으므로 숙박비는 넣지 않았습니다."),
    "lead2": ("どのプランも、土曜の夜は<b>金鸡湖の音楽噴水</b>（12月は土曜19:30だけ）で締めて、21時台の高鉄で帰ります。",
              "모든 플랜은 토요일 밤을 <b>진지후 음악 분수</b>(12월은 토요일 19:30만)로 마무리하고 21시대 고속철로 돌아갑니다."),
    "hotel": ("宿：泊云居客栈（拙政园平江路店）。Ctrip では「泊云居酒店(苏州观前街平江路店)」因果巷9号として出ている店です。",
              "숙소: 泊云居客栈(拙政园平江路店). Ctrip에서는 \"泊云居酒店(苏州观前街平江路店)\", 因果巷 9号로 나오는 곳입니다."),
    "pick_h": ("4つのプランと金額", "4가지 플랜과 금액"),
    "pick_s": ("押すと、そのプランの時間割に飛びます", "누르면 그 플랜의 일정표로 이동합니다"),
    "pick_note": ("高鉄は南京→苏州の二等座で片道¥94〜125、往復¥190〜250として計算しました。タクシー代は2人で割った額です。金額はすべて人民元です。",
                  "고속철은 난징→쑤저우 2등석 편도 94~125위안, 왕복 190~250위안으로 계산했습니다. 택시비는 2명이 나눈 금액입니다. 금액은 모두 중국 위안입니다."),
    "arr_h": ("どのプランでも同じ：着いてから宿まで", "모든 플랜 공통: 도착해서 숙소까지"),
    "arr": [
        item("16:00", ("苏州站に着いて、タクシーで宿へ", "苏州站 도착, 택시로 숙소로"), t2="〜16:40", m="苏州 泊云居酒店", x="泊云居 苏州",
             p=("タクシーで15〜20分（¥20前後）。駅の乗り場が混んでいたら DiDi で呼びます。地下鉄なら4号線「察院场」→1号線「临顿路」で約30分。",
                "택시로 15~20분(20위안 안팎). 역 승강장이 붐비면 DiDi로 부릅니다. 지하철이라면 4호선 \"察院场\" → 1호선 \"临顿路\"로 약 30분.")),
        item("16:40", ("チェックインして荷物を置く", "체크인하고 짐 맡기기")),
    ],
    "allbook_t": ("どのプランでも先に買うもの", "어느 플랜이든 먼저 살 것"),
    "allbook": [
        ("all-train", ("帰りの高鉄　12/5（土）苏州园区 21:12発", "돌아오는 고속철 12/5(토) 苏州园区 21:12발"),
         ("G7030 苏州园区 21:12 → 南京站 22:34。売り切れなら G7070 21:20 → 南京南 か、苏州站 22:17 の G7068。12306 か Trip.com で、時刻を確かめて今のうちに買います。",
          "G7030 苏州园区 21:12 → 南京站 22:34. 매진이면 G7070 21:20 → 南京南이나 苏州站 22:17 G7068. 12306이나 Trip.com에서 시간을 확인하고 지금 사 둡니다.")),
    ],
    "night_h": ("どのプランでも同じ：土曜の夜は金鸡湖", "모든 플랜 공통: 토요일 밤은 진지후"),
    "night_s": ("湖の夜景と、12月は土曜だけの音楽噴水", "호수 야경과 12월은 토요일에만 하는 음악 분수"),
    "night_note": ("南京に着くのは22時半すぎです。地下鉄の終電に間に合わないことがあるので、タクシー（DiDi）で帰る前提にしておくと安心です。12306 で到着駅を「仙林」にして探すと、家に近い駅に止まる便があるかもしれません（本数は確かめていません）。噴水をあきらめて早く帰るなら、17〜18時台の便でも回れます。",
                   "난징에 도착하는 것은 22시 반 이후입니다. 지하철 막차를 놓칠 수 있으니 택시(DiDi)로 돌아가는 것을 전제로 해 두면 안심입니다. 12306에서 도착역을 \"仙林\"으로 검색하면 집에서 가까운 역에 서는 열차가 있을 수도 있습니다(편수는 확인하지 않았습니다). 분수를 포기하고 일찍 돌아간다면 17~18시대 열차로도 다닐 수 있습니다."),
    "x_h": ("小红书で見る", "샤오홍슈(小红书)에서 보기"),
    "x_s": ("行く前に、最近の写真と口コミを見ておくと失敗しません", "가기 전에 최근 사진과 후기를 보면 실패하지 않습니다"),
    "x_note": ("スマホで「アプリ」を押すと、小红书アプリでその言葉の検索結果が開きます。開かないときや PC からは「ウェブ」を押してください（ウェブはログインを求められることがあります）。",
               "휴대폰에서 \"앱\"을 누르면 샤오홍슈 앱에서 그 검색어의 결과가 열립니다. 열리지 않거나 PC라면 \"웹\"을 누르세요(웹은 로그인을 요구할 수 있습니다)."),
    "wear_h": ("服装と持ち物", "옷차림과 준비물"),
    "wear": ("<div><dt>気温</dt><dd><span class=\"big\">5〜12℃</span>例年のこの時期の目安です。夜の運河と湖のほとりは冷えます。</dd></div>"
             "<div><dt>持ち物</dt><dd><span class=\"big\">手袋・パスポート</span>庭園と博物館は入口でパスポートの実物を見せます。夜まで歩くので、モバイルバッテリーも。</dd></div>",
             "<div><dt>기온</dt><dd><span class=\"big\">5~12℃</span>예년 이맘때 기준입니다. 밤의 운하와 호숫가는 춥습니다.</dd></div>"
             "<div><dt>준비물</dt><dd><span class=\"big\">장갑·여권</span>정원과 박물관은 입구에서 여권 실물을 보여 줍니다. 밤까지 걸으니 보조 배터리도.</dd></div>"),
    "foot": ("金額はすべて人民元です。2026年12月2日に調べた情報です。時間や料金は変わることがあるので、予約のときに確かめてください。",
             "금액은 모두 중국 위안입니다. 2026년 12월 2일에 조사한 정보입니다. 시간과 요금은 바뀔 수 있으니 예약할 때 확인하세요."),
}

FONTS = {
    "ja": ('family=Shippori+Mincho+B1:wght@800&family=Zen+Kaku+Gothic+New:wght@400;700',
           '"Shippori Mincho B1","Yu Mincho",serif', '"Zen Kaku Gothic New","Yu Gothic","Meiryo",sans-serif', "line-break:strict;"),
    "ko": ('family=Nanum+Myeongjo:wght@800&family=IBM+Plex+Sans+KR:wght@400;700',
           '"Nanum Myeongjo","Batang",serif', '"IBM Plex Sans KR","Malgun Gothic",sans-serif', "word-break:keep-all;"),
}

CSS = r"""
:root{
  --paper: oklch(98.4% 0.005 240); --surface: oklch(100% 0 0); --ink: oklch(24% 0.03 255);
  --muted: oklch(50% 0.02 255); --line: oklch(90.5% 0.012 245); --rail: oklch(50% 0.13 248);
  --rail-soft: oklch(94.5% 0.028 240); --seal: oklch(54% 0.17 28); --seal-soft: oklch(95.5% 0.025 28);
  --focus: oklch(55% 0.16 248);
  --shadow: 0 2px 8px oklch(24% 0.03 255 / .06), 0 1px 2px oklch(24% 0.03 255 / .04);
  --font-d: @FONTD@; --font: @FONT@;
  color-scheme: light;
}
@media (prefers-color-scheme: dark){
  :root{ color-scheme: dark; --paper: oklch(19% 0.02 255); --surface: oklch(23% 0.022 255); --ink: oklch(93% 0.01 245);
    --muted: oklch(71% 0.02 250); --line: oklch(33% 0.022 255); --rail: oklch(74% 0.11 240); --rail-soft: oklch(27% 0.045 248);
    --seal: oklch(69% 0.15 28); --seal-soft: oklch(27% 0.04 28); --focus: oklch(78% 0.11 240); --shadow: 0 2px 10px oklch(0% 0 0 / .35); }
}
html,body{overflow-x:clip}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--font);line-height:1.75;font-size:1rem;
  @BREAK@overflow-wrap:anywhere;
  padding:max(32px, env(safe-area-inset-top,0px)) max(16px, env(safe-area-inset-right,0px)) max(56px, env(safe-area-inset-bottom,0px)) max(16px, env(safe-area-inset-left,0px))}
main{max-width:720px;margin-inline:auto;display:grid;gap:64px}
a{color:var(--rail)}
a:focus-visible,input:focus-visible{outline:2px solid var(--focus);outline-offset:3px;border-radius:4px}
.top{display:flex;justify-content:space-between;gap:16px;font-size:.875rem;margin:0 0 24px}
.top a{font-weight:700;text-decoration:none}
header{display:grid;gap:16px}
h1{margin:0;font-family:var(--font-d);font-weight:800;font-size:clamp(2.4rem,9vw,3.4rem);line-height:1.2}
h1 .dot{color:var(--seal)}
.when{margin:0;font-weight:700;font-size:1.0625rem}
.lead{margin:0;color:var(--muted);max-width:36em}
.lead b{color:var(--ink)}
h2{margin:0;font-family:var(--font-d);font-weight:800;font-size:clamp(1.6rem,5.5vw,2rem);line-height:1.3}
h2 small{display:block;font-family:var(--font);font-weight:400;font-size:.95rem;color:var(--muted);margin-top:6px}
h3.day{margin:8px 0 0;font-size:1.125rem}
section{display:grid;gap:24px;scroll-margin-top:16px}
.tag{display:inline-block;margin-left:10px;font-family:var(--font);font-size:.75rem;font-weight:700;color:var(--surface);background:var(--seal);border-radius:4px;padding:1px 7px;vertical-align:4px}
.compare{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.compare li{border-bottom:1px solid var(--line)}
.compare a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 16px;padding:18px 4px;color:var(--ink);text-decoration:none;align-items:baseline}
.compare a:hover .nm{color:var(--rail)}
.compare .nm{font-weight:700;font-size:1.0625rem}
.compare .tag{vertical-align:1px;margin-left:8px}
.compare .yen{font-family:var(--font-d);font-weight:800;font-size:1.375rem;white-space:nowrap;text-align:right;line-height:1.3}
.compare .yen small{display:block;font-family:var(--font);font-weight:400;font-size:.75rem;color:var(--muted)}
.compare .what{grid-column:1 / -1;color:var(--muted);font-size:.9375rem}
.note{margin:0;font-size:.875rem;color:var(--muted)}
.plan-h{display:grid;gap:8px;border-top:3px solid var(--rail);padding-top:20px}
.plan-h.pick{border-top-color:var(--seal)}
.cost{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin:0;background:var(--surface);box-shadow:var(--shadow);border-radius:12px;overflow:hidden}
.cost div{padding:12px 14px;border-right:1px solid var(--line)}
.cost div:last-child{border-right:0;background:var(--rail-soft)}
.cost dt{font-size:.75rem;color:var(--muted)}
.cost dd{margin:2px 0 0;font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
.cost dd small{display:block;font-weight:400;font-size:.75rem;color:var(--muted)}
.cost div:last-child dd{font-family:var(--font-d);font-size:1.125rem}
.cost div:last-child dd small{font-family:var(--font)}
.book{background:var(--surface);box-shadow:var(--shadow);border-radius:12px;padding:20px clamp(16px,4vw,28px);display:grid;gap:12px}
.book h4{margin:0;font-size:1rem}
.book ol{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.book label{display:grid;grid-template-columns:24px minmax(0,1fr);gap:12px;align-items:start;cursor:pointer}
.book input{width:20px;height:20px;margin:4px 0 0;accent-color:var(--rail)}
.book b{display:block}
.book span{color:var(--muted);font-size:.9375rem}
.book input:checked + div b{text-decoration:line-through;color:var(--muted)}
.tl{list-style:none;margin:0;padding:0;display:grid}
.tl li{display:grid;grid-template-columns:5.5rem minmax(0,1fr);gap:0 16px}
.tl .t{font-weight:700;font-variant-numeric:tabular-nums;color:var(--muted);padding-top:2px;line-height:1.4}
.tl .t small{display:block;font-weight:400;font-size:.8125rem}
.tl .b{border-left:2px solid var(--line);padding:0 0 26px 20px;position:relative}
.tl .b::before{content:"";position:absolute;left:-6px;top:8px;width:10px;height:10px;border-radius:50%;background:var(--paper);border:2px solid var(--line)}
.tl li:last-child .b{padding-bottom:0}
.tl .b h4{margin:0;font-size:1.0625rem;line-height:1.5}
.tl .b p{margin:4px 0 0}
.tl .zh{color:var(--muted);font-size:.875rem;font-weight:400;margin-left:4px}
.tl li.key .t{color:var(--seal)}
.tl li.key .b::before{background:var(--seal);border-color:var(--seal)}
.links{display:inline-flex;gap:10px;margin-left:8px;font-size:.8125rem;font-weight:400;white-space:nowrap}
.links a{text-decoration:none}
.links a.xhs{color:var(--seal)}
.links a::before{content:"→ "}
.aside{background:var(--rail-soft);border-radius:12px;padding:20px clamp(16px,4vw,24px);display:grid;gap:8px}
.aside h4{margin:0;font-size:1rem}
.aside p,.aside ul{margin:0}
.aside ul{padding-left:1.2em;display:grid;gap:6px}
.same{margin:0;padding:16px 20px;border-left:3px solid var(--line);color:var(--muted)}
.xlist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 24px}
.xlist li{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);align-items:baseline}
.xlist .kw{font-weight:700}
.xlist .kw small{display:block;font-weight:400;color:var(--muted);font-size:.8125rem}
.xlist .go{display:flex;gap:10px;font-size:.8125rem;white-space:nowrap}
.xlist .go a{text-decoration:none}
.xlist .go a.app{color:var(--seal);font-weight:700}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0}
.facts div{border-top:2px solid var(--rail);padding-top:12px}
.facts dt{font-weight:700}
.facts dd{margin:4px 0 0;color:var(--muted);font-size:.9375rem}
.facts .big{display:block;font-family:var(--font-d);font-weight:800;font-size:1.75rem;color:var(--ink);line-height:1.3}
.back{font-size:.875rem;margin:0}
footer{font-size:.8125rem;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;display:grid;gap:8px}
footer p{margin:0}
footer ul{margin:0;padding-left:1.2em}
@media (max-width:560px){
  .cost{grid-template-columns:repeat(2,minmax(0,1fr))}
  .cost div{border-bottom:1px solid var(--line)}
  .cost div:nth-child(2n){border-right:0}
  .cost div:last-child{grid-column:1 / -1;border-bottom:0}
  .xlist{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:480px){
  .tl li{grid-template-columns:4.4rem minmax(0,1fr);gap:0 12px}
  .tl .b{padding-left:16px}
  .facts{grid-template-columns:minmax(0,1fr)}
}
"""

JS = r"""
(function(){
  var KEY = "suzhou-book-";
  document.querySelectorAll('.book input[type=checkbox]').forEach(function(cb){
    try { cb.checked = localStorage.getItem(KEY + cb.dataset.k) === "1"; } catch(e) {}
    cb.addEventListener('change', function(){
      try { localStorage.setItem(KEY + cb.dataset.k, cb.checked ? "1" : "0"); } catch(e) {}
    });
  });
  var mobile = /Android|iPhone|iPad|iPod|HarmonyOS/i.test(navigator.userAgent);
  var web = function(k){ return "https://www.xiaohongshu.com/search_result?keyword=" + encodeURIComponent(k); };
  var app = function(k){ return "xhsdiscover://search/result?keyword=" + encodeURIComponent(k); };
  document.querySelectorAll('a.xhs[data-kw]').forEach(function(a){
    var k = a.dataset.kw;
    if (mobile) { a.href = app(k); a.removeAttribute('target'); } else { a.href = web(k); }
  });
  document.querySelectorAll('a.app[data-app]').forEach(function(a){
    var k = a.dataset.app;
    if (mobile) { a.href = app(k); } else { a.href = web(k); a.target = "_blank"; a.rel = "noopener"; }
  });
})();
"""


def page(L):
    fam, fd, f, brk = FONTS[L]
    css = CSS.replace("@FONTD@", fd).replace("@FONT@", f).replace("@BREAK@", brk)
    g = lambda k: tx(T[k], L)
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{tx(t, L)}</a></li>' for u, t in SOURCES)
    body = f"""<main>
<div>
  <p class="top"><a href="./">{g("top")}</a>{g("other")}</p>
  <header>
    <h1>{g("h1")}</h1>
    <p class="when">{g("when")}</p>
    <p class="lead">{g("lead1")}</p>
    <p class="lead">{g("lead2")}</p>
    <p class="lead">{g("hotel")} {a_links("苏州 泊云居酒店", "泊云居 苏州", L)}</p>
  </header>
</div>
<section aria-labelledby="pick-h">
  <h2 id="pick-h">{g("pick_h")}<small>{g("pick_s")}</small></h2>
  {render_compare(L)}
  <p class="note">{g("pick_note")}</p>
</section>
<section aria-labelledby="arr-h">
  <h2 id="arr-h">{g("arr_h")}</h2>
  {render_items(T["arr"], L)}
  {render_book(T["allbook"], L, g("allbook_t"))}
</section>
{"".join(render_plan(p, L) for p in PLANS)}
<section id="night" aria-labelledby="night-h">
  <h2 id="night-h">{g("night_h")}<small>{g("night_s")}</small></h2>
  {render_items(NIGHT, L)}
  <div class="aside"><p>{g("night_note")}</p></div>
</section>
<section id="xhs" aria-labelledby="x-h">
  <h2 id="x-h">{g("x_h")}<small>{g("x_s")}</small></h2>
  <p class="note">{g("x_note")}</p>
  {render_xhs(L)}
</section>
<section aria-labelledby="wear-h">
  <h2 id="wear-h">{g("wear_h")}</h2>
  <dl class="facts">{g("wear")}</dl>
</section>
<footer>
  <p>{g("foot")}</p>
  <ul>{src}</ul>
</footer>
</main>"""
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{g("title")}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fam}&display=swap">
<style>
/* Hallmark · page: Suzhou 1-night trip for two, 4 plans · tone: utilitarian timeline · tokens shared with index/ja/ko · generated by make_suzhou.py */
{css}
</style>
</head>
<body>
{body}
<script>{JS}</script>
</body>
</html>
"""


if __name__ == "__main__":
    for L in LANGS:
        out = HERE / f"suzhou-{L}.html"
        out.write_text(page(L), encoding="utf-8", newline="\n")
        print("wrote", out.name)
