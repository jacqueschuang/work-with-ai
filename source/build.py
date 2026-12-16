import json,html,re
import os;P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
SEL='<i></i><i></i><i></i><i></i>'
D=[]
def s(t,m,cam,body,note,tone='l',scrim='left',cls=''):D.append(dict(t=t,m=m,cam=cam,body=body,note=note.strip(),tone=tone,scrim=scrim,cls=cls))
def c(t,pal,side,up,back,look=2,ahead=14,shift=.2,**k):return dict(t=t,pal=pal,side=side,up=up,back=back,look=look,ahead=ahead,shift=shift,fov=k.pop('fov',38),fog=k.pop('fog',.0042),mist=k.pop('mist',0),morph=k.pop('morph',1),night=k.pop('night',0),**k)
INTRO=dict(t=0,f=.03,pal='paper',side=0,up=150,back=1,look=0,ahead=0,shift=0,fov=38,fog=.001,mist=0,morph=0,night=0,ov=1,ox=12,oz=88,oh=520,ob=.5,os=0)

s('封面',.7,c(.015,'morning',-7,4.2,15,3.2,14,.14),'''<div class="cv"><h1>AI 賦能的<br>設計工作流</h1><p class="sub">以 Claude Code 為例</p><p class="by">Jacques · 設計部內部分享 · 2026 年 12 月</p></div>''','''
（等開場動畫跑完再開口。）
一張白紙、一條線，線上繞了一個圈。現在它變成一條路，今天我們就沿著它走一趟。這份簡報本身，就是我用 Claude Code 做出來的。
今天大約 28 分鐘。我不教按鍵，我想帶大家走一條路：從需求到交付，AI 可以在哪裡幫忙，哪裡一定要我們自己決定。
下面這條高度圖，做 Off-road 的同事應該很眼熟：就是我用 Claude Code 設計的 Dynamic Performance 元件，今天拿來當進度條。''')

s('為什麼是現在',1,c(.065,'morning',-9,3,9,2.4,6,.22),'''<div class="col"><h2>參與開發的設計師，<br>一年內翻倍</h2><div class="big"><s>21%</s><svg width="130" height="50" viewBox="0 0 130 50"><path d="M4 25H120M100 6l21 19-21 19" fill="none" stroke="currentColor" stroke-width="7"/></svg><b>41%</b></div><div class="two" data-b="1"><div><b>54%</b><span>說最大的阻礙是輸出品質</span></div><div><b>50%</b><span>說是隱私與資安</span></div></div><p class="src">資料：Figma 2026 AI report；NN/g AI in UX survey 2026</p></div>''','''
Figma 今年的 AI 報告：參與開發工作的設計師，一年內從 21% 變成 41%。反過來，做設計工作的開發者也從 44% 升到 60%。兩邊都在往中間走。
[下一步] 但是 NN/g 今年的調查也說，大家卡住的原因第一是輸出品質，54%；第二是隱私與資安，50%。
所以問題已經不是要不要用，而是怎麼用，品質才守得住。這就是今天的重點。''')

s('今天的路線',.5,dict(t=.065,f=.065,pal='morning',side=0,up=20,back=10,look=0,ahead=0,shift=.3,fov=42,fog=.0011,mist=0,morph=1,night=0,ov=1,ox=60,oz=-150,oh=360,ob=330,os=260),'''<div class="col n"><h2>今天的路線</h2><ol class="rt"><li><b>出發前</b><span>把 AI 當隊友，選對工具</span><em>5 分</em></li><li><b>六個路標</b><span>推薦的協作步驟</span><em>9 分</em></li><li><b>實際開一次</b><span>Off-road 專案：好的、要改的</span><em>11 分</em></li><li><b>換你上路</b><span>守則與第一週任務</span><em>4 分</em></li></ol></div>''','''
四段路。先花幾分鐘換一個心態，接著是六個步驟，這是目前業界建議的做法，我整理成我們用得上的版本。第三段是我自己的 Off-road 專案，會講做得好的，也會講我踩的坑。最後是大家下週就可以開始的事。''')

s('心智模型',1.1,c(.125,'morning',-5.5,2.8,9.5,2,4,.2),'''<div class="col"><h2 class="xl">它很會開車，<br>但沒看過<br>你的地圖。</h2><p class="ld" data-b="1">它不知道上週會議決定了什麼、哪個元件已經停用、<br>Jeep 的圖示要用 Outline 版。這些，要有人告訴它。</p></div>''','''
我建議大家這樣想：AI 是一位很會開車的新隊友。技術很好、不會累，但第一天報到，沒看過我們的地圖。
[下一步] 它不知道上週會議的決議，不知道 Jeep 要用線條版圖示。這些都是我真的要告訴它的事。
Anthropic 自己的文件也是這樣講：只要寫下 AI 自己查不到的資訊。所以設計師最有價值的輸入不是漂亮的 prompt，是脈絡。''')

s('選對工具',1.3,c(.165,'noon',-7,6,13,2,18,.0),'''<div class="wide"><h2>三種狀況，三種工具</h2><table class="tb"><tr><th>想清楚</th><td><b>Claude 對話、Projects</b></td><td>整理會議、比較競品、文案初稿</td></tr><tr data-b="1"><th>畫出來</th><td><b>Figma ＋ Figma MCP</b></td><td>用元件庫改稿、補狀態、批次整理</td></tr><tr data-b="2"><th>動起來</th><td><b>Claude Code</b></td><td>可操作的原型、跨檔案檢查、重複流程</td></tr></table><p class="ft" data-b="3">MCP 是接頭：讓 Claude 直接讀寫你的 Figma，不用截圖、不用複製貼上。</p></div>''','''
工具很多，但設計師的情境大概是三種。想清楚的時候，用對話就好。
[下一步] 要動到畫面，就用 Figma MCP，讓 AI 用我們真正的元件來畫，而不是自己發明。
[下一步] 需要真的會動、或要一次檢查很多檔案，就用 Claude Code。
[下一步] 這裡的關鍵字是 MCP，把它想成接頭。接上以後 Claude 可以直接讀寫 Figma 檔案。我的 Off-road 專案幾乎都是「Claude Code 加 Figma MCP」這個組合。
補充：要寫入 Figma，帳號方案和檔案編輯權限都要對，有問題先問管理員。''',scrim='full')

s('六個路標',.8,dict(t=.17,f=.17,pal='noon',side=0,up=20,back=10,look=0,ahead=0,shift=.2,fov=44,fog=.0016,mist=0,morph=1,night=0,ov=1,ox=12,oz=-4,oh=150,ob=118,os=34),'''<div class="col n"><h2>六個路標，<br>走完再繞回來</h2><ol class="six"><li>給脈絡</li><li>讀懂問題</li><li>發散方案</li><li>動手製作</li><li>驗證</li><li>交接，寫回地圖</li></ol></div>''','''
這是推薦的六個步驟。它綜合了 Figma 給設計師的指南、Anthropic 的 Claude Code 最佳實務，還有我自己這兩週的經驗，不是某一家的標準答案。
大家看路線，它在這裡繞了一整圈。六個步驟不是做完就結束：第六步把學到的東西寫回地圖，下一輪就從更好的第一步出發。
看起來跟平常的設計流程很像，差別在每一步都要分清楚：AI 做什麼、你決定什麼。
接下來一站一站走。每一站我都會放一個我專案裡真的用過的例子。''')

def step(n,t,h,tool,ai,you,card,note,cam,scrim='left'):
    s(f'路標 {n}：{t}',1.2,cam,f'''<div class="st"><div class="l"><p class="nm"><b>{n}</b>{t}</p><h2>{h}</h2><dl><dt>AI 做</dt><dd>{ai}</dd><dt class="y">你決定</dt><dd>{you}</dd></dl><p class="tl">工具：{tool}</p></div><div class="r" data-b="1">{card}</div></div>''',note,scrim=scrim)
Q=lambda me,ai='',lab='Off-road 專案的真實對話':f'<div class="cd"><p class="lb">{lab}</p><div class="me">{me}</div>'+(f'<div class="ai"><b>Claude</b>{ai}</div>' if ai else '')+'</div>'
step(1,'給脈絡','先給地圖，<br>再請它開車','CLAUDE.md、Figma MCP','每次開工自動讀規則檔，並直接讀取 Figma 元件庫。','哪些事 AI 自己查不到：會議決議、禁區、「完成」的定義。',
'''<div class="cd fl"><p class="lb">CLAUDE.md（用我實際下過的指令整理）</p><ul><li>元件用 Master UI-Kit，找不到才另外設計</li><li>Layout 依照 HeroPages，畫板 375 × 812</li><li>Jeep 的圖示一律用 Outline 版</li><li>不覆蓋現有設計，在下方另開一版</li><li>完成前逐張截圖，列出沒檢查的畫面</li></ul></div>''','''
第一站，給脈絡。在專案資料夾放一個叫 CLAUDE.md 的文字檔，Claude Code 每次開工都會自己先讀。
[下一步] 右邊這五條，每一條都是我在 Off-road 專案真的講過的話。寫進檔案，就不用每次重講。
提醒一點：不要寫長。官方的建議是只寫 AI 自己查不到的，檔案太長，重要的那一行反而會被淹沒。''',c(.233,'noon',-5.5,4.6,14,2.6,10,.04))
step(2,'讀懂問題','把原始素材<br>整包給它讀','Claude 對話、Claude Code','讀 PRD、操作錄影和會議紀錄，對照現有流程，找出缺口。','抽查原始來源。查不到的，列成待確認問題，不要讓它猜。',
Q('PRD 中有提到難易度範圍嗎？從影片中看起來是 1-9','PRD 沒有提到範圍。影片裡刻度線確實是 9 條，但位置比較像 0–10 的軌道。<br>沒辦法 100% 確定，建議請 PM 或開發確認。'),'''
第二站，讀懂問題。AI 最划算的用途之一，就是把我們沒時間讀完的東西讀完。
[下一步] 這是真實的對話。我看影片覺得難度是 1 到 9，它去查 PRD，說沒有寫；再放大影片量刻度，說比較像 0 到 10，但不能確定，請我去問。
我最喜歡的就是「沒辦法確定」這句。好的協作不是它什麼都知道，是它願意說不知道。大家在指令裡可以直接要求：不確定的請列出來。''',c(.293,'noon',-5.5,4.6,14,2.6,10,.04))
step(3,'發散方案','一次要三個，<br>再問取捨','Claude Code ＋ Figma MCP、Claude Design','快速產出不同方向，說明各自的優缺點與平台慣例。','選哪一個，以及為什麼。這是設計師的工作。',
Q('提供首頁 Off-road widget 的設計方案至少三個。<hr>B, C 都繼續細修')+Q('這裡改用 Wheel 來調整難易度你覺得如何？','可行，但不建議當主要方式：看不出「由易到難」，也比較佔空間。'),'''
第三站，發散。AI 做一個方案和做三個方案，對我們來說時間差不多，所以不要只要一個。
[下一步] 首頁的 widget，我要求至少三個方案，然後留下 B 和 C 繼續改。
下面這個例子是問它意見。我想用滾輪選難度，它說可以，但不建議，還講了理由。後來我把滑桿和滾輪兩個版本都做出來，放在一起比較。
它負責把選項攤開，選哪一個是我們的責任。''',c(.353,'noon',-5,5.2,14,2.4,10,.04))
step(4,'動手製作','用真的元件，<br>一次改一件事','Claude Code ＋ Figma MCP；需要真實互動時做程式原型','用元件庫組畫面、補齊空狀態與錯誤狀態，或把 frame 變成可操作的原型。','互動合不合理，細節到不到位。',
'''<div class="ph one"><img src="img/c.jpg?v=20261216" alt="Dynamic Performance 畫面：高度曲線上有車輛標記"></div>'''+Q('不要使用 Sliderbar 的方式呈現車輛在 Altitude line 上的移動。請思考其他方式。','車輛標記直接放在曲線上，可以拖曳，也可以點圖表上任一點。'),'''
第四站，動手做。兩個原則：第一，指定用真的元件庫，貼 Figma 連結給它。第二，一次改一件事，比較容易看出對錯。
[下一步] 這個例子，我只說了不要什麼，然後請它想其他方式。它提出把車子直接放在高度曲線上，可以拖、也可以點。這就是你們在畫面下方看到的進度條。
什麼時候該離開 Figma、做成程式原型？當有人問「那資料是空的時候會怎樣」，靜態稿答不出來的時候。''',c(.413,'noon',-5.5,4.6,14,2.6,10,.04))
step(5,'驗證','沒有證據，<br>就不算完成','截圖、檢查清單、第二個 AI','自己截圖、比對規格，回報改了什麼、沒檢查什麼。','親眼看過關鍵畫面。好不好用、像不像我們的品牌，由你判斷。',
'''<div class="cd fl ck"><p class="lb">請它在說「完成」之前回報</p><ul><li>每張改過的畫面，附上截圖</li><li>哪些地方沒有用到元件庫</li><li>文字對比與觸控尺寸</li><li>有哪些狀態還沒畫</li><li>哪些部分沒有檢查</li></ul></div>''','''
第五站，驗證，也是最容易跳過的一站。AI 看起來做完就會停下來，如果沒有給它檢查的方法，那檢查的人就是你。
[下一步] 所以在說完成之前，請它交這五樣東西。最重要的是最後一項：哪些沒有檢查。
看截圖比自己重新檢查快很多。但是「好不好用」這種判斷，截圖是看不出來的，還是要我們自己來。''',c(.473,'gold',-5.5,4.4,14,2.6,10,.04))
step(6,'交接，寫回地圖','把學到的<br>寫回地圖','CLAUDE.md、Skills、Figma、Notion','起草交付說明、待確認問題和改版紀錄。','用自己的語氣送出，並決定哪些經驗值得留下來。',
'''<div class="cd fl wb"><p class="lb">下次不要再講一次</p><dl><dt>糾正兩次</dt><dd>寫進 CLAUDE.md</dd><dt>重複做的流程</dt><dd>做成 skill，全組共用</dd><dt>絕對不能出錯</dt><dd>設成 hook，由系統強制執行</dd></dl></div>''','''
最後一站，也是繞回第一站的地方。交付物大家都會做，我想強調的是「寫回地圖」。
[下一步] 我的判斷方法很簡單：同一件事糾正過兩次，就寫進 CLAUDE.md。一直重複的流程，做成 skill，像食譜一樣，全組都能用。絕對不能出錯的，不要靠拜託，設成 hook，讓系統強制執行。
這一步做了，第二個專案才會比第一個快。''',c(.533,'gold',-6,3.6,12,2.6,8,.04))

s('方向盤',.9,c(.585,'gold',3.4,2.5,6.5,2,10,.0,fov=44),'''<div class="wide"><h2>方向盤在誰手上</h2><div class="vs"><div><h3>交給 AI</h3><ul><li>讀完大量素材</li><li>產生變體與狀態</li><li>批次替換與檢查</li><li>文字和程式的初稿</li></ul></div><div class="me2" data-b="1"><h3>設計師留著</h3><ul><li>定義要解決的問題</li><li>取捨與優先順序</li><li>品牌與體驗的判斷</li><li>為結果負責</li></ul></div></div></div>''','''
我們剛好繞完一圈，回到起點。把六站收成一張圖：左邊這些，AI 又快又穩。
[下一步] 右邊這些，再忙都不要交出去。
Figma 的報告裡，九成的人說有了 AI 以後，設計跟以前一樣重要，甚至更重要。做東西變便宜了，判斷要做什麼，就變貴了。''',scrim='full')

s('Off-road 專案',1.1,c(.625,'gold',-5,2.4,8,2,5,.2),'''<div class="col"><p class="kk">實際開一次</p><h2>Jeep Off-road，<br>兩週的真實紀錄</h2><div class="nums"><div><b>72</b><span>則我下的指令</span></div><div><b>339</b><span>次 Figma 操作</span></div><div><b>122</b><span>次截圖檢查</span></div></div><p class="src" data-b="1">11/30–12/11，同一個 Claude Code 工作階段的紀錄。任務：把 GMA 版的 Off-Road 功能，改成 Space app 的設計。</p></div>''','''
第三段，我的專案。任務是把 GMA 版 app 的 Off-Road 功能，改成 Space app 的設計，用我們的元件庫、套 Jeep 樣式。
這三個數字是從我的 Claude Code 紀錄直接算出來的：72 則指令，換來 339 次 Figma 操作，加上 122 次截圖檢查。
[下一步] 時間是 11 月 30 日到 12 月 11 日。接下來我先講三件做得好的，再講四件我應該改的。''')

s('做得好 1：給原始素材',1.1,c(.665,'gold',-6,4.4,13,2.4,9,.04),'''<div class="st"><div class="l"><p class="nm g"><b>✓</b>做得好</p><h2>給它看影片，<br>不只給描述</h2><p class="ld">兩支操作錄影，加上一份技術文件，<br>Claude 自己找出我流程圖畫錯的地方。</p></div><div class="r" data-b="1"><div class="fx"><p class="lb">原本的流程圖</p><div><span>點路線</span><i></i><span>Dynamic performance</span></div><p class="lb">看過影片後</p><div><span>點路線</span><i></i><span class="hi">Trail details 抽屜</span><i></i><span>Dynamic performance</span></div><div class="bn"><b>53</b><span>張 Space 版 mockups<br>跟著修正後的流程一次畫完</span></div></div></div></div>''','''
第一件做得好的：我給的是原始素材，不是我的轉述。
我丟了兩支 GMA app 的操作錄影，請它對照之前畫的流程圖。
[下一步] 它發現原本畫錯了：點路線之後不是直接進 Dynamic Performance，中間會先開一個 Trail details 抽屜。它也補上了兩個我們漏掉的狀態。
流程改對之後，再一次畫出 53 張畫面。順序很重要：先把流程弄對，再大量產出。反過來就是 53 張錯的。''')

s('做得好 2：一直問為什麼',1.2,c(.70,'gold',-6.5,2.8,10,2.4,7,.02),'''<div class="st"><div class="l"><p class="nm g"><b>✓</b>做得好</p><h2>一直問它<br>「為什麼」</h2><p class="ld" data-b="2">問了才知道：有些設計有道理，<br>有些只是順手填的。</p></div><div class="r">'''+Q('將首頁 widget 中的 map view 移除的考量是？','終生最佳成績可能來自三趟不同的行程，放任何一張地圖都會誤導。')+'<div data-b="1">'+Q('為什麼會需要多「Logged on every drive」這行說明？','元件本來就有這個位置，我就順手填了一句，沒有另外判斷需不需要。','')+'''</div></div></div>''','''
第二件：我一直問它為什麼。
第一題，它為什麼把首頁的地圖拿掉？它的理由很好：卡片顯示的是終生最佳成績，可能來自三趟不同的路線，放任何一張地圖都會誤導使用者。這個判斷我接受。
[下一步] 第二題，為什麼多這一行說明？它很誠實：元件本來就有這個位置，我就順手填了，沒有判斷需不需要。
[下一步] 這就是重點。兩個設計看起來一樣完整，一個有道理，一個沒有。不問就分不出來。所以 design review 的習慣，對 AI 更要保留。''')

s('做得好 3：批次苦工',1.1,c(.735,'dusk',6,3,11,2.4,8,.0),'''<div class="wide"><p class="nm g"><b>✓</b>做得好</p><h2>最划算的是苦工</h2><div class="lo"><div><b>167</b><span>個圖示確認為 Outline 版，<br>其中 109 個由它替換</span></div><div data-b="1"><b>14</b><span>個設計檔的元件更新影響，<br>篩到剩 27 個畫面要確認</span></div><div data-b="2"><b>1</b><span>個畫面先試修，發現字型跑版，<br>就停下來不批次改</span></div></div></div>''','''
第三件，最划算的其實是苦工。
Jeep 要用 Outline 圖示，它把 167 個圖示全部對過，換掉 109 個。很多藏在元件裡面，人工很容易漏。
[下一步] 另一個案子，元件庫更新，我要知道哪些畫面會壞掉。它掃了 14 個設計檔，篩到剩 27 個畫面需要人看。
[下一步] 但更重要的是這個 1。我沒有讓它直接全部修，先試修一個。結果發現它那邊沒有 Stellantis UI 字型，改了會跑版。因為只試一個，停下來就好，沒有災情。批次之前，永遠先試一個。''',tone='d',scrim='full')

s('一個元件的六輪修改',1.3,c(.77,'dusk',-7,3.2,12,2.4,8,.0),'''<div class="wide it"><h2>同一個元件，改了六輪</h2><div class="sh"><figure><div class="ph"><img src="img/a.jpg?v=20261216" alt="初版：箭頭在圖表兩側"></div><figcaption><b>A</b>箭頭在圖表兩側</figcaption></figure><figure data-b="1"><div class="ph"><img src="img/b.jpg?v=20261216" alt="比較版：三個數值並排"></div><figcaption><b>B</b>三個數值並排</figcaption></figure><figure data-b="2"><div class="ph"><img src="img/c.jpg?v=20261216" alt="目前版：箭頭移到下方"></div><figcaption><b>C</b>箭頭移到下方，座標置中</figcaption></figure><p class="sd" data-b="3">每一輪都變好。<br>但有些來回，<br>本來可以省掉。</p></div></div>''','''
這是 Dynamic Performance 元件，同一天改了六輪。
A，左右箭頭在圖表兩側，高度自己一行。
[下一步] B，我請它另外做一個比較版，把三個數值排在一起，變成三個對等的指標。
[下一步] C，箭頭移到下面，座標放中間，圖表就可以拉到整個寬度。這是目前的版本。
[下一步] 每一輪都有變好，速度也很快。但是回頭看：箭頭我先叫它放進圖表，後來又叫它移出來。有些來回是設計探索，有些只是我沒有先想清楚。這就帶到下一段：我可以怎麼做得更好。''',tone='d',scrim='full')

s('可以更好',.4,c(.805,'night',-4.5,3.4,12,2.2,14,.14,night=1,fog=.006),'''<div class="col"><h2 class="xl">可以更好的，<br>都不是它開得<br>不夠快。</h2><p class="ld" data-b="1">是我沒有先把路照亮。</p></div>''','''
天黑了。開夜路的時候，問題通常不是車不夠快，是看不清楚路。
[下一步] 我回頭看這兩週的紀錄，找到四件可以改的事。四件都跟 AI 的能力無關，是我給它的條件不夠。''',tone='d')

def better(n,t,h,was,now,note,cam):
    s(f'可以更好 {n}：{t}',1.1,cam,f'''<div class="bt2"><h2>{h}</h2><div class="pair"><div><h3>這次</h3>{was}</div><div class="nw" data-b="1"><h3>下次</h3>{now}</div></div></div>''',note,tone='d',scrim='full')
better(1,'重複的規則','同一份元件庫連結，<br>我貼了 7 次','<p class="bg7">7<small>次貼上 Master UI-Kit 連結</small></p><p>Layout 規則也貼了 3 次。專案資料夾裡沒有任何規則檔。</p>','<p class="q">把連結和規則寫進 CLAUDE.md，<br>每次自動生效。</p><p>圖示用 Outline、不覆蓋原稿、畫板尺寸，也一起寫進去。</p>','''
第一件。同一份元件庫的連結，我在 72 則指令裡貼了 7 次，Layout 規則貼了 3 次。我檢查過，我的專案資料夾裡一個規則檔都沒有。
也就是說，我剛剛教大家的第一步，我自己沒有做。
[下一步] 下次，開工前十分鐘先寫 CLAUDE.md，這些都只講一次。''',c(.83,'night',-4.5,3,11,2.2,14,.0,night=1,fog=.006))
better(2,'對話太長','兩週的工作，<br>塞在同一個對話裡','<p class="bg7">5<small>次自動摘要壓縮</small></p><p>首頁、流程圖、編輯頁、元件，全部在同一個工作階段。每次壓縮，都可能掉細節。</p>','<p class="q">一個任務，一個對話。</p><p>換題目就開新的。共用的知識放在規則檔，不放在聊天紀錄裡。</p>','''
第二件。首頁 widget、流程圖、編輯頁、Dynamic Performance，我全部放在同一個對話裡，從頭做到尾。對話太長，系統就會自動摘要，這次壓縮了 5 次，每次都有可能掉細節，也比較花用量。
[下一步] 下次，一個任務一個對話，換題目就開新的。你會問，那前面講過的怎麼辦？就是第一件事：該記住的放規則檔，不要放在聊天紀錄。
官方也有一個建議我覺得很實用：同一件事糾正兩次還不對，就別糾正第三次，開新對話，重寫一個更好的指令。''',c(.855,'night',4.5,3,11,2.2,14,.0,night=1,fog=.006))
better(3,'規格沒說完','做完才發現，<br>少講了一個條件','<p class="say">「畫面的解析度都太低了，三個流程圖請都改用……」</p><p class="say">「padding 皆為 16」</p><p>三張流程圖重做。padding 它只能猜，是內距還是間距？</p>','<p class="q">大工程之前，<br>請它先問我問題。</p><p class="say">「開始前先問我，直到規格清楚。先做一張給我確認，再做其他的。」</p>','''
第三件，規格沒有一次講完。
三張流程圖畫好了，我才說解析度太低，要可以放大的向量圖，於是三張全部重做。另一次我寫「padding 皆為 16」，它只好猜我講的是間距，還反問我是不是內距。
[下一步] 下次，大工程之前先讓它訪問我。直接跟它說：開始前先問我問題，直到規格清楚；先做一張，我確認了再做其他的。
這跟我們對外包或新同事的做法，其實一模一樣。''',c(.88,'night',-4.5,3,11,2.2,14,.0,night=1,fog=.006))
better(4,'抽查不是驗證','它有說沒檢查，<br>我也沒有追','<p class="say">「其他 14 張畫面沒有逐張截圖確認。」</p><p class="say">「那幾個我還沒逐一截圖檢查……建議你看一下。」</p><p>Claude 很誠實，但要有人接住這句話。</p>','<p class="q">把「全部檢查完」<br>寫成完成的條件。</p><p>請它列出沒檢查的清單，再逐張補齊。最後由人看過一輪。</p>','''
第四件，我覺得最重要。
Claude 其實很誠實，常常在最後寫：其他 14 張沒有逐張確認。問題是，報告前面寫「都換好了」，我們很容易看到那裡就往下走了。
[下一步] 下次，把「全部檢查完」直接寫進完成條件，請它列出沒檢查的清單，再一張一張補。這也可以寫進 CLAUDE.md。
最後還是要有人看過一輪，因為交出去的時候，上面是我們的名字。''',c(.905,'night',4.5,3,11,2.2,14,.0,night=1,fog=.006))

s('改寫後的指令',1.1,c(.93,'dawn',-7,3.4,12,2.4,10,.0),'''<div class="wide"><h2>四件事，合成一個好指令</h2><div class="pr"><div class="wk"><p class="lb">以前</p><p>延續上個任務的邏輯，建立 Space 版本的 Edit trail 頁面</p></div><div class="sg" data-b="1"><p class="lb">下次</p><p><mark>脈絡</mark>依 CLAUDE.md 的元件庫與 layout 規則，參考這支錄影。</p><p><mark>目標</mark>建立 Space 版的 Edit trail 頁面，包含預設、編輯中、成功、錯誤、逾時。</p><p><mark>限制</mark>只用元件庫的元件，找不到先告訴我。</p><p><mark>流程</mark>先問我問題，先做一張，確認後再做其他的。</p><p><mark>完成</mark>每張附截圖，列出不確定和沒檢查的地方。</p></div></div></div>''','''
把四件事合起來，就是一個好指令。左邊是我原本寫的，只有一句話。它也做得出來，但後面來回了很多次。
[下一步] 右邊是下次的寫法，五個部分：脈絡、目標、限制、流程、完成。
看起來比較長，但是脈絡、限制和完成都可以放進規則檔，所以真正每次要打的只有目標那一行。
（可以停在這頁，讓大家拍照。）''',scrim='full')

s('四條守則',1.1,c(.953,'dawn',6.5,3,10,2.4,8,.0),'''<div class="wide"><h2>出發前的四條守則</h2><dl class="ru"><dt>資料</dt><dd>只用公司核准的帳號與工具。車主資料和未公開規格，先確認能不能放。</dd><dt>備份</dt><dd>先在副本或新的 section 做，不直接覆蓋正式設計稿。</dd><dt>查證</dt><dd>AI 給的數字、引用和「PRD 有寫」，回頭對照原文。</dd><dt>標示</dt><dd>Review 時說清楚哪些是 AI 做的，大家才知道要看哪裡。</dd></dl></div>''','''
上路之前，四條守則。
資料：NN/g 的調查裡有一半的人擔心這個，我們也一樣。只用公司核准的帳號，車主資料和未公開規格要先確認。
備份：讓它在副本或新的 section 裡做。我的習慣是一句「不覆蓋現有的設計，在下方另外做一版」。
查證：它講得很有自信，不代表是對的。
標示：review 的時候說清楚哪些是 AI 做的。不是扣分，是幫大家把注意力放在對的地方。''',scrim='full')

s('第一週就能開始',1.2,c(.975,'dawn',-6,3.2,11,2.4,10,.0),'''<div class="wide"><h2>下週就能開始的三件事</h2><ol class="go"><li><b>30 分鐘</b><p>拿一場會議紀錄或一份 PRD，請 Claude 列出「還沒有答案的問題」</p></li><li data-b="1"><b>1 小時</b><p>替手上的專案寫第一版 CLAUDE.md，十行以內</p></li><li data-b="2"><b>半天</b><p>選一個小元件，在副本裡請它補齊所有狀態，再逐張檢查</p></li></ol><p class="ft" data-b="3">給自己的提醒：建立共用的規則檔，並且每個月檢視一次「哪裡可以改進」。</p></div>''','''
最後是換你上路。三件事，難度一階一階。
第一件，30 分鐘，不碰設計檔，零風險。請它列出還沒有答案的問題，通常會有驚喜。
[下一步] 第二件，一小時，替手上的專案寫十行規則。
[下一步] 第三件，半天，選一個小元件補齊狀態。Figma 的建議也一樣：從小而具體的開始，不要一開始就碰大架構。
[下一步] 最後是給我自己的提醒：建立共用的規則檔，並且每個月檢視一次哪裡可以改進，就像今天這樣，回頭看哪裡好、哪裡可以更好。''',scrim='full')

s('結語',.6,c(1.0,'dawn',-9,4.6,17,4.6,14,.14,mist=36,fog=.0022,fov=42),'''<div class="col"><h2 class="xl">它負責開得快，<br>我們負責<br>知道要去哪裡。</h2><p class="ld" data-b="1">謝謝大家，歡迎提問。</p></div>''','''
走到山頂了。如果今天只記得一句話：它負責開得快，我們負責知道要去哪裡。
[下一步] 謝謝大家，歡迎提問。
可能會被問到：
．不會寫程式可以用嗎？可以，我這個專案幾乎沒有碰程式，都是用中文說的。懂一點元件和 padding 這類詞，會溝通得更快。
．會不會弄壞正式的設計稿？在副本或新 section 做，再加上 Figma 的版本紀錄，風險很低。
．這份簡報怎麼做的？用 Claude Code 做的，3D 場景是程式即時算出來的。
．Figma 和原型哪個算數？以 Figma 為準，原型是用來試行為的。''')

tot=sum(d['m'] for d in D);print(len(D),'slides',round(tot,1),'min',sum(len(d['note']) for d in D),'chars')
PIN=[[str(i+1),.255+.06*i] for i in range(6)]
secs=''.join(f'<section class="s {d["tone"]} {d["cls"]}" data-t="{d["t"]}">{d["body"]}<aside>{html.escape(d["note"])}</aside></section>\n' for d in D)
cams=json.dumps([dict(d['cam'],scrim=d['scrim'],tone=d['tone'],m=d['m']) for d in D],ensure_ascii=False,separators=(',',':'))
import os;_H=os.path.dirname(os.path.abspath(__file__))+'/';css=open(_H+'deck.css').read();js=open(_H+'deck.js').read()
open(P+'index.html','w').write(f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><title>AI 賦能的設計工作流</title>
<meta name="claude:search" content="A full-screen presentation in Traditional Chinese about AI-assisted UX/UI design workflows, with Claude Code as the example. It opens on a blank page with a hand-drawn line that rises into a 3D mountain trail with a loop for the six-step cycle, and a small off-road car drives to each waypoint as the slides advance. Arrow keys or clicks move forward; it has speaker notes, a timer and an overview. Also known as a slide deck or talk.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body><canvas id="cv"></canvas><div id="sc"></div><div id="wh"></div><div id="vp"><div id="stage">
{secs}</div></div>
<div id="hud" class="off"><div class="rd"><span>Pitch<b id="hp1">0°</b></span><span>Roll<b id="hr">0°</b></span><span>Altitude<b id="ha">0 ft</b></span></div><svg id="alt" viewBox="0 0 1400 90" preserveAspectRatio="none"></svg><div id="mk"></div><div id="cm"><svg viewBox="0 0 34 18" width="30"><path d="M2 12V8.500l5-1.500 4-4.500h11l5 5 5 1.500V12h-3a3.300 3.300 0 0 1-6.500 0H11.500A3.300 3.300 0 0 1 5 12z" fill="none" stroke="#12302f" stroke-width="1.800" stroke-linejoin="round"/><circle cx="8.200" cy="12.500" r="2.200" fill="none" stroke="#12302f" stroke-width="1.600"/><circle cx="25.800" cy="12.500" r="2.200" fill="none" stroke="#12302f" stroke-width="1.600"/></svg></div></div>
<div id="nav"><button id="bp" aria-label="上一步">‹</button><span id="pg"></span><button id="bn" aria-label="下一步">›</button><button id="bh" aria-label="操作說明">?</button></div>
<div id="nt" role="region" aria-label="講者備註"><p id="ntx"></p><div id="ntm"></div></div><div id="ov" role="dialog" aria-label="投影片總覽"></div>
<div id="hp" role="dialog" aria-label="操作說明"><b>→ 或空白鍵</b><span>下一步</span><b>←</b><span>上一步</span><b>N</b><span>講者備註與計時</span><b>O</b><span>總覽</span><b>F</b><span>全螢幕</span><b>R</b><span>計時歸零</span><b>?</b><span>這份說明</span></div>
<script src="three.min.js"></script><script src="world.js"></script><script>const CAMS={cams},PINS={json.dumps(PIN)},INTRO={json.dumps(INTRO)};
{js}</script></body></html>''')
md=['# AI 賦能的設計工作流：講稿',f'\n共 {len(D)} 頁，預估 {tot:.0f} 分鐘（不含 Q&A）。「[下一步]」表示按一次 →。\n'];acc=0
for i,d in enumerate(D):
    mm='%d:%02d'%divmod(round(acc*60),60);md.append(f'\n## {i+1}. {d["t"]}（{mm} 開始，約 {d["m"]*60:.0f} 秒）\n\n'+d['note'].replace('\n','\n\n'));acc+=d['m']
md.append('''\n\n---\n\n## 資料來源\n
- Figma：[How designers can use Claude Code with Figma](https://www.figma.com/resource-library/claude-code-for-designers/)（21%→41%、44%→60%、從小任務開始）
- Figma：[2026 AI report](https://www.figma.com/blog/2026-ai-report/)（九成受訪者認為設計同樣或更重要）
- NN/g：[AI in UX survey 2026](https://www.nngroup.com/articles/ai-in-ux-survey-26/)（輸出品質 54%、隱私與資安 50%）
- Anthropic：[Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)（CLAUDE.md、驗證、hook、兩次糾正後重開）
- 專案數字：Claude Code 工作階段「Jeep Off-road」（11/30–12/11）與「Figma 元件更新影響範圍清單」（12/3）的紀錄
''')
open(P+'講稿.md','w').write('\n'.join(md))
