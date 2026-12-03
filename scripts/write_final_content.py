"""Author the original final lectures and compact midterm recaps."""
from review_content import ROOT, write, example, question, section, link, build
from pathlib import Path
import json

# RESPONSIVE WEB DESIGN
r=[]
r.append(section('先知道这一讲在解决什么',[1,2,3],[
'同一个网页，可能被宽 390 像素的手机、800 像素的平板、1400 像素的桌面打开。按桌面宽度写死的页面，到了手机上要么字小得看不清，要么得左右拖着看。**响应式设计**（Responsive Web Design）的意思是：同一份 HTML，根据浏览器当时能用的宽度，自动调整排版。',
'它靠三件事完成，也就是这一讲的主线。第一，**viewport** 设置：告诉手机浏览器按手机自己的宽度排版，不要假装自己是桌面屏幕。第二，**流式网格**和**弹性图片**：宽度用百分比这类相对单位来写，容器变窄，内容跟着变窄。第三，**媒体查询**：宽度跨过某个值时换一套规则，比如三列改成一列。后半讲的 Bootstrap 只是把这些规则提前写好、包装成类名，原理还是这三件事。'],
['响应式 = 同一份页面按当前可用宽度重新排版，不是把桌面页面整体缩小。','三根支柱：fluid grid（相对宽度）、flexible images（图片不超出容器）、media queries（宽度跨过某值就换规则）。','先懂 CSS 原理，Bootstrap 的类名就只是这些规则的缩写。']))
r.append(section('市场、历史与设备榜单：看过即可',[4,5,6,8,19,26],['这些页用市场份额、设备分辨率、浏览器兼容表和案例网址说明“为什么要适配多种屏幕”，不是背诵内容。第 5 页只是一个嵌入视频的占位框，PDF 里看不到视频内容。','屏幕比例、浏览器支持率和网站案例都会随时间变化。要记住的只有一条：页面要在多种宽度下测试。年份、排名和百分比都不用记。'],['发展历史按教授说明跳过；统计数据只是背景。']))
r[-1]['kind']='background'
r.append(section('Mobile first 与同一 URL',[7,9,10,11],[
'**Mobile first（移动优先）**是一种设计顺序：先为最窄的屏幕设计，保证最重要的事情在手机上能完成，比如商品页的名称、价格和购买按钮；屏幕变宽以后，再把推荐栏、侧边栏等次要内容加进来，或改成多列。反过来先做桌面版再往小里删，常常删到最后分不清哪些内容重要。',
'早年很多网站另做一个手机版，放在 m.example.com 这样的单独地址。这样做有三个麻烦：手机打开桌面链接时要被**重定向**（服务器回复“请去另一个地址”，浏览器只好再请求一次，多等一个来回）；有人把手机版链接分享到电脑上，打开的是手机排版；同样的内容要维护两套页面。响应式方案让同一个 URL 在所有宽度下都能用，这些麻烦就没有了。',
'还要分清“屏幕宽度”和“设备能力”。窄屏不代表一定能触摸、能定位，宽屏也可能是触摸屏。媒体查询的 width 只说明当前有多少空间；要用 GPS、摄像头这类功能，得单独检测浏览器是否支持。'],
['移动优先：先保证窄屏能完成核心任务，再在宽屏上增加内容，不是把内容删光。','同一 URL：省掉重定向、避免分享出错、只维护一套页面。','宽度只说明有多少空间，不说明设备有什么功能。'],
question=question('为什么手机布局通常从一列开始？同一 URL 有什么好处？','一列时每块内容都能用满屏幕宽度，不用左右拖动，主要操作排在最前面。同一 URL 不需要重定向，链接在任何设备上打开都是同一个页面，也只用维护一套代码。')))
r.append(section('Viewport：CSS 像素不等于物理像素',[12,13,14],[
'先分清两种像素。**物理像素**是屏幕上真实的发光点；**CSS 像素**是写 CSS 时用的长度单位，`width: 100px` 里的 px 指的就是它。高清屏会用好几个物理像素来画一个 CSS 像素，这样屏幕更精细时，文字不会跟着变得极小。两者的比例叫 **DPR**（device pixel ratio，设备像素比）。例如一台手机横向有 1170 个物理像素，DPR 为 3，它的宽度就是 1170 ÷ 3 = 390 个 CSS 像素。',
'**viewport（视口）**是浏览器用来排版网页的那块区域，它有多宽，一行就能放多少内容。早期网站都按桌面宽度设计，所以手机浏览器默认假装自己约有 980 CSS 像素宽，先按这个宽度排版，再把整页缩小塞进屏幕，结果字小得要用手指放大才能看。在 HTML 的 head 里写 `<meta name="viewport" content="width=device-width">`，就是告诉浏览器：别假装了，按你真实的 CSS 宽度（比如 390）来排版。`initial-scale=1` 表示打开页面时不缩放，用户仍然可以手动放大。',
'课件第 12 页写的是 `width=590`，意思是不管什么手机都按 590 CSS 像素排版，并不能适应每台设备；常用写法是 `device-width`。第 14 页列的很多数字是物理像素，不能直接拿来和媒体查询比较，因为媒体查询里的 width 是视口的 CSS 像素宽度。'],
['物理像素 ÷ DPR = CSS 像素；媒体查询看的是 CSS 像素。','不写 viewport，手机会先按约 980px 的假宽度排版，再整页缩小。','`initial-scale=1` 只是打开时不缩放，不禁止用户放大。'],
example=example('html','<meta name="viewport" content="width=device-width, initial-scale=1">','这一行放在 HTML 的 head 里。加上以后，1170 物理像素、DPR 为 3 的手机按 390 CSS 像素排版，所以 `max-width: 500px` 的媒体查询成立；如果拿 1170 去判断，就会错以为不成立。'),
question=question('设备物理宽度为 1170 px，布局视口为 390 CSS px，是否满足 max-width:500px？','满足。媒体查询比较的是视口宽度 390 CSS 像素，390 ≤ 500；1170 是物理像素，不参与这个比较。')))
r.append(section('Media queries：先判断条件，再参与层叠',[16,17,18,20],[
'**媒体查询**的写法是 `@media (条件) { 一组 CSS 规则 }`。它只决定一件事：花括号里这组规则算不算数。条件成立，这些规则就和页面上其他规则一起参与计算；不成立，就当它们不存在。`min-width: 600px` 表示视口宽度 ≥ 600，`max-width: 600px` 表示 ≤ 600，两者都包含 600 本身；`and` 把两个条件连起来，要求同时成立。',
'如果几条生效的规则给同一个元素设了同一个属性，听谁的？这由 CSS 的**层叠（cascade）**规则决定：先比选择器的**优先级**（specificity，大致是 id 选择器 > class 选择器 > 标签选择器），优先级一样就比出现顺序，写在后面的赢。媒体查询本身不增加优先级，它只是一个开关。所以读题分两步：先判断每个 @media 成不成立，再在成立的规则里按层叠规则选出最终值。',
'`@media screen and (...)` 里的 screen 是**媒体类型**，表示屏幕；另一种常见类型是 print，打印时使用。不写类型就是 all，任何设备都算。课件旧例里的 `max-device-width` 查的是整块屏幕的尺寸，已经被废弃；布局应该看视口宽度 `max-width`，因为浏览器窗口不一定占满整块屏幕。',
'窄屏时常用 CSS 把一些内容藏起来，两种写法效果不同。`display: none` 让元素不生成**布局盒**（浏览器排版时给每个元素分配的矩形区域），它原来的位置会被后面的元素补上；`visibility: hidden` 只是看不见，那块空位还留着。两种情况下元素都还在 DOM 里，JS 仍然能找到它。不要因为屏幕窄就把提交按钮这类关键操作藏起来。'],
['先判断每个 @media 是否成立，再用层叠规则（先比优先级，再比出现顺序）决定最终值。','min-width / max-width 都包含边界值。','display:none 不占位置，visibility:hidden 留着空位；两者都没有把元素从 DOM 删掉。'],
example=example('html','''<style>
.cards { display: grid; grid-template-columns: 1fr; gap: 12px; }
@media (min-width: 600px) {
  .cards { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 1000px) {
  .cards { grid-template-columns: repeat(3, 1fr); }
}
</style>
<div class="cards"><div>A</div><div>B</div><div>C</div></div>''','`1fr` 表示“剩余空间的一份”，`repeat(3, 1fr)` 就是三列等分。599px：两个 @media 都不成立，只剩第一条规则，一列。600px：第一个 @media 成立，两列。1000px：两个 @media 都成立，选择器都是 `.cards`，优先级相同，写在后面的三列规则获胜。这里的宽度指整个视口。'),
question=question('上面的 CSS 在 1000px 时为什么是三列，而不是两列？','1000px 时 `min-width: 600px` 和 `min-width: 1000px` 都成立，两条规则都在设 `.cards` 的 grid-template-columns。选择器相同，优先级相同，就按出现顺序，后写的三列规则覆盖前面的两列规则。'),links=[link('MDN：媒体查询的 width','https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/width')]))
r.append(section('弹性网格与图片：跟随父容器',[15,23,24,25],[
'**流式布局（fluid layout）**：宽度用百分比这类相对单位来写，容器变宽变窄，内容连续地跟着伸缩。**自适应布局（adaptive layout）**：事先设计好几套固定宽度的布局，宽度到某个值就整套切换。实际网页常常两者混用：用媒体查询在几个宽度处改列数，两个切换点之间让列宽按百分比伸缩。',
'把设计稿里的固定像素改成百分比，公式是：**目标宽度 ÷ 父容器宽度 × 100%**。课件把 700px 宽的内容放在 988px 宽的容器里：700 ÷ 988 ≈ 70.85%。分母必须是这个元素所在的容器（CSS 里叫**包含块**，通常就是父元素的内容区），不是整个屏幕。这样父容器变成 500px 时，内容自动变成 500 × 70.85% ≈ 354px。',
'图片默认按自己的像素尺寸显示，一张 800px 宽的图放进 300px 宽的容器就会撑出去。`max-width: 100%` 的意思是“最宽不超过父容器”，再加 `height: auto` 让高度按原图比例一起缩，图片不会被压扁。它和 `width: 100%` 不同：`width: 100%` 会把一张 200px 的小图硬拉到容器那么宽，图会变模糊；`max-width` 只限制上限，小图保持原样。'],
['百分比 = 目标 ÷ 父容器 × 100%；分母是父容器，不是屏幕。','图片写 max-width:100% 加 height:auto：不超出容器，比例不变，小图也不会被放大。','常见做法：断点处改列数，断点之间按百分比伸缩。'],
example=example('html','''<style>
.layout { width: 90%; max-width: 988px; margin: auto; }
.story { width: 70.85%; background: #eee; }
.story img { max-width: 100%; height: auto; }
</style>
<div class="layout"><div class="story">随父容器伸缩的内容区</div></div>''','`.story` 的宽度是父容器 `.layout` 的 70.85%。父容器 988px 时，story 约 700px；父容器 500px 时，story 约 500 × 0.7085 ≈ 354px。它不会一直保持 700px，这就是“流式”。'),
question=question('600px 的父容器中，一个 width:50% 的区域内放 max-width:100% 的 800px 图片，最大显示多宽？','约 300px。区域宽度是 600 × 50% = 300px；图片的 max-width:100% 参照的是它的父元素，也就是这个 300px 的区域，所以 800px 的图最多显示 300px 宽（假设没有 padding、border 占位）。')))
r.append(section('用开发者工具检验断点',[21,22],['Chrome 和 Firefox 的开发者工具都有响应式模式：可以把视口拖到任意宽度，也可以选某款手机的预设尺寸，还能模拟触摸。','检查断点时要看三个宽度：差一点、正好、多一点。例如 `min-width: 600px` 要看 599、600、601px，确认规则正好从 600 开始生效。同时看有没有出现左右滚动条、图片有没有撑出容器、按钮还能不能点。模拟器毕竟不是真手机，真实设备上的浏览器和触摸操作可能还有差别。'],['断点两侧都要测。','看的是实际视口宽度，不只是设备名称。']))
r.append(section('Bootstrap：CSS、JS 与版本分开读',[27,28,29,30,31,32,33,34],[
'**Bootstrap** 是一套现成的 CSS 和 JS。它提前写好了大量规则：栅格布局、按钮和表单的样式，以及下拉菜单、弹出框这类要点击才会动的组件。你只需给 HTML 元素加上它规定的类名，比如 `class="btn btn-primary"`。',
'它分两类文件，功能不重叠。**CSS 文件**负责全部外观和栅格布局，只做排版的话只要它就够了。**JS 文件**负责交互组件的行为，比如点按钮展开菜单。Bootstrap 5 的 `bootstrap.bundle.min.js` 里，bundle 是“打包在一起”的意思：它把 Bootstrap 的 JS 和 **Popper**（一个计算弹出菜单、提示框该出现在哪个位置的小库）合成一个文件；min 表示**压缩版**，删掉了空格和注释，下载更快。bundle 里不含 CSS。',
'课件里 Bootstrap 3、4、5 的代码混在一起，类名和依赖各不相同。Bootstrap 3、4 的 JS 依赖 **jQuery**（一个早年流行的操作 DOM 的库），5 不再需要。第 31 页提到的 Glyphicons 图标字体只属于 Bootstrap 3。浏览器兼容表、给旧 IE 打补丁的脚本都是版本背景。读代码时抓住主线：设置 viewport，引入 CSS，需要交互时再引入 JS。'],
['先确认是哪个版本，再判断类名和断点。','CSS 管样式和栅格；JS 管点击后才会动的组件。','Bootstrap 5 不依赖 jQuery；bundle 自带 Popper，但不含 CSS。'],
question=question('只引入 bootstrap.bundle.min.js，能让 col-6 显示为半宽列吗？','不能。“col-6 占一半宽度”这条规则写在 Bootstrap 的 CSS 文件里；bundle.js 只有交互脚本和 Popper，没有任何样式。没有 CSS，就没有栅格。')))
r.append(section('12 列栅格：版本不同，断点不同',[35,36,39,50],[
'**栅格系统**把一行的宽度平均分成 12 份，用类名说明每一块占几份。结构固定是三层：最外面是 `container`（容器，控制整体宽度和两侧留白），里面是 `row`（一行），行里放列 `col-*`。`col-6` 占 12 份里的 6 份，也就是一半；三个 `col-4` 刚好占满一行。选 12 是因为它能被 2、3、4、6 整除，二等分、三等分、四等分都方便。',
'**断点**是让布局切换的宽度值。类名中间的 sm、md、lg 就是断点的名字，`col-md-6` 的意思是“视口宽度达到 md 的值以后，占 6 份”。它是一条 min-width 规则：从这个宽度开始往上都有效，直到更大断点的类把它覆盖；比这个宽度窄时它不生效，元素回到默认的占满一行，或由更小断点的类决定宽度。',
'同一个断点名在不同版本里数值不同，这是最容易丢分的地方。Bootstrap 3 的 md 从 992px 开始，Bootstrap 4 / 5 的 md 从 768px 开始。课件第 39 页标题写的是 v4，文字却沿用了 v3 的数值：v4 的 sm 从 576px 开始，不是 768px。考试读代码时，先看题目用的是哪个版本。'],
['结构是 container → row → col，一行 12 份。','`col-断点-数字`：宽度达到该断点后占几份，往上一直有效。','v3 的 md ≥ 992；v4 / v5 的 md ≥ 768。Bootstrap 5 最小一层不写断点名，直接写 `.col-6`。'],
table=dict(headers=['版本','最小层','sm','md','lg','xl','xxl'],rows=[['3','xs < 768','≥768','≥992','≥1200','—','—'],['4','无后缀 < 576','≥576','≥768','≥992','≥1200','—'],['5','无后缀 < 576','≥576','≥768','≥992','≥1200','≥1400']]),
example=example('html','''<!-- 已引入 Bootstrap 5 CSS；每个卡片都使用这一组类 -->
<div class="row">
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">A</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">B</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">C</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">D</div>
</div>''','Bootstrap 5 下，对每个宽度找出生效的类里断点最大的那个。360px：只有 col-12 生效，每行 1 个。600px：≥576，sm 生效，col-sm-6，每行 2 个。1000px：≥992，lg 生效，col-lg-4，每行 3 个。1440px：≥1400，xxl 生效，col-xxl-3，每行 4 个。类名写的先后顺序不影响结果。',preview=False),
question=question('Bootstrap 5 的 col-12 col-sm-6 col-lg-4 在 800px 和 1000px 分别占几份？','800px：≥576，sm 生效；但 < 992，lg 不生效，所以占 6/12。1000px：lg 也生效，lg 比 sm 大，占 4/12。'),links=[link('Bootstrap 5：栅格与六个断点','https://getbootstrap.com/docs/5.3/layout/grid/'),link('Bootstrap 3：旧课件的断点','https://getbootstrap.com/docs/3.4/css/')],anchor=50))
r.append(section('等宽、不等宽与嵌套：算清参照物',list(range(37,39))+list(range(40,46)),[
'课件用 12 个方块演示：每行放几个，取决于每个方块占几份。第 38 页是 Bootstrap 3 的语境：视口在 992–1199px 之间时 md 生效，每块 `col-md-4`，每行 3 个，12 个方块排成 4 行。方块数量没变，变的只是每行放几个。',
'一行里各列份数加起来等于 12，就刚好排满。4+4+4 是三等分；3+6+3 也是 12，中间那列是两边的两倍宽。',
'**嵌套**是在某一列里面再放一个 row。新的 row 又把“这一列的宽度”分成 12 份，和外层无关。所以外层 `col-md-8` 里放两个 `col-6`，每个占父列的一半，换算到整行是 8/12 × 1/2 = 4/12。真实像素还要扣掉列与列之间的间距，这个间距叫 **gutter**，Bootstrap 用每列左右的 padding 做出来；但比例按上面这样算。'],
['每个 row 都重新分 12 份，基准是它所在那块区域的宽度。','嵌套宽度 = 外层比例 × 内层比例，不能把内层的数字直接当成整行的份数。'],
example=example('html','''<!-- Bootstrap 5；视口达到 md 断点时 -->
<div class="row">
  <div class="col-md-8">
    <div class="row">
      <div class="col-6">内层 A</div>
      <div class="col-6">内层 B</div>
    </div>
  </div>
  <div class="col-md-4">外层 C</div>
</div>''','视口达到 md 后，外层是 8 + 4。A、B 在 8/12 的父列里各占一半，换算到整行各是 4/12；C 本身是 4/12。所以 A、B、C 看起来都约为整行的 1/3。窄于 md 时，外层两个 col-md 类都不生效，两块上下堆叠。',preview=False),
question=question('外层 col-md-9 中，内层 col-4 占外层整行的多少？','9/12 × 4/12 = 1/4。内层的 4 是父列的 4/12，不是整行的 4/12。（这里不考虑 gutter 对实际像素的影响。）')))
r.append(section('混合断点、换行与 offset',[46,47,48,49],[
'一个元素可以同时带几个断点类，相当于给不同宽度各写一条规则。课件是 Bootstrap 3 的 `col-xs-12 col-md-8`：xs 是 v3 的最小一层，所以小屏时占满一行；宽度到 992px（v3 的 md）才变成 8/12。不能套用 v5 的 md = 768。',
'同一行里各列份数加起来超过 12，多出来的列会换到下一行。**offset（偏移）**是在列的左边空出几份，空出来的份数也要算进 12 里：例如 5 + 偏移 2 + 5 = 12，刚好一行。如果更宽的屏幕上不想留空，要写 `offset-lg-0` 把偏移归零，否则小断点的偏移会一直往上生效。',
'Bootstrap 3 的栅格用 **float（浮动）**实现：每列向左浮动，排成一排。高度不一样的浮动元素换行时可能被卡住，所以要用 `clearfix`（清除浮动的辅助类）强制下一块从新的一行开始。Bootstrap 4 / 5 改用 **Flexbox**（CSS 自带的按行或按列排列元素的布局方式），换行自动正确，不再需要这些清除类。偏移的写法也变了：v5 写 `offset-sm-2`，v3 写 `col-sm-offset-2`。'],
['份数相加时要把 offset 算进去；超过 12 就换行。','v3 用 float，需要 clearfix；v4 / v5 用 Flexbox，不需要。'],
question=question('Bootstrap 3 中 col-xs-12 col-md-8 在 900px 占多少？','12/12，占满一行。v3 的 md 从 992px 开始，900px 时 col-md-8 还没生效，只有 col-xs-12 起作用。')))
r.append(section('ng-bootstrap：数据驱动现成组件',list(range(51,60)),[
'**ng-bootstrap** 是给 **Angular**（Google 维护的另一个前端框架，和 React 是同类东西）用的 Bootstrap 风格组件库，不能拿到 React 里用。思路和 React Bootstrap 一样：交互不靠直接改 DOM，而是由组件里的数据决定界面，框架负责让界面跟上数据。安装时 Angular、ng-bootstrap、Bootstrap CSS 三者的版本要能配合，课件里的版本对照表查着用就行。',
'Angular 模板里有两种括号，方向相反。方括号 `[value]="progress"` 是**属性绑定**：把组件里变量 progress 的值传给进度条，数据从组件流向界面。圆括号 `(closed)="closeAlert(alert)"` 是**事件绑定**：提示框被关掉时，调用组件里的 closeAlert 函数，信息从界面流回组件。函数修改数据，界面再跟着数据更新。Nav 组件的 activeId 记录当前选中的是哪个标签页；Table 示例把数组里的每一项渲染成表格的一行。',
'第 59 页的提示框会自己消失：消息出现 → 等几秒 → 把消息变量清空 → 界面上的提示框随之消失。其中用到的 **debounceTime**（防抖）意思是：等一段时间里没有新消息了才执行；这段时间里又来了新消息，就从头重新计时。整个组件的源码不用记。'],
['方括号：数据从组件进入界面（属性绑定）。圆括号：事件从界面回到组件（事件绑定）。','和 React 一样，靠改数据让界面变化，不直接操作 DOM。'],
example=example('html','''<!-- Angular 模板片段；已导入对应 ng-bootstrap 组件 -->
<ngb-progressbar [value]="progress" [showValue]="true" />
<ngb-alert type="success" (closed)="message = ''">
  {{ message }}
</ngb-alert>''','progress 为 25 时，`[value]` 把 25 传进去，进度条显示 25%。`{{ message }}` 把变量的值显示成文字。点提示框的关闭按钮会触发 closed 事件，执行 `message = ""`。注意这只是清空了文字；要让整块提示框消失，还得加条件判断，在 message 为空时不渲染它。',preview=False),
question=question('[value]="25" 和 (closed)="closeAlert(alert)" 各是什么方向？','`[value]="25"` 是属性绑定，把数据传进组件；`(closed)="closeAlert(alert)"` 是事件绑定，组件发出 closed 事件时调用处理函数，由这个函数去修改应用里的数据。'),anchor=56))
build('responsive','Responsive Web Design · 重点串讲','先弄清“浏览器按多宽来排版”，再推每个宽度下的布局。重点练三件事：媒体查询在边界值成不成立、百分比的分母是谁、Bootstrap 栅格在某个宽度占几份。版本历史和市场数据只作背景。',['给定视口宽度，能推出每行实际有几列。','能用自己的话说出 viewport、流式网格、弹性图片各解决什么问题。','能分清 Bootstrap 3 / 4 / 5 的断点，以及 Angular 示例里的两种绑定。'],r,'''
响应式网页的目标|本讲研究同一个页面怎样适应不同的可用宽度，重点是布局规则，不是设备型号。
三条技术主线|流式网格决定区域宽度，弹性图片防止图片撑出容器，媒体查询决定在哪个宽度改布局。
本讲内容地图|先学移动优先和视口，再读 CSS 断点，最后用 Bootstrap 类名表达同样的规则。
移动市场背景|市场份额只用来说明手机访问很重要，图里的年份和百分比不用记。
嵌入媒体占位|本页只是视频占位框，PDF 里看不到视频内容，复习不依赖它。
移动与桌面访问统计|图表说明访问设备多种多样，但具体比例不是排版计算要用的数字。
Mobile first|先让窄屏能完成主要操作，再在宽屏上增加列数和辅助信息。
屏幕分辨率统计|设备宽度五花八门，所以布局要能连续伸缩，不能给每种设备各写一套页面。
移动设备的能力|定位、触摸、旋转影响交互方式；设备有什么功能和视口有多宽是两个问题。
三种移动站点方案|独立域名、移动子域、响应式单站点，区别在网址、维护成本和内容怎么组织。
为什么保留同一 URL|同一个地址配合 CSS 适配布局，省掉重定向，分享链接不出错，只维护一套页面。
Viewport 元信息|写 width=590 是固定按 590 CSS 像素排版；常用 width=device-width，让排版宽度等于设备实际的 CSS 宽度。
响应式网站截图|对比截图时看导航和内容怎样重新排列，而不是整页缩小了多少。
设备像素与 CSS 像素|物理像素数 ÷ DPR 才是 CSS 像素；媒体查询的 width 用的是 CSS 像素，不能直接拿物理像素比较。
响应式定义与三支柱|流式布局、弹性媒体、媒体查询三者合起来实现响应式；提出时间和人物不用记。
媒体类型与查询条件|screen 表示屏幕，min-width:500px 表示视口宽度至少 500 CSS 像素；不写类型默认是 all。
旧版设备宽度查询|max-device-width 查的是整块屏幕，已被废弃；布局应看视口宽度 max-width。
组合查询与边界|and 表示两个条件同时成立；min-width 和 max-width 都包含边界值，先列条件再推最终样式。
浏览器支持表|兼容表是当年的情况；要掌握的是媒体查询的含义，支持率不用背。
隐藏内容的两种方式|display:none 不占位置，visibility:hidden 留着空位；两者都没有把元素从 DOM 删除。
Firefox 响应式工具|拖动视口宽度跨过断点，检查排列和溢出，这是本页工具演示的重点。
Chrome 设备模拟|设备预设只是起点，还要手动测断点两侧的宽度；模拟结果和真机不一定完全一致。
Fluid 与 adaptive 布局|流式布局连续伸缩；自适应布局到特定宽度整套切换。两者可以一起用。
把固定像素换成百分比|700/988≈70.85%，144/988≈14.575%；分母是元素所在父容器的宽度。
让图片适应容器|max-width:100% 限制最大宽度，height:auto 保持比例；小图不会因为 max-width 被拉大。
案例网址页|案例用来观察网站怎样重排，网址清单不用记。
Bootstrap 的作用|Bootstrap 把常用布局和组件写成现成的类名；仍要理解背后的 CSS，品牌和历史只是背景。
开始使用 Bootstrap|先引入 CSS，需要交互时再引入 JS；文件版本要和你用的类名、组件写法对应。
Bootstrap 4 兼容表|这是某个版本的浏览器支持说明，不代表每个版本都支持同样的旧浏览器。
Bootstrap 5 兼容表|新版支持的浏览器和旧版不同；看示例前先确认版本，不混用旧 IE 的配置。
旧版文件结构|CSS 和 JS 各管一块；页内的 Glyphicons 图标字体只属于 Bootstrap 3。
Bootstrap 5 bundle|bundle 把交互脚本和 Popper 打包在一起；CSS 仍要单独加载，min 表示压缩版。
旧版基础模板|认出 head 里的 CSS、viewport 和页面末尾的脚本；给旧浏览器打的补丁不是重点。
Bootstrap 5 基础模板|v5 页面仍是 meta 信息、CSS、HTML 内容、按需 JS 这个结构，不再依赖 jQuery。
12 列栅格概览|一行分 12 份，col 后面的数字表示占几份；v3 有四档断点，v4 五档，v5 六档。
Bootstrap 4 与 5 对照|v5 新增 xxl、去掉了 jQuery 依赖；读代码时先认清类名属于哪个版本。
十二个方块的重排|同样 12 个元素，每行放几个变了，总行数就变；元素本身一个也没少。
旧版 md 区间示意|v3 在 992–1199px 时 md 生效，12 个方块每行 3 个，共 4 行；不要套用新版的 md 数值。
标题与断点文字混用|本页部分文字沿用 v3；v4 正确的数值是 sm=576、md=768、lg=992、xl=1200。
栅格示例总览|先从截图数每行几列，再回到类名推宽度和断点，用来检查自己的判断。
示例 head 结构|viewport 决定手机按多宽排版，CSS 定义栅格；IE 条件注释是只有旧版 IE 才执行的兼容代码。
等宽与不等宽截图|4+4+4 是三等分，3+6+3 中间列是两边的两倍宽；两种都正好占满 12 份。
等宽与不等宽源码|一行里三个 col-md-4，和 col-md-3、6、3 的布局不同；md 的数值看这个示例的版本。
两列与嵌套示意|外层 8+4 分成一宽一窄两块；宽的那块里还能再放一个 row，形成自己的 12 份。
嵌套栅格源码|父列 8/12 里的两个 col-6 各占父列一半，相当于整行的 4/12，不是整行的 6/12。
混合断点效果|同一组卡片在小屏上下堆叠，到较宽断点变成多列；一个元素上的多个类就是多条按宽度生效的规则。
混合断点源码|旧例 col-xs-12 col-md-8 在 v3 的 992px 以下占整行，达到 992px 后占三分之二。
清除与偏移截图|offset 在列前空出几份；clearfix 处理旧版 float 换行时被卡住的问题，两者不是一回事。
清除与偏移源码|5 列加 2 列偏移再加 5 列正好 12；更宽的布局不需要偏移时，要显式写成 0。
Bootstrap 5 六个断点|最小一层不写名字，sm 576、md 768、lg 992、xl 1200、xxl 1400；都是“达到这个宽度以后生效”。
ng-bootstrap 是什么|给 Angular 用的 Bootstrap 风格组件库，不能当作 React Bootstrap 在 React 里导入。
组件依赖与兼容性|Angular、Bootstrap CSS 和组件库的版本要能配合；版本表用来查，不用背。
Angular 版本表|版本对照表变化很快，记住“组件库要和框架版本匹配”即可。
组件目录|导航、进度条、表格、提示框都是现成组件；重点是怎样把数据传进去、怎样响应事件。
Nav 组件|activeId 记录当前选中的标签页，切换标签就是改这个值，对应内容随之显示。
Progressbar 组件|value 决定进度数值；striped、showValue 只改变显示样式，不改变进度本身。
Table 组件示例|数组里每条记录生成表格的一行；格式化数字只是改变显示方式，原始数据不变。
可关闭 Alert|closed 事件触发处理函数；从 alerts 数组里删掉那一项后，界面才跟着去掉对应提示。
自动关闭 Alert|过一段时间清空消息变量，提示框就自动消失；用 debounceTime 时，新消息到来会重新开始计时。
''',['CSS 层叠规则决定多条命中的媒体查询最后谁生效。','React 和 Angular 都用数据决定组件显示什么；响应式 CSS 决定这些组件怎么排列。'],['给定宽度，按“条件是否成立 → 层叠顺序”推出最终样式。','分别用 v3 和 v5 解释 col-md-6 在什么宽度生效。','算清嵌套栅格和 offset，不把物理像素当成 CSS 像素。'])

# REACT
r=[]
r.append(section('React：用数据描述界面',[1,2,4,6,7],[
'先看没有 React 时怎么改页面。浏览器读入 HTML 后，会把每个标签变成一个 JS 对象，按嵌套关系连成一棵树，这棵树叫 **DOM**（Document Object Model）。改树上的对象，屏幕就跟着变。传统写法是：用户点了按钮，你用 `document.querySelector` 找到显示数字的那个节点，再改它的文字。页面小时没问题；交互一多，同一份数据常常显示在好几个地方，漏改一处，界面就和数据对不上。',
'React 换了一种分工。你写一个函数，输入是数据，输出是“数据这样时，屏幕应该长什么样”的描述。这个函数就是**组件**；React 调用它一次，叫做一次**渲染（render）**。数据变了，React 再调用一次，拿到新描述，和上一次的描述逐项比较，找出差别，只把差别改到真实 DOM 上。这个比较过程叫**协调（reconciliation）**。你不再负责“找节点、改节点”，只负责写清楚“数据 → 画面”的规则。',
'课件第 6 页列的特性都从这条思路来。**单向数据流**：数据只从父组件传给子组件，子组件想改数据，要请父组件改，所以数据出错时只有一个源头可查。**Virtual DOM**：上面说的“描述”是放在内存里的普通 JS 对象，比较它们比反复读写真实 DOM 省事；它的好处是“比较之后少改”，并不保证在任何场景都比手写 DOM 更快。**SSR（服务器端渲染）**：在服务器上先运行组件，把生成好的 HTML 发给浏览器，用户和搜索引擎能更早看到内容；这要专门配置，普通 React 页面是在浏览器里渲染的。',
'React 本身只管“数据 → 画面”这一件事。网址和页面怎么对应（路由）、怎么向服务器要数据、后端怎么存数据，都要另外的库或服务来做。课件说 React 不能单独构建完整应用，指的就是这一点。'],
['主线：数据（props / state）→ React 调用组件，得到画面描述 → 和上次的描述比较 → 只改有变化的 DOM。','重新渲染 = 再调用一次组件函数，不是把整页删掉重建。','React 只负责界面；同一套写法可以画到浏览器（React DOM），也可以画到手机原生界面（React Native）。'],
question=question('计数器从 0 变成 1，React 要把整个网页全部重建吗？','不需要。React 再调用一次组件，得到新的画面描述，和上一次比较后发现只有数字那段文字不同，于是只改这一个文字节点，其他 DOM 节点原样保留。')))
r.append(section('起源与采用情况：可跳过',[3,5],['这组页介绍 React 的来历和使用它的公司。按教授说明，发展时间、发明者和公司名单都不用记。','值得留下的只有动机：网页交互越来越多以后，手动让“数据”和“DOM”保持一致越来越容易出错，React 就是为这个问题设计的。'],['理解它要解决的问题即可，不背历史。']))
r[-1]['kind']='history'
r.append(section('JSX：JavaScript 里的 UI 表达式',[8,9],[
'**JSX** 是写在 JavaScript 文件里、长得像 HTML 的语法。浏览器的 JS 引擎并不认识它，所以项目运行前要先经过编译工具（例如 Babel、esbuild），把每个 JSX 标签翻译成一次普通的函数调用。课件第 9 页就是这个翻译：`<MyButton color="blue">Click Me</MyButton>` 变成 `React.createElement(MyButton, {color: "blue"}, "Click Me")`，三个参数依次是：用哪个组件或标签、属性对象、标签里面的内容。',
'这次调用不会马上在页面上画东西，它只返回一个普通的 JS 对象，大致是 `{type: MyButton, props: {color: "blue", children: "Click Me"}}`。这个对象叫 **React 元素**，就是上一节说的“画面描述”。所以 JSX 既不是字符串，也不是交给浏览器解析的 HTML。新版编译工具会把 JSX 翻译成 `jsx()` / `jsxs()` 调用，函数名不同，产出的仍是这种描述对象。',
'既然 JSX 最后变成函数调用，它的几条规则就好理解了。属性写 `className` 而不是 `class`，因为 `class` 是 JS 的关键字（用来定义类）。花括号 `{}` 的意思是“这里切回 JS，算出一个值放进来”，所以只能放**表达式**，也就是会得到一个值的代码，如 `count + 1`、`a ? b : c`、`format(user)`；`if`、`for` 这类**语句**本身没有值，放不进函数参数里。标签首字母大写（`<MyButton>`）表示使用你自己写的组件，小写（`<div>`）表示浏览器内置标签。'],
['JSX → 编译成 createElement / jsx 调用 → 返回描述画面的对象（React 元素）。','`{}` 里只能放有值的表达式；要分支就用三元运算 `a ? b : c`。','`title="count"` 传的是字面字符串；`title={count}` 传的是变量 count 的值。'],
example=example('jsx','''function Greeting({ name, unread }) {
  return (
    <p className="greeting">
      Hi {name}，{unread > 0 ? `${unread} 条未读` : '没有新消息'}
    </p>
  );
}
// <Greeting name="Derek" unread={2} />''','显示“Hi Derek，2 条未读”。`unread={2}` 用花括号，传进去的是数字 2，`unread > 0` 成立；若写 `unread="2"`，传的是字符串 "2"。三元运算会算出一个值，是表达式，所以能放进 `{}`；换成 if 语句就会编译报错。'),
question=question('title="count" 与 title={count} 有什么不同？','`title="count"` 的值就是由 c、o、u、n、t 组成的字符串；`title={count}` 先切回 JS，读出变量 count 此刻的值，再把这个值作为属性。')))
r.append(section('组件与 props：谁拥有数据，谁负责修改',[10,11,12,13,16],[
'**组件**就是一个返回 JSX 的 JS 函数（老写法是一个带 `render()` 方法的类）。把页面拆成组件，和把长程序拆成函数是一个道理：导航栏、搜索框、按钮各写一次，到处复用。课件第 10 页把页面圈成 SearchComponent、ButtonComponent 等方块，就是在找这些边界。',
'**props**（properties 的缩写）就是组件函数收到的参数。父组件写 `<Welcome name="Sara" />`，React 就调用 `Welcome({name: "Sara"})`。同一个 Welcome 收到不同的 name，就显示不同的名字，代码不用复制。写 `<Welcome>` 的那个组件叫**父组件**，Welcome 是它的**子组件**。',
'子组件为什么不能改 props？props 里的数据属于父组件，子组件只是拿来显示。就算子组件改了自己手里那份，父组件也不知道，不会重新渲染，两边的数据就对不上了。正确做法是：父组件再通过 props 传一个函数下去，这种“交给别人、等事情发生时再调用”的函数叫**回调函数**。子组件被点击时调用它，真正的修改在父组件里完成。这样每份数据只有一个主人，也只有主人能改。',
'**state** 是组件自己保存、会随用户操作变化的数据，下一节细讲。同一个值，在拥有它的组件里叫 state，传给孩子之后，在孩子眼里就是 props。两个兄弟组件要显示同一份数据时，把 state 放到它们共同的父组件里，再分别传下去，这叫**状态提升**。课件说“函数组件无状态、类组件有状态”是 2019 年以前的情况：React 16.8 加入 **Hooks**（`useState` 这类以 use 开头、让函数组件获得额外能力的函数）之后，函数组件也能有 state，现在的新代码基本都用函数组件。'],
['props 往下传数据；回调函数把“请帮我改”的请求往上传。','数据只在拥有它的组件里修改，其他组件通过 props 读取。','多个组件要用同一份数据 → 把 state 提升到它们共同的父组件。'],
table=dict(headers=['项目','props','state'],rows=[['属于谁','父组件，交给子组件读','组件自己'],['本组件能否修改','不能直接改；调用父组件传来的回调','能，但只能通过 setter / setState'],['常见内容','要显示的数据、配置项、回调函数','输入框内容、计数、是否展开']]),
example=example('jsx','''import { useState } from 'react';
function CounterButton({ count, onAdd }) {
  return <button onClick={onAdd}>数量：{count}</button>;
}
export default function Cart() {
  const [count, setCount] = useState(0);
  return <CounterButton count={count}
    onAdd={() => setCount(n => n + 1)} />;
}''','Cart 拥有 count，把值和 onAdd 回调一起传给 CounterButton。点击时，CounterButton 只是调用 onAdd，真正执行 `setCount` 的是 Cart。Cart 重新渲染，新的 count 再作为 props 传下去，按钮显示加 1。注意 `onClick={onAdd}` 是把函数本身交给按钮，等点击时才调用；`onClick={onAdd()}` 会在渲染时立刻调用，交给按钮的是它的返回值 undefined。'),
question=question('两个兄弟组件要同步显示同一个数量，应各自保存一份 state 吗？','通常不应该。各存一份就有两个源头，一个改了另一个不知道，显示会不一致。把 state 提升到共同父组件，两个孩子都从同一个值读取，需要修改时调用父组件传来的回调。'),links=[link('React：组件、事件与共享状态','https://react.dev/learn')],anchor=16))
r.append(section('State：每次渲染看到一份快照',[14,15,18],[
'先回到“组件就是函数”。函数每被调用一次，里面的局部变量都会重新创建，调用结束就消失。如果计数器写成 `let count = 0; count++`，下一次渲染又从 0 开始；而且改局部变量 React 并不知道，也就不会重新调用组件去刷新画面。所以组件需要两样东西：一个由 React 替你保存、下次渲染还在的值，和一个“值变了，请重新渲染”的通知方法。这两样合起来就是 **state**。',
'函数组件写 `const [count, setCount] = useState(0)`：0 是第一次渲染时的初始值，`count` 是本次渲染读到的值，`setCount` 是通知方法，常叫 **setter**。课件第 14–15 页是类组件的写法：在 `constructor`（创建组件对象时只运行一次的初始化函数）里写 `this.state = {date: new Date()}`，把数据挂在这个对象上；要改时调用 `this.setState({...})`。两种写法都只能通过 setter / setState 改值。直接写 `this.state.date = ...` 确实改了对象，但 React 没收到通知，画面不会更新。',
'关键是调用 setter 之后发生了什么。每次渲染时，`count` 只是一个普通常量，比如 0，在这一次函数调用里它永远是 0，这就是标题说的**快照**。`setCount(1)` 不会改动这个常量，只是交给 React 一张便条：“下次渲染用 1”。React 会等当前的事件处理函数整段跑完，把攒下的便条按顺序处理，然后才重新调用组件，新的那次调用里 `count` 才是 1。所以同一个处理函数里，紧跟在 setter 后面的 `console.log(count)` 打印的仍是旧值。',
'两种更新写法的差别就出在便条上写了什么。`setCount(count + 1)` 在写便条时就把值算好了：count 是 0，便条写“设成 1”；连写两次，两张便条都是“设成 1”，结果是 1。`setCount(n => n + 1)` 便条上写的是一个函数，意思是“拿前面便条处理完的结果，再加 1”；React 依次执行 0 → 1 → 2。这种传给 setter 的函数叫 **updater 函数**，新值要依赖旧值时就用它。',
'state 是对象时，两种组件的行为不同。类组件的 `setState({name: "B"})` 是**合并**：只改你写出来的字段，其他字段原样保留，所以课件说 setState 只能增加或修改属性、不会删掉属性。“浅合并”的“浅”指只看最外一层字段；如果某个字段本身是对象，它会被整个换掉，不会再往里合并。Hook 的 setter 是**替换**：你传什么，新 state 就是什么。`setUser({name: "B"})` 之后，原来的 age 字段就没了。只想改一个字段时写 `setUser(prev => ({...prev, name: "B"}))`：`...prev` 先把旧对象的所有字段复制进新对象，后面的 `name: "B"` 再把 name 覆盖掉。',
'为什么不直接写 `user.name = "B"` 或 `list.push(x)`？React 判断 state 有没有变，比的是“是不是同一个对象”（内存里的同一个位置），不会逐个字段去比。原地修改之后对象还是原来那个，React 会认为没变，可能跳过渲染。所以要造一个新对象或新数组再交给 setter，例如 `setList([...list, x])`。'],
['读代码时先写下“本次渲染里 state 等于多少”；在同一个处理函数里，它不会变。','setter 只是给下一次渲染留便条；新值依赖旧值时，用 `n => n + 1`。','类组件 setState 合并字段；Hook setter 整个替换，所以改对象要写 `{...prev, 字段: 新值}`。','对象和数组要新建一份再交给 setter，不要原地修改。'],
table=dict(headers=['写法（各写两次）','本次渲染的 count','两张便条','React 依次处理','下次渲染的 count'],rows=[['`setCount(count + 1)`','0','设成 1；设成 1','0 → 1 → 1','1'],['`setCount(n => n + 1)`','0','n+1；n+1','0 → 1 → 2','2']]),
example=example('jsx','''import { useState } from 'react';
export default function Counter() {
  const [count, setCount] = useState(0);
  function addTwo() {
    setCount(n => n + 1);
    setCount(n => n + 1);
    console.log(count);
  }
  return <button onClick={addTwo}>{count}</button>;
}''','第一次点击时，本次渲染的 count 是 0。两行 `setCount(n => n + 1)` 只是留了两张便条，`console.log(count)` 读的还是本次快照，打印 0。处理函数结束后，React 依次执行便条 0 → 1 → 2，再重新渲染，按钮显示 2。如果两行都改成 `setCount(count + 1)`，两张便条都是“设成 0 + 1”，按钮显示 1。'),
question=question('初始 n=5，同一事件中调用两次 setN(n+1)，与两次 setN(v=>v+1) 各得到多少？','前者得到 6：本次渲染 n 是 5，两张便条都写“设成 6”。后者得到 7：便条是两个“加 1”的函数，React 依次执行 5 → 6 → 7。'),links=[link('React：State 是快照','https://react.dev/learn/state-as-a-snapshot'),link('React：类组件 setState','https://react.dev/reference/react/Component')],anchor=15))
r.append(section('生命周期与 Effect：建立连接，也负责清理',[17],[
'组件在屏幕上有一段“生命”：第一次出现在页面上叫**挂载（mount）**，因为 props 或 state 变了而重新渲染叫**更新（update）**，从页面上移除叫**卸载（unmount）**。课件第 17 页的图画的是类组件在这三个阶段会自动调用哪些方法：`componentDidMount` 在挂载后调用，`componentDidUpdate` 在每次更新后调用，`componentWillUnmount` 在卸载前调用。图里的 `componentWillMount`、`componentWillReceiveProps`、`componentWillUpdate` 已被 React 标为过时，认得即可，新代码不要再用。',
'为什么需要这些时机？渲染函数应当是**纯**的：只根据 props 和 state 算出画面描述，不做别的事，因为 React 可能在任何时候多次调用它。可组件常常要和 React 管不到的东西打交道，比如定时器、`window` 上的事件监听、和服务器的长连接。这些叫**外部系统**：它们由你开启，就得由你关闭，React 不会替你关。挂载后开、卸载前关，生命周期方法就是放这类代码的地方。',
'函数组件用 `useEffect(setup, deps)` 做同样的事。setup 函数在画面更新到屏幕之后运行，负责开启连接；setup 可以 return 一个函数，叫**清理函数**，负责关掉这次开启的东西。第二个参数叫**依赖数组**，列出 setup 里用到、而且会变的值。React 每次渲染后检查这些值：只要有一个和上次不同，就先运行上一次的清理函数，再用新值运行 setup；组件卸载时也会运行清理函数。',
'写成 `[]`（空依赖数组）表示 setup 不依赖任何会变的值，所以只在挂载后运行，卸载时清理。不过开发环境的 **Strict Mode**（React 帮你找错的检查模式）会故意多走一遍“setup → 清理 → setup”，检查清理有没有写对。所以“空数组 = 只运行一次”不是可靠的说法；可靠的说法是“每次 setup 都有一次对应的清理”。'],
['渲染只负责计算画面；开定时器、加事件监听、连服务器放进 Effect。','开了什么就在清理函数里关掉什么：setInterval ↔ clearInterval，addEventListener ↔ removeEventListener。','依赖数组里有值变了 → 先清理旧的，再运行新的。'],
example=example('jsx','''import { useEffect, useState } from 'react';
export default function Clock() {
  const [now, setNow] = useState(() => new Date());
  useEffect(() => {
    const id = setInterval(() => setNow(new Date()), 1000);
    return () => clearInterval(id);
  }, []);
  return <time>{now.toLocaleTimeString()}</time>;
}''','挂载后 setup 运行，开一个每秒触发一次的定时器，每次调用 `setNow` 请求重新渲染，`<time>` 显示新时间。组件卸载时，React 调用 setup 返回的 `() => clearInterval(id)`，定时器停止。界面上的时间来自 state，定时器并没有直接去改 DOM。'),
question=question('为什么不能只 setInterval 而不在 Effect 中返回清理函数？','`setInterval` 开的定时器属于浏览器，不会因为组件消失而自动停止。不清理的话，组件卸载后它还在每秒运行；如果 Effect 重新执行，还会再开一个新的，定时器越积越多。清理函数就是用来撤销 setup 开启的东西的。'),links=[link('React：useEffect 与清理','https://react.dev/reference/react/useEffect')]))
r.append(section('React Bootstrap：状态控制组件行为',list(range(19,30)),[
'原版 Bootstrap 有两部分：CSS 负责外观（颜色、间距、圆角），一段 JavaScript 负责交互，比如点 × 关闭提示框、点按钮展开下拉菜单。这段 JS（旧版依赖 jQuery 库）是**命令式**的，意思是它一步步下命令：找到某个 DOM 节点，把它删掉，或者给它加一个 class。',
'这和 React 冲突。React 认为页面上那块 DOM 是它根据 state 生成的，它记着“当前画面是什么”。如果 Bootstrap 的 JS 背着 React 把节点删了，React 记的画面和真实页面就不一致，下次更新可能出错。React Bootstrap 的做法是把每个交互组件都重写成真正的 React 组件，交互由 state 决定；外观仍使用原来的 Bootstrap CSS。',
'课件第 24–25 页做了对比。原版提示框写 `class="alert alert-danger"`，再加 `data-dismiss="alert"` 属性，Bootstrap JS 看到这个属性就负责把它删掉。React 版写 `<Alert variant="danger" dismissible>`：`variant` 选外观，danger 是红色；`dismissible` 只负责画出 × 按钮。点 × 时，组件调用你传进去的 `onClose` 函数，你在里面把 state 改成 false，下次渲染就不再返回 Alert。提示框出不出现，始终由 state 决定。',
'用法就是普通的 import 加 props。`npm install react-bootstrap bootstrap` 下载两个包；`import Button from "react-bootstrap/Button"` 引入组件；还要单独 `import "bootstrap/dist/css/bootstrap.min.css"`（或用 CDN 链接）加载样式，否则组件没有 Bootstrap 的外观。课件里的 Jumbotron 是旧版本才有的组件，现在已经没有了；组件清单不用记，会读 props 和事件就行。'],
['原版 Bootstrap JS 直接改 DOM；React Bootstrap 让 state 决定界面。','装了包还要导入 Bootstrap CSS，否则没有样式。','`dismissible` 只画出 × 按钮；真正隐藏要在 `onClose` 里改 state。'],
example=example('jsx','''// React 项目中先安装 react-bootstrap 和 bootstrap
import { useState } from 'react';
import Alert from 'react-bootstrap/Alert';
import Button from 'react-bootstrap/Button';
import 'bootstrap/dist/css/bootstrap.min.css';
export default function Notice() {
  const [show, setShow] = useState(true);
  return show ? (
    <Alert variant="success" dismissible onClose={() => setShow(false)}>
      保存成功
    </Alert>
  ) : <Button onClick={() => setShow(true)}>再显示</Button>;
}''','show 初始为 true，显示绿色的“保存成功”。点 × 触发 onClose，执行 `setShow(false)`；重新渲染时三元运算走冒号后面那一边，显示“再显示”按钮。点按钮把 show 改回 true，提示框再次出现。整个过程没有任何代码直接删 DOM，界面只是跟着 show 变。'),
question=question('Alert 的 dismissible 和 onClose={() => setShow(false)} 分别做什么？','`dismissible` 让 Alert 画出关闭按钮；`onClose` 是按钮被点击后 React Bootstrap 调用的函数，你在里面把 show 改成 false。下一次渲染时 `show ? <Alert> : ...` 不再返回 Alert，提示框才真正从页面消失。'),links=[link('React Bootstrap：安装与 CSS','https://react-bootstrap.github.io/docs/getting-started/introduction/')],anchor=25))
r.append(section('React Native：同一组件思想，不同宿主界面',list(range(30,36))+[39,40,41],[
'React 本身只做一件事：根据数据算出画面描述。把描述真正画出来的是另一个包，叫**渲染器**。浏览器里的渲染器是 React DOM，它把描述变成 `<div>`、`<p>` 这些 DOM 节点。手机上的渲染器是 React Native，它把描述变成 iOS / Android 系统自带的界面控件，也叫**原生组件**，和用 Swift、Kotlin 写的 App 用的是同一种控件。React Native 不是在手机里打开一个网页。标题里的“宿主界面”就是渲染器最终画到的地方：浏览器 DOM，或者手机系统的控件。',
'手机系统里没有 DOM，所以 `div`、`p`、CSS 选择器都不能用，要换成 React Native 提供的组件：`View` 是容器，相当于 div；`Text` 显示文字，所有文字都必须放在 Text 里；`Image` 显示图片；`TextInput` 是输入框；`ScrollView` 是可以滚动的区域。组件、props、state、Hooks 的写法和网页版完全一样。',
'样式不写在 CSS 文件里，而是写成 JS 对象。属性名用 **camelCase**（驼峰式：去掉连字符，后面每个词首字母大写），`background-color` 写成 `backgroundColor`。尺寸直接写数字，如 `fontSize: 18`，单位是**逻辑像素**，也就是系统按屏幕密度换算后的单位，同一个数字在高清屏和普通屏上看起来差不多大，所以不写 "18px"。布局默认用 flexbox，而且默认 `flexDirection` 是 column（竖着排），和网页默认横着排相反。',
'课件第 32 页的架构图是这样分工的：你的 JS 代码在手机上的一个 JS 引擎（图中是 JavaScriptCore）里运行，通过 **bridge**（桥）把“要显示什么”的消息发给原生端，原生端负责真正画界面。这是旧架构，新版本可以换用别的引擎，通信方式也改成了直接调用。考试只需记住分工：JS 负责逻辑，原生端负责画。'],
['同一套 React 写法，换一个渲染器：React DOM 画成网页 DOM，React Native 画成手机原生控件。','View / Text 代替 div / p；样式是 camelCase 的 JS 对象，尺寸写数字，不带单位。','React Native 的 flex 默认竖排（column）。'],
example=example('jsx','''import { View, Text, StyleSheet } from 'react-native';
export default function Hello() {
  return <View style={styles.page}>
    <Text style={styles.title}>Hello Native</Text>
  </View>;
}
const styles = StyleSheet.create({
  page: { flex: 1, alignItems: 'center', justifyContent: 'center' },
  title: { fontSize: 18, fontWeight: 'bold', color: '#922636' }
});''','`flex: 1` 让 View 占满剩余空间。flex 布局里，元素排列的方向叫**主轴**，和它垂直的方向叫**交叉轴**。这里默认竖排，主轴是上下方向，`justifyContent: "center"` 让内容上下居中；交叉轴是左右方向，`alignItems: "center"` 让内容左右居中。结果是 18 号粗体文字显示在屏幕正中间。'),
question=question('React Native 的 View、Text 可以直接用 div、p 替换吗？','不可以。手机系统里没有 DOM，React Native 也不认识 div、p；View 和 Text 会被翻译成 iOS / Android 的原生控件。能共用的是 React 的组件、props、state 写法，不是 HTML 标签和 CSS。'),links=[link('React Native：核心组件与原生组件','https://reactnative.dev/docs/intro-react-native-components')],anchor=39))
r.append(section('Expo、环境配置与其他工具：按需查阅',[36,37,38,42,43,44,45],[
'**Expo** 是给 React Native 用的一套开发工具：在电脑上启动开发服务器，手机装 Expo Go App，扫二维码就能在真机上运行项目，改了代码会自动刷新。手机要和电脑在同一个局域网里，才能连上电脑上的服务器。课件里的 Node v6 等版本号是当时的要求，现在不适用。',
'Flutter、Xamarin、Ionic / Cordova 是其他跨平台方案，可以按“界面最后怎么画出来”来区分：React Native 和 Xamarin 使用系统的原生控件；Flutter 用自带的引擎自己画；Ionic / Cordova 在 App 里嵌一个浏览器窗口（WebView）来显示网页。发布时间、热度百分比和安装命令都不用记。'],
['工具只是用来运行和预览，代替不了对组件和 state 的理解。','背景页可跳过，真要配置环境时再查对应版本的文档。']))
r[-1]['kind']='background'
build('react','React · 重点串讲','整讲只有一条主线：界面由数据决定。你写一个函数，说明“数据是这样时，屏幕该长什么样”；数据变了，React 再调用一次这个函数，把前后两次结果的差别改到页面上。JSX、props、state、Effect 都是这条主线上的零件。课件的类组件写法要能读懂，同时补上现在通用的函数组件与 Hooks。',['看到 JSX 能说出它显示什么，以及每个值是从哪个组件传来的。','给一段更新 state 的代码，能推出点击后的界面和当次 console.log 打印的值。','能说明 Effect 为什么要返回清理函数，以及 React Bootstrap、React Native 各自替换了什么。'],r,'''
React 主题|本讲把界面拆成组件，用 props 与 state 决定显示内容，再延伸到组件库和手机原生界面。
React 内容地图|主线是 JSX、组件、state 与生命周期；Hooks、路由等是做完整应用时再组合进来的能力。
React 的起源|历史动机是让复杂交互里的数据和界面保持一致；创建时间和人物不需要记。
React 的定位|React 只负责界面；路由、数据请求、后端要靠其他库和服务组合。
采用 React 的公司|公司标志只说明用的人多，不需要背清单。
React 特性|单向数据流：数据只从父传子；Virtual DOM：用内存里的 JS 对象描述画面，比较后少改 DOM；SSR：服务器先生成 HTML，需要专门配置。
React 的设计原则|把界面拆成组件，用数据描述画面；数据改变后由 React 负责更新页面。
JSX 的写法|className 是 JSX 里的 class 属性；花括号里写会得到值的 JS 表达式，引号里是固定字符串。
JSX 转换原理|JSX 编译后是 React.createElement(类型, 属性, 子内容) 调用，返回描述画面的普通对象；新版工具生成 jsx()/jsxs()，作用相同。
从页面识别组件|导航、列表、搜索框都可以各自成为组件；按“能复用的结构”和“谁拥有哪份数据”来划边界。
函数与类组件|组件接收 props、返回画面描述。类组件在 render() 方法里返回，函数组件直接 return。
旧分类的限制|“函数组件无状态”是早期说法；React 16.8 之后，函数组件可以用 useState 等 Hooks 保存状态。
Welcome 的 props|同一个 Welcome 分别收到 Sara、Cahal、Edite 时显示不同名字，组件代码只写一份。
Clock 类的初始化|constructor 在组件对象创建时运行一次：先 super(props) 让父类完成初始化，再把初始 date 存进 this.state；render() 读 this.state 返回画面。
setState 与状态更新|setState 只是请求下一次渲染，不改本次读到的值；类组件只改写出的字段、保留其他字段，Hook setter 用新值整个替换。
State 与 props 的关系|父组件的 state 传给孩子后就是孩子的 props；要改共享数据，得回到拥有它的组件去改。
生命周期图|挂载（出现）、更新（重新渲染）、卸载（移除）三个阶段各有回调；Will 开头的三个方法已过时，重点是 DidMount 开的连接要在 WillUnmount 里关掉。
快速入门主题|条件渲染、列表、事件、共享状态是组件的日常写法。列表每项要有 key：一个能代表这条数据的稳定 ID，React 靠它在重新渲染时认出“还是这一项”；用数组下标当 key，插入或重排后会认错。
React Bootstrap 概览|用 React 组件重写 Bootstrap 的交互，外观仍用 Bootstrap CSS；两者版本要对应。
为什么重写 Bootstrap JS|原版 JS 直接删改 DOM，会让 React 记的画面和真实页面不一致；改用 state 控制交互就没有这个问题。
npm 安装组件库|安装 react-bootstrap 与 bootstrap 只是下载包，代码里还要导入组件，并加载 Bootstrap CSS。
通过 CDN 加载 CSS|CSS 也可以用外链加载；CSS 只管外观，不会替你处理 state 和点击事件。
按组件导入|单独导入 Button，用到什么导入什么；按钮做什么由你传的 props 和事件回调决定。
原始 Bootstrap Alert|旧 HTML 靠 class 和 data-dismiss 属性，由 Bootstrap JS 找到节点并删除，这是直接改 DOM 的做法。
React Alert|variant 决定颜色风格，dismissible 画出关闭按钮，onClose 里改 state 决定是否继续显示。
组件文档目录|按钮、表单、导航都可以复用；会读 props 和事件比背组件名有用。
组件与状态控制|拥有 state 的组件把值传给界面组件，用户操作再通过回调请求修改 state，整套组件库都是这个用法。
组合组件示例|Container、Button、Toast 可以组合使用；课件中的 Jumbotron 是旧版组件，新版已经没有。
React Bootstrap 参考|导入路径、props 或版本有疑问时查官方文档，不必记本页网址。
React Native 主题|从浏览器换到手机，React 的组件写法不变，但画出来的界面元素不同。
DOM 与 Native 渲染|React 算出画面描述，渲染器负责画：React DOM 画成浏览器 DOM 节点，React Native 画成手机原生控件，所以能用的标签不同。
Native 架构示意|图中 JS 代码在 JavaScriptCore 引擎里运行，通过 bridge 把消息传给原生端绘制；这是旧架构，新版本已有变化。
React 与 React Native|React 定义组件、props、state 这套写法；React Native 把它画成手机原生界面。Node 只在电脑上运行开发服务器等工具，不在手机上画界面。
Native 核心组件|View 是容器，Text 显示文字，Image 显示图片，TextInput 是输入框，ScrollView 是可滚动区域。
Native 样式|样式是 JS 对象，属性名用驼峰式；fontSize:18 是数字，不是 CSS 里的 "18px" 字符串。
安装环境的旧要求|课件列出的是当时的版本要求，不要照着安装旧版 Node；配置细节按当前文档。
Expo Go 预览流程|电脑启动开发服务器，手机扫码连上即可预览；两台设备要在同一个网络里。
Expo 开发环境|Expo 只是帮你搭工具链和预览，组件逻辑仍由 props、state 和事件决定。
Hello World Native 源码|View 包住 Text，一个是容器，一个显示文字，对应手机原生控件，不是 HTML 的 div 和 p。
Hello World 样式|flex:1 占满剩余空间；默认竖排，justifyContent 管上下（主轴），alignItems 管左右（交叉轴）。
iOS 与 Android 输出|同一段 React Native 代码在两个系统上各自显示原生控件，细节外观可能略有不同。
Native 参考资料|文档用来查组件和平台差异，链接和安装步骤不用背。
其他跨平台方案|Flutter、Xamarin 是别的技术路线；先分清用什么语言写、界面最后怎么画出来，不背年份。
Ionic 与 Cordova|在 App 里嵌一个浏览器窗口（WebView）显示网页，和 React Native 直接使用原生控件不同。
生态热度图|热度会随时间变化，不能用来推导程序结果，不用记。
''',['DOM 一讲讲的是真实节点；React 在它上面加了一层“数据决定画面”的组件模型。','React 在浏览器里发请求，Node 后端返回数据，两边用 JSON 交换。'],['说清 props、state、回调函数各自归哪个组件管。','推导 setCount(count + 1) 写两次和 setCount(n => n + 1) 写两次的结果差别。','指出旧生命周期方法和“函数组件无状态”说法的问题。','用 View / Text 和 div / p 对比 React Native 与网页。'])

# NODE
r=[]
r.append(section('Node：浏览器外执行 JavaScript',[1,2,3,4],[
'JavaScript 代码本身只是文本，要有一个程序读懂并执行它，这个程序叫 **JS 引擎**，Chrome 用的引擎叫 V8。引擎只会算数、调函数，不会读文件，也不会画网页。浏览器在引擎外面又提供了 `window`、`document`、`fetch` 等功能，这些由外层环境额外提供的功能叫**宿主 API**。**Node.js** 做的事情是：把 V8 拿出来单独运行，换上另一套宿主 API，比如读写文件、开网络端口、启动进程。这样一套“引擎 + 宿主 API”合起来叫**运行时**。所以 Node 不是新语言，也不是浏览器，在 Node 里没有 `window` 和 `document`。',
'服务器的大部分时间花在等待上：等硬盘把文件读出来，等数据库回复，等网络数据到达。这类和外部设备打交道的操作叫 **I/O**（输入 / 输出）。Node 的做法叫**非阻塞 I/O**：发起读文件的请求后不干等，先去处理别的请求；文件读好了，再回来执行你事先交代好的处理函数。负责“谁的结果到了就轮到谁”的调度机制叫**事件循环**。',
'要注意，Node 执行你的 JS 代码只用一个**线程**（可以理解为一条“一次只能做一件事”的执行流水线）。非阻塞只针对 I/O 等待：等待交给操作系统，流水线腾出来干别的。但如果你的 JS 自己在做一个要跑 5 秒的计算循环，这条流水线就被占满 5 秒，事件循环轮不到别的回调，所有其他请求都要排队。',
'课件目录里提到 Authentication 和 Angular，但正文主要讲的是 Node 的核心 API、模块、HTTP 服务器、框架和常用包。复习按正文来，不要把目录里一行标题扩展成没讲过的完整认证系统。'],
['Node = V8 引擎 + 文件、网络等宿主 API；没有 window、document。','非阻塞 I/O：等待的时候去干别的，结果到了再回来处理。','只有一个线程执行 JS：I/O 等待不阻塞，但长时间的计算会阻塞。'],
example=example('js','''console.log('A');
setTimeout(() => console.log('B'), 0);
console.log('C');''','输出 A、C、B。`setTimeout(fn, 0)` 的意思是“至少等 0 毫秒后，把 fn 排进待执行队列”，并不是“立刻执行”。事件循环要等当前这段同步代码（打印 A 和 C）全部跑完，流水线空出来，才去队列里取 fn，所以 B 最后出现。'),
question=question('Node 使用非阻塞 I/O，为什么一个 5 秒的同步 while 循环仍让其他请求变慢？','因为执行 JS 的只有一个线程。while 循环在这 5 秒里一直占着它，事件循环没机会去执行其他请求的回调。非阻塞只是说“等 I/O 时不占线程”，不会把你自己的计算搬到别的线程去。'),anchor=4))
r.append(section('发布、工具热度与安装历史：按需查',[5,25,31,34,35],['版本支持周期、框架热度、旧的 AWS 编译命令、安装截图和链接都是环境背景。现在安装应选项目支持的版本，不要照抄课件多年以前的版本号，也不要用 sudo（管理员权限）去运行普通的学习程序。','这组页面不涉及新的代码规则。复习先放在模块、异步结果、HTTP 请求和路由流程上。'],['版本发布时间、热度排名和旧编译步骤都不用背。']))
r[-1]['kind']='background'
r.append(section('CommonJS 与 ES Modules',[6,7],[
'程序大了要拆成多个文件，一个文件要用另一个文件里的函数，就需要“导出”和“导入”的规则，这套规则叫**模块系统**。Node 有两套。**CommonJS**（CJS）是 Node 早期自己的规则：用 `module.exports = ...` 导出，用 `const x = require("./x")` 导入。**ES Modules**（ESM）是后来写进 JavaScript 语言标准的规则，浏览器也支持：用 `export` 导出，用 `import` 导入。',
'Node 要先知道一个文件按哪套规则运行。看扩展名：`.cjs` 按 CommonJS，`.mjs` 按 ESM；普通 `.js` 由同目录 package.json 里的 `"type"` 字段决定，写 `"module"` 就按 ESM。两套规则下可用的名字不同：ESM 文件里默认没有 `require`。课件第 12 页用 `require` 却把文件命名为 `.mjs`，运行会报错，本版把它改成了 `.cjs`。',
'ESM 的 import 必须写在文件顶层、路径是固定字符串，所以工具不运行代码就能看出“谁依赖谁”。打包工具借此删掉从没被导入过的代码，这叫 **tree shaking**（像摇树把枯叶摇掉）；这是打包工具做的，Node 本身不会自动删代码。ESM 还支持 `import()` 在运行中按需加载，以及在文件顶层直接写 `await`（top-level await）。用哪套模块系统，和你的业务函数是不是异步，是两件不相干的事。'],
['CJS：require / module.exports；ESM：import / export。','.cjs 按 CJS，.mjs 按 ESM；.js 看 package.json 的 type。','在 Node 的 ESM 里，导入相对路径通常要写完整扩展名，如 `./math.mjs`。'],
example=example('js','''// math.mjs
export const twice = n => n * 2;

// app.mjs（另一个文件）
import { twice } from './math.mjs';
console.log(twice(3)); // 6''','把两段分别存成 math.mjs 和 app.mjs，运行 `node app.mjs`，打印 6。两个文件都是 .mjs，所以都按 ESM 运行，import / export 能对上。浏览器也支持 ESM，但 `node:fs` 这类 Node 专属模块搬到浏览器里就不存在了。'),
question=question('一个 run.mjs 中直接写 const fs = require("fs")，为什么可能报 require is not defined？','扩展名 .mjs 让 Node 按 ESM 规则运行这个文件，而 ESM 里默认没有 require 这个函数。改写成 `import fs from "node:fs"`，或把文件改名为 .cjs。'),links=[link('Node：ECMAScript modules','https://nodejs.org/api/esm.html')]))
r.append(section('fs：回调、Promise、同步调用',[9,12,13],[
'`fs`（file system）是 Node 读写文件的模块。同一个“读文件”有三种写法，区别在于**结果在哪里交给你**。同步版 `readFileSync` 直接把内容作为返回值，但读完之前整条线程停住，别的事都做不了。回调版 `readFile(path, callback)` 立刻返回，读完后调用你给的函数，并把结果作为参数 `(err, data)` 传进去：err 有值说明出错，没错时 err 是 null，内容在 data 里。Promise 版来自 `fs/promises`，它返回一个 **Promise**（一个代表“将来会有结果”的对象），配合 `await` 使用。',
'`await` 的意思是“这个 async 函数先暂停在这里，等结果到了再往下走”。暂停的只是这一个函数，线程会去处理其他工作，Node 进程并没有停。出错时 Promise 会变成失败状态，`await` 会把它当作异常抛出，所以要用 `try/catch` 接住。',
'读出来的是什么类型？文件在硬盘上就是一串字节。不指定编码时，你拿到的是装着原始字节的 Buffer（下一节讲）；指定 `"utf8"` 时，Node 会按 UTF-8 规则把字节翻译成字符串。还有一个常见错误：回调版 `readFile` 的返回值不是文件内容，内容只会出现在回调的 data 参数里，调用后的下一行是拿不到的。'],
['先找“结果在哪里出现”：返回值、回调参数，还是 await 的结果。','回调版先检查 err 再用 data；await 版用 try/catch 接错误。','不指定编码得到 Buffer，指定 utf8 得到字符串。'],
example=example('js','''// read.mjs；先在同一目录准备 message.txt
import { readFile } from 'node:fs/promises';
console.log('开始');
try {
  const text = await readFile('./message.txt', 'utf8');
  console.log(text.trim());
} catch (error) {
  console.log('读取失败：', error.code);
}
console.log('结束');''','message.txt 内容是 hello 时，依次输出“开始 / hello / 结束”。文件不存在时，await 抛出错误，进入 catch，输出“开始 / 读取失败： ENOENT / 结束”；ENOENT 是“没有这个文件或目录”的错误代码。`await` 让这段代码按顺序等待读取完成，等待期间 Node 仍能处理别的 I/O。'),
question=question('const result = fs.readFile(path, callback) 后立即打印 result，能得到文件内容吗？','不能。回调版 readFile 调用后立刻返回（返回值是 undefined），这时文件还没读完。内容要等读完后，作为 data 参数传进 callback。'),links=[link('Node：文件系统 API','https://nodejs.org/api/fs.html')],anchor=13))
r.append(section('Buffer：字节与字符串编码',[10,11],[
'计算机存储和传输的都是**字节**（byte，8 个二进制位，能表示 0–255 的一个数）。文件、网络数据本质上都是一串字节。**Buffer** 就是 Node 用来装一串原始字节的对象。',
'字符串是“字符”层面的东西，比如“中”。要把字符变成字节，就得有一张对照规则，这叫**编码**。UTF-8 是最常用的编码：英文字母占 1 个字节，常见汉字占 3 个字节。所以“字符个数”和“字节个数”不一定相同。JS 字符串的 `.length` 数的是 UTF-16 编码下的单位（code unit）个数，常见汉字占 1 个，部分 emoji 占 2 个；`Buffer.length` 数的是字节数。',
'同一串字节可以用不同方式写给人看：**hex**（十六进制）每个字节写成两个 0–f 的字符；**base64** 用 64 个可打印字符表示二进制数据，方便放进只能传文本的地方。它们只是换一种写法，任何人按同样规则都能还原，所以是编码，不是加密，不能用来保密。'],
['Buffer = 一串原始字节；字符串和字节之间靠编码转换。','`Buffer.length` 数字节；字符串 `.length` 数 UTF-16 单位，两者可能不同。','hex、base64 是编码，谁都能还原，不是加密。'],
example=example('js','''const bytes = Buffer.from('中', 'utf8');
console.log('中'.length);       // 1
console.log(bytes.length);      // 3
console.log(bytes.toString('hex'));    // e4b8ad
console.log(bytes.toString('base64')); // 5Lit
console.log(Buffer.from('5Lit', 'base64').toString('utf8')); // 中''','“中”按 UTF-8 编码是 e4、b8、ad 三个字节，所以 Buffer 长度是 3；在 JS 字符串里它只占 1 个 UTF-16 单位，所以 `.length` 是 1。把这三个字节写成 base64 是 5Lit，再按 base64 解回字节、按 UTF-8 翻译成字符，又得到“中”。'),
question=question('Buffer.from("中").length 为什么不是 1？','Buffer.from 默认按 UTF-8 编码，“中”在 UTF-8 里占 3 个字节，而 Buffer 的 length 数的是字节数，不是字符数。')))
r.append(section('断言、测试与静态检查',[14,17],[
'**断言（assert）**就是在代码里写一句“这里应该是这样”，比如 `assert.equal(1 + 2, 3)`；不成立就立刻抛出错误。**测试**是把很多断言组织起来，每次改完代码都能一键重新运行，确认原来能用的功能没有被改坏。课件里 `1 == 2` 是故意写错的例子，用来展示断言失败时的报错长什么样，不是 assert 出了问题。',
'**lint**（静态检查）是不运行代码、只读源码来找问题，比如变量声明了没用、少写了分号、用了容易出错的写法。它先把代码解析成一棵语法树（AST，abstract syntax tree），再按规则检查这棵树的结构。因为它不运行代码，所以只能发现“写法”问题，发现不了“算错了”的问题。语法正确、lint 也通过，结果照样可能是错的。'],
['assert / test 通过实际运行来检查结果对不对。','lint 只读代码不运行，替代不了测试。'],
example=example('js','''// sum.test.mjs；运行 node --test sum.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
test('两个数相加', () => {
  assert.equal(1 + 2, 3);
});''','`assert.equal(实际值, 期望值)`：1 + 2 算出 3，等于期望的 3，测试通过；把期望改成 4 就会失败并报错。`assert/strict` 是严格版，比较时用 `===`，不会把数字 3 和字符串 "3" 当成相等。'),
question=question('程序把 1+2 写成了 1+3，但语法完全正确。Lint 一定能发现吗？','不能保证。1+3 是完全合法的写法，不违反任何静态规则；只有运行代码并用 `assert.equal(result, 3)` 这样的测试去核对结果，才能发现算错了。')))
r.append(section('Streams 与 pipeline：边读边处理',[15],[
'`readFile` 会把整个文件一次读进内存。文件有 4GB，内存就要先腾出 4GB。**流（stream）**的做法是把数据切成一小块一小块：读一块、处理一块、写一块，内存里同时只留几块。流分三种角色：**可读流**负责产出数据（如从文件读），**可写流**负责接收数据（如写进文件），**转换流**一边接收一边输出加工后的数据，比如 gzip 压缩：输入普通字节，输出压缩后的字节。',
'**pipeline** 把几个流首尾接起来：可读 → 转换 → 可写。它还处理两件容易出错的事。一是**背压**：如果写入比读取慢，pipeline 会让读取暂停，等写入跟上，避免数据在内存里越堆越多。二是错误传递：链条中任何一环出错，整条链都会停下并报告错误。用 Promise 版的 pipeline 并 `await` 它，才能确认整条链真的跑完了；只是把流创建出来，不代表写入已经完成。'],
['可读流 → 转换流 → 可写流，用 pipeline 串起来。','背压：下游慢，上游就暂停，内存不会无限堆积。','流减少了一次性占用的内存，但不是完全不用内存。'],
example=example('js','''// gzip.mjs；先准备 input.txt
import { createReadStream, createWriteStream } from 'node:fs';
import { pipeline } from 'node:stream/promises';
import { createGzip } from 'node:zlib';
try {
  await pipeline(createReadStream('input.txt'),
    createGzip(), createWriteStream('input.txt.gz'));
  console.log('压缩完成');
} catch (error) {
  console.error('压缩失败：', error.message);
}''','input.txt 一块块被读出，经过 gzip 压缩，再一块块写进 input.txt.gz。只有整条 pipeline 成功结束，await 才往下走，打印“压缩完成”；input.txt 不存在时，读取流报错，整条链停止，进入 catch。'),
question=question('为什么处理大文件时可能选 stream 而不是 readFile？','readFile 要先把整个文件装进内存才能交给你；stream 一块块处理，内存里同时只有几块，再加上背压控制速度，大文件也不会把内存撑爆。')))
r.append(section('HTTP：请求对象进入，响应对象出去',[8,16],[
'Web 服务器做的事很简单：收到一个 HTTP 请求，回一个 HTTP 响应。`createServer((req, res) => {...})` 是把这个函数登记为“每来一个请求就调用一次”的处理函数。**req**（request）是 Node 根据收到的请求做出的对象，里面有 method（GET、POST 等）、url（路径和查询参数）、headers（请求头）。**res**（response）是你用来写回复的对象：`res.writeHead(200, {...})` 设定状态码和响应头，`res.end(内容)` 写入正文并告诉 Node“这次回复写完了，可以发出去了”。',
'光创建服务器还不会收到请求。`server.listen(9090)` 才让它开始在 9090 号**端口**上等待连接。端口是一台机器上区分不同服务的编号，浏览器访问 `http://127.0.0.1:9090` 就是连到这台机器的 9090 号端口。',
'Node 自带的 http 模块很底层：它不帮你按路径分发请求（那叫**路由**，要自己写 if 判断），也不帮你把请求正文解析成 JSON。req 其实是一个可读流（正文要一块块读），res 是一个可写流。另外，`http.get` 是反过来的角色：让 Node 当客户端，去请求别人的服务器。'],
['createServer 登记处理函数，listen 才开始在端口上接收请求。','从 req 读方法、路径、请求头；用 res 写状态码、响应头和正文，end 结束。','Node 原生 http 不自带路由和 JSON 解析。'],
example=example('js','''// server.mjs；运行 node server.mjs
import { createServer } from 'node:http';
createServer((req, res) => {
  const path = new URL(req.url, 'http://localhost').pathname;
  if (req.method === 'GET' && path === '/hello') {
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ message: 'Hello' }));
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('Not found');
  }
}).listen(9090, '127.0.0.1');''','访问 GET http://127.0.0.1:9090/hello：方法和路径都对上，返回状态码 200、类型为 JSON 的正文 {"message":"Hello"}。访问 /missing 或用其他方法：走 else，返回 404 和 Not found。`new URL(...).pathname` 用来去掉 ? 后面的查询参数，只留路径。127.0.0.1 是**回环地址**，表示“本机自己”，只有本机能连上。'),
question=question('createServer 已创建但没有调用 listen，浏览器能连到指定端口吗？','不能。createServer 只是造好了服务器对象、登记了处理函数；调用 listen 之后，它才开始占用端口、接收连接。'),anchor=16))
r.append(section('包与框架：哪些能力由谁提供',[18,19,20,22,23,24],[
'别人写好、发布出来供你复用的代码叫**包**（package）。**npm** 是 Node 的包管理工具：`npm install express` 从网上下载 express 包放进项目的 node_modules 文件夹。项目根目录的 **package.json** 记录项目依赖哪些包、允许的版本范围，以及 `npm run 名字` 能执行的命令（scripts）。**lockfile**（package-lock.json）记录这次实际装上的每个包的精确版本，别人照着它安装，能得到完全相同的依赖。`fs`、`http` 是 Node 自带的，不需要安装。',
'用原生 http 写服务器，每个项目都要重复写路由判断、正文解析、输入检查。**框架**把这些重复工作做好，你只写业务部分。几个常用的概念：**路由**是“方法 + 路径 → 哪个函数来处理”的对照表；**中间件**（middleware）是插在请求处理流程中间的函数，每个请求都会依次经过它们，适合做记日志、检查登录这类通用工作；**schema** 是对数据格式的描述，比如“name 必须是字符串、至少 1 个字符”，框架按它自动检查输入。',
'课件对几个框架的对比：Fastify 用插件、schema 和 hooks（在请求流程特定时刻自动调用的函数）组织代码；Hono 把请求和响应包在一个 Context 对象 `c` 里，中间件里 `await next()` 表示“先去执行后面的处理，完了再回到这里”；Elysia 把类型和 schema 直接写在路由定义旁边。课件里有些说法已经过时：Express 5 能自动接住 async 路由里抛出的错误，不能说 Express 不支持 async/await。考的是这些概念的分工，不是哪个框架最快。'],
['npm 下载包；package.json 记录依赖范围和脚本，lockfile 记录精确版本。','框架只是替你做重复工作，HTTP 请求和响应的本质不变。','不可信的输入要先按 schema 检查，再交给业务代码使用。'],
table=dict(headers=['工具 / 概念','作用','例子'],rows=[['npm','下载依赖、运行脚本','npm install express'],['路由','方法 + 路径 → 处理函数','GET /users/:id'],['解析（parse）','把收到的字节变成 JS 数据','JSON 正文 → req.body'],['验证（validate）','检查数据是否符合要求','name 必须是非空字符串'],['中间件 / hook','在请求流程中插入通用处理','记日志、检查登录、统一处理错误']]),
example=example('js','''// Hono 中间件片段（需已创建 app）
app.use('*', async (c, next) => {
  console.log('before');
  await next();
  console.log('after');
});
app.get('/hello', c => {
  console.log('handler');
  return c.text('Hello');
});''','`app.use("*", ...)` 让每个请求都先经过这个中间件。GET /hello 时：中间件先打印 before；`await next()` 把控制权交给后面的路由处理函数，打印 handler；处理函数结束后回到中间件，打印 after。所以顺序是 before → handler → after，中间件像一层外壳包住了后面的处理。这段需要在 Hono 项目里运行。'),
question=question('JSON parser 与 schema validator 是同一件事吗？','不是。parser 只负责把 JSON 文本翻译成 JS 对象，只要格式合法就成功；validator 再检查这个对象是否符合业务要求，比如有没有 name 字段、是不是字符串、长度够不够。'),links=[link('Express 5：异步错误处理','https://expressjs.com/en/guide/error-handling/')],anchor=23))
r.append(section('Express：沿着请求走一遍',[21],[
'Express 把每个请求依次交给你注册的函数，按 `app.use` / `app.get` 写的先后顺序。每个中间件拿到三个参数 `(req, res, next)`：调用 `next()` 表示“我处理完了，交给下一个”；调用 `res.json(...)` 之类发送响应，表示“这次请求到此为止”。发完响应后通常写 `return`，免得代码继续往下跑，又尝试发第二次响应而报错。',
'请求里的数据来自三个不同位置，Express 把它们放进三个不同的地方。拿 `GET /users/7?sort=name` 来说：路由写成 `/users/:id`，冒号表示这一段是变量，7 会放进 **`req.params.id`**；问号后面的 `sort=name` 是查询参数，放进 **`req.query.sort`**；POST 请求正文里的 JSON 数据放进 **`req.body`**。正文原本只是一串字节，必须先经过 `express.json()` 这个中间件解析，req.body 才有内容，所以它要注册在读取 body 的路由前面。params 和 query 里的值都是字符串（7 是 "7"），使用前还要检查。',
'不是每个 `app.use` 都一定会被执行。课件的静态文件中间件找到文件后会直接发出响应、不调用 next，排在它后面的日志中间件就轮不到了。看 Express 代码时，要盯着“谁调用了 next，谁结束了响应”。'],
['顺序：解析正文 → 检查输入 → 业务处理 → 发出响应。','`/users/:id` 的 id 在 params，? 后面的在 query，JSON 正文在 body。','中间件不调用 next 又发了响应，后面的就不会执行。'],
example=example('js','''// app.mjs；先 npm install express，再 node app.mjs
import express from 'express';
const app = express();
app.use(express.json());
app.use((req, res, next) => {
  console.log(req.method, req.path);
  next();
});
app.get('/users/:id', (req, res) => {
  res.json({ id: req.params.id, sort: req.query.sort ?? 'name' });
});
app.post('/users', (req, res) => {
  if (typeof req.body?.name !== 'string' || !req.body.name.trim()) {
    return res.status(400).json({ error: 'name is required' });
  }
  res.status(201).json({ name: req.body.name.trim() });
});
app.listen(3000, '127.0.0.1');''','GET /users/7?sort=date：依次经过 JSON 解析和日志中间件，进入第一个路由，返回 200 和 {"id":"7","sort":"date"}，id 是字符串 "7"。POST /users，请求头 Content-Type 为 application/json，正文 {"name":" Ada "}：name 是非空字符串，返回 201（“已创建”）和去掉首尾空格的 {"name":"Ada"}。正文是空对象或 name 不是字符串时，返回 400（“请求有误”）。这个例子只演示检查和响应，没有真的存进数据库。'),
question=question('为什么把 express.json() 放在 POST 路由后面可能导致 req.body 不可用？','Express 按注册顺序执行。POST 路由先执行时，正文还没被 express.json() 解析，req.body 是空的；而路由已经发出响应、请求结束了，排在后面的解析器根本不会再被调用。')))
r.append(section('常用包：按问题分类，不背清单',[26,27,28,29,30],[
'课件列了很多包，按“它解决哪类问题”来记就不会乱。**CORS**：浏览器默认不让 A 网站的脚本读取 B 网站的响应；B 的服务器可以在响应头里写“允许 A 读取”，这套机制叫 CORS（跨源资源共享），cors 包帮你加这些响应头。它只管浏览器能不能读，不检查用户是谁，所以不是认证。`express.json` 负责把 JSON 正文解析成对象。**Socket.IO** 让服务器和浏览器保持一条长期连接，双方随时可以互发消息，适合聊天、实时通知。MongoDB driver 负责连接 MongoDB 数据库；Mongoose 在它上面加了一层，用 schema 描述数据结构，把数据库里的记录当成 JS 对象来操作。**Passport** 帮你组织各种登录方式（账号密码、Google 登录等）。',
'fetch 和 axios 是让程序去请求别的服务器的 **HTTP 客户端**。fetch 有个容易错的地方：服务器回了 404 或 500，fetch 仍然算“成功拿到了响应”，Promise 正常完成，只是 `response.ok` 是 false；只有网络断了、域名找不到这类根本没收到响应的情况，Promise 才会失败、进入 catch。',
'xml2js 把 XML 文本转成 JS 对象，用法是回调风格：先检查 err，再用 result。转换格式只是换个形式表示数据，不会检查业务规则，也不会存进数据库。'],
['CORS 管浏览器能不能读响应，认证管用户是谁，解析管格式转换，数据库管存储，各是一层。','fetch 收到 404 不会进 catch，要自己检查 `response.ok`。'],
example=example('js','''// xml.cjs；先 npm install xml2js
const { parseString } = require('xml2js');
parseString('<root>Hello xml2js!</root>', (err, result) => {
  if (err) return console.error(err.message);
  console.log(result.root); // Hello xml2js!
});''','XML 解析成功，err 为 null，result 是 `{root: "Hello xml2js!"}`，所以打印 Hello xml2js!。文件用 .cjs 是因为这里用了 require。更复杂的 XML，比如同名标签出现多次，会被转成数组，不要以为所有 XML 都转成这种简单形状。'),
question=question('fetch 得到 HTTP 404，是否一定进入 catch？','不会。服务器回了 404，说明网络通信是成功的，fetch 会正常返回一个 status 为 404、ok 为 false 的响应对象，需要代码自己检查 ok 或 status。只有网络失败、根本没收到响应时才进 catch。'),anchor=29))
r.append(section('云 SDK 与部署监听地址',[32,33],[
'**SDK**（软件开发工具包）是云服务商提供的一组函数，让你的程序能调用他们的服务，比如往 AWS 的存储里上传文件。在自己电脑上调用 AWS SDK，只说明你的程序在使用 AWS 的服务，并不等于程序已经部署到 AWS 上运行。部署是另一件事：把整个程序交给云平台，由它的机器来运行。',
'程序放到云平台的**容器**（一个隔离的小运行环境）里时，有两个常见要求。一是端口：平台会通过环境变量 `PORT` 告诉你该监听哪个端口，程序要读它，不能写死。二是监听地址：127.0.0.1 是回环地址，只接受“容器自己连自己”；平台的流量是从容器外面进来的，所以要监听 `0.0.0.0`，意思是“接受从任何网络接口进来的连接”。只监听 127.0.0.1，平台的健康检查连不上，就会判定部署失败。具体配置以平台文档为准。'],
['调用云服务的 API 和把程序部署到云上是两件事。','部署时读取环境变量 PORT，监听 0.0.0.0。'],
example=example('js','''// 部署时替换本地 Express 示例最后一行
const port = Number(process.env.PORT || 8080);
app.listen(port, '0.0.0.0');''','`process.env` 里是运行环境传进来的环境变量。本地没有 PORT 时，`||` 取后面的 8080；平台传入 PORT 时就用平台给的端口。`0.0.0.0` 让容器外进来的请求也能连上。这段要放在已经创建了 app 的 Express 程序里。'),
question=question('程序在容器内只绑定 127.0.0.1，为什么外部入口可能连不上？','127.0.0.1 只接受容器内部自己发起的连接。平台的请求是从容器外部进来的，程序必须监听 0.0.0.0 这类对外开放的地址才能收到。')))
build('node','Node.js · 重点串讲','把 Node 当成“能在服务器上读文件、收发 HTTP 的 JavaScript”。读题时盯住四件事：代码按哪套模块规则加载、异步结果在哪里出现、请求经过了哪些处理函数、最后发出了什么响应。',['能分清 CJS / ESM，以及同步、回调、Promise 三种结果交付方式。','能跟着一次 HTTP 请求走完原生 http 或 Express 的处理流程。','能说清 Buffer、流、包、框架和云部署各自解决什么问题。'],r,'''
Node.js 主题|本讲把 JavaScript 搬到浏览器外运行，重点变成文件、网络、模块和后端请求处理。
Node 能力概览|三层分工：运行时提供底层 API，npm 安装别人写的包，框架包装路由和中间件。
本讲目录的边界|目录提到认证和 Angular，但正文主要讲 Node API 和框架示例，不要把没展开的标题当成教学内容。
事件驱动与非阻塞 I/O|等待文件或网络时可以去处理别的请求；但 JS 自己的长时间计算仍会占住唯一的执行线程。
版本与支持周期|课件的版本号和发布时间会过期；知道有支持周期即可，不要把旧版本当成现在的安装要求。
两种模块系统|require/module.exports 是 CommonJS，import/export 是 ESM；先确定文件按哪套规则运行。
模块系统比较|ESM 的导入关系不运行就能看出，方便工具分析；用哪套模块系统和函数是否异步无关。
HTTP 核心模块|createServer 用来接收请求、返回响应；request/get 用来主动去请求别人，两种角色相反。
文件系统 API|同步、回调、Promise 三种写法的结果出现在不同位置；指定编码得到字符串，不指定得到 Buffer。
Buffer 的作用|文件和网络传的都是字节，Buffer 用来装字节；字符串要经过编码才能变成字节。
Buffer 编码转换|同一串字节可以写成 hex、base64 或按 UTF-8 显示为文字；base64 谁都能还原，不是加密。
CommonJS 读文件例子|require 写法要放在 .cjs 文件里；课件把它命名为 .mjs，按 ESM 运行时会报错。
Promise 读文件例子|fs/promises 配合 await 拿到读取结果，错误用 try/catch 接住；相对路径从运行 node 时所在的目录算起。
断言与单元测试|assert 比较实际值和期望值；课件故意比较 1 和 2，是为了展示失败时的报错。
流式压缩文件|读取流经过 gzip 转换流写进目标文件；pipeline 负责串联、传递错误和背压，await 等它全部完成。
创建 HTTP 服务器|listen 之后才开始接收请求；处理函数从 req 读信息、用 res 写回复，writeHead 设状态和头，end 结束。
静态分析与 lint|lint 把代码解析成语法树来检查写法，不运行代码，所以查不出结果算错，要和测试配合。
包管理工具|npm、pnpm、Yarn 负责下载和管理依赖；它们不是新的 JS 运行时，也不是新协议。
npm 命令与项目文件|install 安装依赖，run 执行 scripts；package.json 记依赖范围，lockfile 记实际装上的精确版本。
框架选择与版本差异|各框架都提供路由、验证、插件等功能；Express 5 能接住 async 路由的错误，旧评价已过时。
Express 请求链|中间件按注册顺序执行，解析和检查要排在业务处理前；调用 next 继续，发出响应就结束。
Fastify 示例|用 schema、插件和 hooks 组织请求处理；课件里的 MyPlugin 只是占位名，没有定义就无法运行。
Hono 示例|Context 对象 c 装着请求和响应；中间件里 await next() 先执行后面的处理再回来，形成 before/handler/after 顺序。
Elysia 示例|在路由旁边用 schema 规定请求正文的格式，比如 name 至少多长；检查通过才进入业务处理。
框架采用率图|这是某一时间点的生态数据，不说明哪个框架永远更快，下载量不用背。
CORS 与 body parser|CORS 决定浏览器能否读取跨站响应，parser 把正文变成数据；两者都不检查用户身份。
异步与通信工具包|xml2js 转换 XML，Socket.IO 做实时双向通信；旧的 Promise 工具名只是背景，不用逐个记。
测试与数据库工具|Jest 组织测试，MongoDB driver 连接数据库，Mongoose 用 schema 把记录当对象操作；三者不在同一层。
HTTP 客户端与认证包|fetch/axios 发请求，Passport 组织登录方式；fetch 收到 404 也算成功返回，要自己检查状态码。
xml2js 转换示例|parseString 把 XML 转成 JS 对象，先检查 err 再用 result；简单的根节点文字可以直接读 result.root。
AWS 上的旧安装步骤|手动下载编译 Node 的命令是旧环境的做法，不是今天部署 Node 的标准流程。
AWS SDK|SDK 让程序调用云服务的功能，这和把整个程序部署到云上是两回事。
Google Cloud 托管|部署时要按平台给的端口监听 0.0.0.0；只监听 127.0.0.1 的服务器外面连不进来。
桌面安装说明|安装截图只说明在哪里配置，具体版本按当前项目要求来。
Node 参考资料|遇到具体 API 差异再查官方文档，复习先抓异步、数据格式、HTTP 和路由这条主线。
''',['JS 基础讲了函数、对象和回调；HTTP 一讲讲了状态码和请求、响应的格式。','React 在浏览器里显示 JSON 数据，Node 在服务器上检查输入、访问数据库、返回响应。'],['找到异步结果和错误分别在哪里出现。','解释同一段代码为什么在 .cjs 和 .mjs 下结果可能不同。','给定方法、路径、query、body，推出 Express 的响应。','分清 CORS、认证、解析、验证和数据库各管什么。'])

# Compact final recaps: old detailed notes and existing page IDs remain intact.
decks=json.loads((ROOT/'content/decks.json').read_text())
next(d for d in decks if d['id']=='web')['description']='基础架构、URL 与请求响应'
def core(slug,title,sections,prompt,answer,anchor,connections):
    for s in sections:s['kind']='concept'
    sections[-1]['question']=question(prompt,answer)
    data=dict(id=slug,title=title+' · 旧章核心回顾',intro='只回顾这一章最值得保留的规则。能解释下面的例子并回答一道自测后，就可以继续新增课件；这不是正式题量或命题预测。',goals=[s['title'] for s in sections],sections=sections,connections=connections,examChecklist=[prompt],compact=True)
    write(Path('content/final-core')/(slug+'.json'),data)
    deck=next(d for d in decks if d['id']==slug)
    deck['corePages']=sorted({p for s in sections for p in s['pages']})
    assert anchor in deck['corePages']
    deck['coreQuestion']=dict(page=anchor,**question(prompt,answer))

core('intro','课程导览',[
section('浏览器、服务器与云的分工',[7,8,9,10,17,18,23,24,25,26],['一个网站由两端合作完成。**浏览器**（客户端）负责向服务器要资源、把 HTML/CSS 画成页面、运行页面里的 JavaScript。**服务器**负责接收请求、查数据库、把结果作为响应发回来。数据库通常只由后端访问，浏览器不直接碰它。','**云服务**按“你自己要管多少”分三档。**IaaS**（基础设施即服务）：只租给你虚拟机、网络、存储，操作系统和应用都要你自己管。**PaaS**（平台即服务）：平台还替你管好运行环境，你只部署代码。**SaaS**（软件即服务）：直接给你能用的软件，比如网页版邮箱。产品排名和市场份额不用背。'],['同一个页面可以向服务器发出很多次请求。','程序跑在云上，不代表浏览器那一端的工作就没了。'],example=example('text','浏览器点“搜索” → 后端收到查询 → 查询数据 → 返回 JSON → 浏览器渲染列表','后端只返回数据（JSON）；把数据变成看得见的列表、处理点击，仍是浏览器端的 HTML/CSS/JS 在做。'))],
'搜索页拿到 JSON 后由谁生成可见列表？云托管是否改变这一步？','在这种由浏览器渲染的设计里，是浏览器用 JS 把 JSON 变成列表。把服务器放到云上，只改变服务器在哪里运行、由谁管理，不会改变前后端的这个分工。',8,['连接新课件：React 管界面，Node 管后端请求，Responsive CSS 管布局。'])
core('web','Internet 与 Web',[
section('网络、Web 与 URL',[52,53,54,55,56,57,58],['**Internet**（互联网）是把全世界网络连在一起的基础设施，负责把数据从一台机器送到另一台。**Web**（万维网）是跑在互联网上的一种应用：用 **URL** 标识资源的地址，用 **HTTP** 收发请求和响应，用 **HTML** 写文档并用链接互相连接。邮件、网游也跑在互联网上，但不是 Web，所以两者不是同一个意思。','一个 URL 可以拆成：scheme（协议，如 https）、host（主机名）、port（端口）、path（路径）、query（? 后面的参数）、fragment（# 后面的部分）。fragment 只在浏览器里用（比如跳到页面某个位置），不会发给服务器。往 query 里拼值时要先编码，否则值里的 & 会被当成参数分隔符。'],['URL 的路径不一定对应服务器硬盘上真实的文件。','判断同源看协议、主机名、端口三样，不看路径。'],example=example('js',"const u = new URL('https://example.com:8443/items?q=web#details');\nconsole.log(u.pathname); // /items\nconsole.log(u.search);   // ?q=web\nconsole.log(u.hash);     // #details",'`URL` 对象把网址拆成各部分。发给服务器的请求目标是 /items?q=web；#details 只留在浏览器端。这里写了端口 8443，和 HTTPS 默认的 443 不同，所以不能省略。'))],
'https://example.com/a 与 https://example.com/b#top 是否同源？fragment 会发给服务器吗？','同源：协议都是 https，主机名相同，端口都是默认的 443。路径不同、有没有 fragment 都不影响同源判断。fragment（#top）不会随 HTTP 请求发给服务器。',56,['Node 路由解析 path/query；React 可以处理页面状态或客户端路由。'])
core('html','HTML',[
section('结构与属性：源码最终成为 DOM',[14,15,20,21,23,24,35,36,37,42,45,58],['三者分工：**HTML** 说明内容的结构和含义（这是标题、这是段落），**CSS** 决定外观，**JS** 添加行为。属性 `id` 在整个页面里必须唯一，`class` 可以多个元素共用。浏览器读 HTML 时会自动修正一些写错的嵌套，所以你写的源码和浏览器最终建出的 **DOM**（页面在内存里的树形结构）不一定完全一样。','读表格要按“格子位置”来想：`colspan` 让一个单元格横向占几列，`rowspan` 让它纵向占几行；被占掉的位置，下一行就不要再补一个格子。`&lt;` 是**字符实体**，显示为 `<` 这个符号，不会被当成标签的开始。img 的 `alt` 是图片的文字描述，`src` 是图片地址。'],['标签、属性、文字内容是三个不同的部分。','有合并单元格时，要数逻辑上的列数，不能只数 td 标签有几个。'],example=example('html','''<table border="1">
  <tr><th rowspan="2">A</th><td>B</td></tr>
  <tr><td>C</td></tr>
</table>''','一共两列。A 的 rowspan="2" 让它占住左列的上下两格；右列上面是 B，下面是 C。第二行左边那格已被 A 占了，所以第二行只写一个 td。'))],
'例子第二行只有一个 td，为什么整张表仍是两列？','因为第一行的 A 设了 rowspan="2"，已经占住了第二行的第一列；第二行的 C 自然排到第二列。',36,['JSX 借用了 HTML 风格写法，但 className、事件与表达式要按 React 规则理解。'])
core('css','CSS',[
section('先匹配，再层叠；再计算盒子',[18,19,20,26,27,28,39,40,41,53,54],['算一个元素最终的样式分两步：先看哪些规则的**选择器**选中了它；如果多条规则设了同一个属性，再按**层叠**规则决定谁赢。在来源、重要性相同时，比较**优先级**（specificity）：按 ID 个数、class/属性/伪类个数、元素名个数三档依次比，一样再看谁写在后面。**继承**是父元素的某些属性（如文字颜色）传给子元素，只在子元素没有直接规则时才起作用。','**盒模型**：每个元素是一个盒子，从里到外是内容、padding（内边距）、border（边框）、margin（外边距）。默认 `content-box` 下，width 只算内容区；`border-box` 下，width 包含 padding 和 border，都不含 margin。定位：`relative` 相对自己原来的位置偏移，原位置仍占着；`absolute` 脱离正常排版，相对最近的已定位祖先来放。'],['!important 不是简单地给优先级加分，它属于另一层比较。','算盒子宽度时，先确认 width 指的是哪一层。'],example=example('css','''#note { color: red; }
.note { color: blue; }
.box { width: 200px; padding: 10px; border: 2px solid; }
/* <p id="note" class="note">Hi</p> */''','两条规则都选中了这个 p。#note 有 1 个 ID，.note 只有 1 个 class，ID 档更高，所以文字是红色。.box 默认 content-box：边框盒宽 = 200 + 左右 padding 20 + 左右 border 4 = 224px；改成 border-box，边框盒就是 200px，内容区缩到 176px。'))],
'默认 content-box，width:200px、左右 padding 各10px、左右 border 各2px，边框盒多宽？改为 border-box 呢？','content-box：200 + 10×2 + 2×2 = 224px。border-box：width 已经包含 padding 和 border，所以就是 200px。两种情况都不含 margin。',39,['新增响应式内容还要在层叠前判断 @media 条件是否成立。'])
core('jsbasics','JavaScript 基础',[
section('作用域、类型与引用',[23,24,31,32,33,34,37,38,41,42,43],['**作用域**是变量在哪段代码里能用。`let`、`const` 是块作用域，只在所在的 `{}` 里有效；`var` 是函数作用域，在整个函数里都有效。`const` 只是不允许变量重新指向别的值，并不冻结对象内容。对象和数组赋给另一个变量时，复制的是**引用**（指向同一个对象的“地址”），两个变量改的是同一个东西。','函数也是值：`f` 是函数本身，可以传来传去；`f()` 是立刻调用它。输入框的 `value` 永远是字符串，要做数学运算得先转成数字。`""`、`0`、`null`、`undefined`、`NaN`、`false` 是**假值**（在 if 里当 false），但空数组 `[]` 和空对象 `{}` 是真值。'],['先标出每个变量的类型和它指向哪个对象，再推输出。','“改共享对象的内容”和“让变量指向新对象”是两种不同的操作。'],example=example('js','''const a = [1];
const b = a;
b.push(2);
console.log(a.length); // 2
const c = [...a];
c.push(3);
console.log(a.length, c.length); // 2 3''','`b = a` 复制的是引用，a 和 b 是同一个数组，b.push 后 a 也变成 [1, 2]。`[...a]` 新建了一个数组，c 是独立的副本，c.push 不影响 a。这叫**浅拷贝**：只复制最外一层，里面若有嵌套对象，仍是共享的。'))],
'const obj={n:1}; obj.n=2 合法吗？obj={n:3} 呢？','obj.n=2 合法：只是改了对象里的属性，obj 仍指向同一个对象。obj={n:3} 不合法：这是让 obj 指向一个新对象，const 不允许重新赋值。',32,['React state 更新需要创建新对象；Node 回调和中间件都依赖函数值。'])
core('json','JSON',[
section('文本格式与 JS 值分开',[3,4,5,6,7,15,19,22,32],['**JSON** 是一种用文字表示数据的格式，长得像 JS 对象，但规则更严：键和字符串必须用双引号；值只能是对象、数组、字符串、数字、true、false、null；不允许 undefined、函数、注释，也不允许最后一项后面多一个逗号。最外层不一定是对象，一个数组或一个数字也是合法 JSON。','`JSON.parse` 把 JSON 文字变成 JS 的值；`JSON.stringify` 反过来，把 JS 的值变成 JSON 文字（叫**序列化**）。JS 里有些东西 JSON 表示不了：对象里值为 undefined 的属性会被直接省略，数组里的 undefined 会变成 null。同源策略、CORS 是浏览器的访问规则，和 JSON 语法无关。'],['语法合法的 JSON，不代表字段内容符合业务要求。','不要用 eval 代替 JSON.parse，eval 会执行代码。'],example=example('js','''const text = JSON.stringify({ a: undefined, b: [undefined, 2] });
console.log(text); // {"b":[null,2]}
console.log(JSON.parse(text).b[1]); // 2''','序列化时，属性 a 的值是 undefined，JSON 没法表示，就被省略了；数组里的 undefined 为了保住位置，变成了 null。所以先 stringify 再 parse，得到的对象和原来不一定一样。'))],
'{"ok":true,} 是合法 JSON 吗？JSON.parse 与 stringify 分别向哪个方向转换？','不合法，最后一项后面多了一个逗号。parse：JSON 文字 → JS 值；stringify：JS 值 → JSON 文字，过程中有些值会丢失或被替换成 null。',22,['React 与 Node 常通过 JSON 交换数据；Node 的 JSON parser 不代替输入验证。'])
core('python','Python 与后端',[
section('对象共享与请求处理',[9,10,23,26,39,40,46,47,58,59,65],['Python 的赋值是让一个名字指向一个对象。列表是**可变**的（能原地修改），两个名字指向同一个列表时，一个改了另一个也看得到。函数的**默认参数**只在定义函数时计算一次，所以默认值写成 `[]` 的话，每次省略这个参数的调用用的都是同一个列表。常见写法是默认值设 `None`，在函数里再新建列表。','后端框架（如 **Flask**）把“HTTP 方法 + 路径”对应到一个 Python 函数，函数读取输入、返回数据。输入有三个来源：网址路径里的参数、`request.args`（? 后的查询参数）、请求正文里的 JSON。返回 JSON 是把数据转成文字发给浏览器，并不是把 Python 对象直接交给浏览器。'],['== 比较内容是否相等，is 比较是不是同一个对象。','后端仍然要检查字段、类型和取值范围。'],example=example('python','''def add(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
print(add(1))  # [1]
print(add(2))  # [2]''','两次调用都没传 items，默认是 None，函数里各自新建了一个空列表，所以分别得到 [1] 和 [2]。如果默认值直接写 `items=[]`，这个列表在定义函数时只创建一次，两次调用共用它，第二次会得到 [1, 2]。'))],
'为什么 def add(x, items=[]) 可能让两次调用的结果串在一起？','默认的 [] 只在定义函数时创建一次，之后每次省略这个参数，用的都是同一个列表，前一次 append 的内容会留下来。改用 None 作默认值，在函数里每次新建列表，就不会共享。',40,['Node Express 与 Flask 都在做路由、解析、验证、响应；语言不同，职责相通。'])
core('dom','DOM',[
section('节点、集合与修改结果',[5,6,7,11,12,19,20,25,27,28,29,30],['**DOM** 把页面表示成一棵树，树上每个东西叫**节点**：标签是元素节点，文字是文本节点。`children` 只包含子元素；`childNodes` 还包含文本和注释节点。源码里标签之间的换行和空格，也会变成文本节点。','`querySelectorAll` 返回的列表是**静态**的，是调用那一刻的快照；`getElementsByTagName` 返回的集合是**动态**（live）的，页面变了它也跟着变。`appendChild` 一个已经在页面上的节点，是把它**移动**过去，不是复制；要复制得用 `cloneNode`。`textContent` 按纯文字写入；`innerHTML` 会把字符串当 HTML 解析，替换掉原有内容。'],['数节点前，先确定要不要算空白文本节点。','一边遍历 live 集合一边删除其中的元素，可能会漏掉元素。'],example=example('html','''<ul id="a"><li id="item">One</li></ul>
<ul id="b"></ul>
<script>
  const item = document.getElementById('item');
  document.getElementById('b').appendChild(item);
  console.log(document.querySelectorAll('#a li').length); // 0
</script>''','item 已经在 a 里，appendChild 把它从 a 移到了 b，并没有复制出第二个 li，所以 a 里剩 0 个。要复制，写 `appendChild(item.cloneNode(true))`，同时注意副本的 id 会重复。'))],
'把已有 li appendChild 到另一个 ul 后，原 ul 中还会留一份吗？','不会。一个节点在树上只能有一个位置，appendChild 已有节点就是把它移过去；只有用 cloneNode 显式复制，才会多出一个节点。',7,['React 管理 DOM 更新时，不要随意用其他脚本移动同一批节点。'])
core('forms','Forms 与 CGI',[
section('哪些值提交，提交到哪里',[4,5,6,7,18,19,20,28,37,38,42,47],['表单提交时，只有满足条件的控件才会被发送：要有 `name` 属性（它就是提交时的字段名，`id` 不是），不能是 `disabled`。没勾选的 checkbox、没选中的 radio 不提交。`readonly` 只是不让用户编辑，值仍会提交；`disabled` 则完全不提交。','`method="get"` 把编码后的字段拼在网址的 query 里（`?q=...`）；`method="post"` 把字段放在请求正文里，用 Content-Type 说明编码格式。POST 不等于加密，数据安全靠 HTTPS。**CGI** 是 Web 服务器和外部程序之间的一套约定：服务器把请求信息交给程序，程序输出响应头、一个空行，再输出正文。'],['“字段有没有被提交”和“字段的值是不是空的”要分开判断。','请求方法、数据放在哪里、用什么编码，要分别判断。'],example=example('html','''<form method="get" action="/search">
  <input name="q" value="web tech" readonly>
  <input name="debug" value="1" disabled>
  <input type="checkbox" name="new" value="yes">
  <button>搜索</button>
</form>''','不勾复选框时，请求网址是 /search?q=web+tech（空格编码成 +）。q 是 readonly，照样提交；debug 是 disabled，不提交；new 没勾选，不提交。'))],
'例子中 readonly、disabled 和未勾选 checkbox 哪些值会提交？','只有 q 会提交。readonly 只限制用户编辑，不影响提交；disabled 的 debug 被排除；没勾选的 checkbox 根本不产生 new 这个字段。',6,['Node 中 params、query、body 的区别来自这些请求输入位置。'])
core('vibe','Vibe Coding',[
section('把要求变成能验收的行为',[2,5,21,24,25,28,29,38,39,41,43],['用 AI 写代码的有效循环是：说清输入、输出和限制条件 → 让 AI 生成 → 运行 → 看具体的错误信息 → 修改 → **回归测试**（重新跑一遍原来已经正常的功能，确认没被改坏）。代码能生成出来、页面看起来像，都不能证明程序是对的。','给 AI 的提示里，要写正常例子、**边界例子**（如 0、负数、空值）和失败时该怎么办。调试时保留报错信息和**复现步骤**（怎样操作能让问题再次出现）。修好一处后，回头再测原来正确的部分，尤其是类型转换、异步顺序和前后端接口。'],['先定义能观察、能检查的验收标准。','生成代码、测试、部署后验证是三个不同阶段。'],example=example('text','需求：把摄氏度转换成华氏度。\n规则：F = C × 9/5 + 32。\n验收：0 → 32；100 → 212；-40 → -40。\n异常：空输入提示填写，非数字提示错误。','只测 0 一个值，会漏掉很多计算错误（比如乘除写反）和类型错误。输入来自表单时，值是字符串，还要确认转成了数字。'))],
'AI 生成的温度转换器在 0℃ 时显示 32℉，能说明程序正确了吗？','不能。一个例子通过只说明这一个输入是对的。还要测 100、负数、空值、非数字，以及界面交互和错误提示，才能比较有把握。',5,['新增 React/Node 示例也按输入、状态变化、可见结果来检查。'])
core('ai','AI Basics',[
section('模型能力、工具行动与人的验证',[6,32,33,34,35,38,39,40,41,57,58,59,60],['AI 系统大致三类：**感知型**识别输入（如认出图片里的猫），**生成型**产生内容（如写文章），**代理型**（agent）会根据目标调用工具、看反馈、一步步执行任务。模型输出一句“已完成”只是一段文字，不代表真的做了；要看工具返回的结果和最终状态。','**Software 1.0** 是人写明确的规则；**2.0** 是用数据训练出模型参数；**3.0** 是用自然语言指挥模型。这是理解编程方式变化的框架，不是说新方式会完全取代旧方式。','工程原则不变：先想清楚、尽量简单、只改必要的部分、围绕目标验证。芯片品牌、集群规模、采用率和年份不用记。'],['分清“模型生成的文字”和“工具真正造成的改变”。','用实际结果检查任务有没有完成。'],example=example('text','目标：查找并显示天气。\n模型：决定调用天气工具。\n工具：返回温度与观测时间。\n程序：检查结果后显示；失败时说明缺失。','模型只负责决定“去调用天气工具”，真实的温度来自工具的返回结果。如果工具没返回结果，模型自己写出的温度只是编造的，不能当成真实查询结果。'))],
'模型说“我已经保存文件”与文件真的保存成功之间，缺少什么证据？','缺少实际的写入动作和它返回的成功结果，必要时还应重新读取文件确认内容。模型说的话本身不能证明外部状态真的改变了。',38,['Vibe Coding 和代理工具都要落实到可检查的输入、动作与结果。'])
core('jsadvanced','JavaScript 进阶',[
section('转换、比较与正则返回值',[26,27,43,44,45,46,47,48,49,50,51,52,53,54,63],['`+` 遇到字符串会做拼接，`-`、`*` 等其他运算会先把操作数转成数字。`===` 不做类型转换；比较两个对象时，看的是不是同一个对象，不是内容是否一样。把对象传进函数，函数拿到的是同一个对象的引用：改它的属性，外面看得到；但给参数重新赋值，不影响外面的变量。','正则的 `test` 返回 true/false；`exec` 返回匹配结果或 null，括号里的**捕获组**可以单独取出。带 `g`（全局）或 `y` 标志的正则会记住 `lastIndex`（下次从哪里开始找），所以连续调用结果可能不同。**闭包**是函数记住了它定义时所在的作用域，之后仍能读到那里的变量的当前值，不是拍一张固定的快照。'],['先写出类型，再推运算结果。','正则题看三样：标志、捕获组、调用了几次。'],example=example('js','''console.log('5' + 1);     // "51"
console.log('5' - 1);     // 4
console.log(5 === '5');   // false
console.log({} === {});   // false
const re = /a/g;
console.log(re.test('a'), re.test('a')); // true false''','"5" + 1 是拼接；"5" - 1 先转数字再减。5 和 "5" 类型不同，=== 为 false；两个 {} 是两个不同的对象，也是 false。全局正则第一次 test 成功后 lastIndex 变成 1，第二次从位置 1 开始找，字符串只有一个字符，找不到返回 false，lastIndex 又复位为 0。'))],
'为什么同一个 /a/g 连续两次 test("a") 得到 true、false？','带 g 的正则会记住 lastIndex。第一次在位置 0 找到 a，lastIndex 变成 1；第二次从位置 1 开始找，后面已经没有字符，所以失败。它不是每次都从头找的。',50,['Node 的输入验证与 React 的事件处理都会遇到类型和闭包问题。'])
core('http','HTTP 与网络',[
section('报文、方法、状态码与缓存',[23,24,25,26,31,32,33,38,40,42,43,49],['请求由方法、目标路径、请求头、可选正文组成；响应由状态码、响应头、可选正文组成。GET 是**安全**的（只读）且**幂等**（重复做效果一样）；PUT、DELETE 幂等但会改数据。幂等看的是重复执行后的效果，不要求每次状态码相同。','状态码：200 成功，201 已创建，3xx 重定向或缓存验证，4xx 请求方有问题，5xx 服务器出错。缓存还在有效期内就直接用；过期后浏览器带上 ETag（If-None-Match）去问服务器，内容没变就回 304，不带新正文，浏览器继续用本地副本。'],['Content-Type 说明正文是什么格式。','CORS 不是认证；用了 HTTPS 也不代表业务逻辑正确。'],example=example('http','''GET /items HTTP/1.1
Host: example.com
If-None-Match: "v3"

HTTP/1.1 304 Not Modified
ETag: "v3"''','上面是请求，下面是响应。浏览器说“我手上是 v3 版本”，服务器确认当前还是 v3，就回 304，不带正文，浏览器继续用缓存里的内容。304 不是“服务器返回了一个空白页”。')),
section('分层与子网：只保留计算骨架',[50,51,54,63,64,65,66,71,72,73,74],['**DNS** 把域名翻译成 IP 地址，**IP** 负责寻址，把数据送到正确的机器，**端口**找到机器上的程序，**HTTP** 是应用之间的请求和响应。HTTP 状态码和 TCP 连接有没有建立，是两个层面的问题。','IPv4 地址后的 /n 表示前 n 位是网络部分。/26 剩 32−26=6 位给主机，一块 2⁶=64 个地址；去掉网络地址（块里第一个）和广播地址（最后一个），可用 62 个。例如 192.168.1.70/26 落在 .64–.127 这一块，主机范围 .65–.126。'],['先算块大小，再找地址落在哪个区间。','/31、/32 有特殊用途，不要机械地都减 2。'])],
'192.168.1.70/26 的网络地址、广播地址和普通可用主机数分别是多少？','/26 的块大小是 64，最后一段按 0、64、128… 分块，70 落在 64–127。网络地址 192.168.1.64，广播地址 192.168.1.127；可用主机数 2⁶−2=62。',71,['Node HTTP 示例把这些报文规则落成代码；路由框架没有改变协议语义。'])

write(Path('content/final-core/syllabus.json'),dict(id='syllabus',title='Final · 范围依据与复习顺序',compact=True,intro='以当前 Fall 2026 v3 syllabus 和教师最新通知为准。本页区分已写明的考试安排与口头补充，避免把课程总评分比例误当成考题比例。',goals=['先学新增课件，再回顾旧章核心。','用理论解释与代码结果检验理解。'],sections=[
section('Syllabus 明确写出的安排',[4,5],['Exam #2：2026 年 12 月 3 日（周四）17:00，60 分钟，占课程总评 40%。考试以理论为主，也可能分析代码，不要求现场写代码。','当前 syllabus 没有写出 final 中 midterm 内容的具体百分比。总评占比 40% 不是旧知识在 final 中的占比。期末项目演示是另一个考核项目，不要把 12 月 10 日演示时间当作这场笔试时间。'],['考试日期与要求来自 syllabus PDF 第 4–5 页。','最终安排以教师最新通知为准。']),
section('本站的复习取舍',[8],['按你转述的教师说明：旧内容只少量抽查，大致每章一题。因此旧 13 章只保留核心回顾与一道自测；这个安排是复习策略，不是正式题量承诺。','本次整理的截止点为 Web Intrusion（含），对应第 8 页课表的 Hacking the Web。REST 之后按授课顺序复习 AJAX、Web 服务器、安全通信与性能、移动开发、高性能网站、Serverless、HTML5 和 Web 安全。','发展历史按教授原话无需重读和记忆；混在历史页中的技术规则另行保留。先读新课串讲并做代码推演，再扫旧章核心；答不出的概念才展开原页。'],['复习顺序：新增串讲 → 对照代码 → 旧章核心 → 薄弱页。','页码采用 PDF 阅读器序号，不采用幻灯片页脚编号。'])],connections=['可以用一份菜单串讲新旧知识。手机界面触发请求，网关把请求交给服务，服务器核对访问权限。收到响应后，客户端更新界面并按规则复用缓存。'],examChecklist=['能否说明 40% 是课程成绩权重，而不是旧内容题量比例？','能否沿着一次手机请求，说出客户端、网络、服务器各自做什么？']))
write(Path('content/decks.json'),decks)
print('Wrote 139 new slide notes, 3 full interpretations, 13 compact recaps and final syllabus guide.')
