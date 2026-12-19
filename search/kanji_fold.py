"""Kanji / width folding shared by the index build and the query side (one function: fold()).

fold(text) maps old character forms (kyuujitai) to the modern ones (戰->戦, 聯->連, 團->団 ...) and full-width ASCII letters/digits to half-width.
Every mapping is one character to one character, so offsets in folded text are valid offsets in the original (snippets, mention starts).
Apply the same function to indexed text and to query strings. Extend PAIRS (pairs of old+new, space separated) when a form is missing.
"""
PAIRS = """
戰戦 聯連 團団 國国 鐵鉄 獨独 擊撃 步歩 彈弾 輕軽 據拠 會会 實実 對対 區区 圖図 爲為 號号 參参 將将 變変 鬪闘 學学 體体 舊旧 發発 總総 營営
師師 臺台 臟臓 邊辺 邉辺 濱浜 澤沢 驛駅 轉転 兩両 兵兵 價価 氣気 內内 默黙 寫写 寶宝 專専 讓譲 讀読 謠謡 證証 譯訳 譽誉 觀観 觸触 訣決
點点 當当 黨党 齋斎 齊斉 劍剣 劑剤 勞労 勳勲 勵励 勸勧 勢勢 續続 經経 絲糸 綠緑 緖緒 緣縁 縣県 繫繋 繪絵 繼継 纖繊 罐缶 羣群 聲声
聰聡 聽聴 腦脳 臨臨 與与 舉挙 藝芸 莊荘 藏蔵 處処 蟲虫 螢蛍 衞衛 襃褒 覺覚 覽覧 觀観 說説 調調 譜譜 賴頼 贊賛 蹟跡 軆体 輛両 輿輿
辭辞 遞逓 遲遅 遷遷 鄕郷 醉酔 醫医 釀醸 鋪舗 鑄鋳 鑛鉱 鑑鑑 閃閃 關関 阪阪 陷陥 陸陸 隱隠 隨随 險険 雜雑 靈霊 靜静 顯顕
顏顔 類類 飜翻 飮飲 餘余 館館 髓髄 鬥闘 鹽塩 麥麦 黃黄 黑黒 齡齢 龍竜 龜亀 搔掻 插挿 揭掲 搆構 摑掴 擔担 擧挙 擴拡 攝摂 攜携 敍叙
敕勅 斷断 於於 晝昼 晴晴 暫暫 曉暁 曆暦 曾曽 朗朗 條条 棧桟 棗棗 榮栄 槪概 樂楽 樞枢 樣様 橫横 檢検 櫻桜 權権 欄欄 歐欧 歡歓 歲歳
歷歴 歸帰 殘残 殼殻 毆殴 每毎 氷氷 汎汎 污汚 渴渇 溫温 溪渓 滯滞 滿満 潛潜 澁渋 澀渋 濕湿 濟済 濤涛 瀧滝 灣湾 焰炎 燒焼 燈灯
營営 爐炉 犧犠 狀状 猛猛 獸獣 獵猟 獻献 瑤瑤 產産 畫画 畢畢 異異 當当 瘦痩 癡痴 皋皋 盜盗 盡尽 眞真 碎砕 祕秘 祿禄 禮礼 禪禅
禍禍 稅税 稱称 稻稲 穗穂 穩穏 突突 竊窃 籠篭 粹粋 糧糧 紘紘 紐紐 絕絶 絡絡 綜綜 綱綱 緊緊 練練 締締 縱縦 縮縮 總総 繩縄 缺欠 翌翌
聖聖 肅粛 脅脅 膽胆 與与 艦艦 莖茎 薰薫 藥薬 蘆芦 虛虚 蠶蚕 衆衆 裝装 襲襲 見見 觀観 訂訂 詞詞 誌誌 說説 謀謀 譯訳 豫予 貳弐
貸貸 賣売 贈贈 趨趨 躍躍 軀躯 輯輯 輸輸 轄轄 農農 逸逸 遙遥 遠遠 遺遺 郎郎 酒酒 醬醤 釋釈 鈴鈴 鉢鉢 鍊錬 鎭鎮 鎖鎖 鏡鏡 閒間
閱閲 陣陣 陳陳 隊隊 雙双 雞鶏 難難 霸覇 靑青 韓韓 頂頂 頰頬 頸頸 頻頻 顧顧 飜翻 饗饗 驅駆 驗験 驚驚 髮髪 麗麗 麵麺 黃黄 點点 齋斎
竝並 并并 拜拝 拔抜 捨捨 揚揚 撥撥 擇択 擬擬 攻攻 敎教 敗敗 數数 斃斃 斡斡 暗暗 曝曝 枯枯 柵柵 桑桑 梅梅 條条 椿椿 楊楊 榊榊 檜檜
毒毒 洩洩 涉渉 淚涙 淨浄 渡渡 渚渚 湊湊 溝溝 滑滑 漑漑 漢漢 潑溌 澤沢 瀨瀬 灌灌 炮砲 烟煙 煉練 燦燦 營営 爭争 牀床 犬犬 狹狭 狽狽
獎奨 瓜瓜 甁瓶 甕甕 甦甦 畝畝 畠畠 疊畳 疎疎 瘍瘍 癒癒 盃杯 盜盗 瞭瞭 礦鉱 礙碍 稗稗 稿稿 穀穀 窗窓 竈竃 筆筆 箇個
範範 簡簡 籬籬 粧粧 絆絆 綺綺 緋緋 羅羅 翅翅 耻恥 聘聘 脇脇 臺台 舘館 荊荊 莓苺 菓菓 蔭蔭 蕃蕃 薩薩 薪薪 蛋蛋 蝕蝕 蠅蠅 襟襟 覘覘
覆覆 訊訊 訝訝 詣詣 誠誠 誘誘 課課 諜諜 謝謝 豐豊 貌貌 賑賑 賓賓 賜賜 贅贅 趙趙 跡跡 蹂蹂 軈軈 轟轟 迄迄 迪迪 遽遽 邏邏 酬酬 醜醜
釘釘 鉾鉾 銃銃 銳鋭 鋒鋒 鋼鋼 錄録 錢銭 錆錆 鍛鍛 鎌鎌 鐘鐘 鑒鑑 閥閥 闖闖 隧隧 隙隙 隴隴 靖靖 韻韻 頒頒 預預 頗頗 顚顛 餌餌
饒饒 驒驒 髏髏 魔魔 鯨鯨 鳩鳩 鶴鶴 麻麻 黙黙 齎齎 乘乗 亂乱 佛仏 來来 僞偽 傳伝 傷傷 價価 儉倹 償償 兒児 兇凶 內内 凾函 劃画 劔剣
勤勤 匣匣 卽即 卻却 厭厭 參参 叢叢 吳呉 呑呑 咀咀 單単 嚴厳 囘回 圍囲 圓円 圈圏 埀垂 堅堅 墮堕 墳墳 壓圧 壞壊 壤壌 壯壮 壹壱 壽寿
奧奥 奬奨 姸妍 孃嬢 寢寝 寬寛 寮寮 尙尚 屆届 屬属 巖巌 帶帯 幷并 廢廃 廣広 廳庁 彌弥 彥彦 從従 徠来 德徳 徵徴 憐憐 應応 懷懐 懲懲
戲戯 戶戸 扱扱 拂払 拵拵 挾挟 揮揮 搜捜 搖揺 摺摺 敵敵 旣既 昇昇 晉晋 曠曠 會会 枡枡 條条 松松 柄柄 查査 桝枡 橋橋 櫓櫓 歷歴 殘残
毀毀 氣気 污汚 沈沈 淺浅 渠渠 溜溜 漲漲 潤潤 濃濃 濱浜 瀕瀕 灰灰 烏烏 熱熱 燻燻 猪猪 獲獲 珍珍 琉琉 甲甲 畏畏 疆疆 瘠瘠
""".split()
FOLD = {}
for _p in PAIRS:
    if len(_p) == 2 and _p[0] != _p[1]:
        FOLD[_p[0]] = _p[1]
# full-width ASCII (！..～ U+FF01-FF5E) and the ideographic space -> half-width
for _c in range(0xFF01, 0xFF5F):
    FOLD[chr(_c)] = chr(_c - 0xFEE0)
FOLD["\u3000"] = " "
_TABLE = str.maketrans(FOLD)


def fold(text):
    """Old->new kanji forms and full-width ASCII -> half-width, one char to one char (offsets preserved). None -> None."""
    return text.translate(_TABLE) if text else text
