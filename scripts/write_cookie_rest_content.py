"""Cookie / REST final notes. Numbering follows PDF positions, not printed footers."""
from review_content import build, example, question, section, link

c=[]
c.append(section('Cookie 是随请求出示的小纸条',[1,2,4,7,8,9],[
 'HTTP 是**无状态**的：服务器处理每个请求时，只看这个请求本身，不记得你上一次来过。你刚登录成功，下一次点“我的订单”，对服务器来说又是一个陌生请求。为了把多次请求认成同一个人，服务器在响应里给浏览器一张小纸条，比如 `sid=abc`；浏览器存下来，以后每次向这个网站发请求，都把纸条带上。服务器看到 abc，就能在自己的记录里查到“这是刚才登录的那位用户”。这张小纸条就是 **Cookie**。',
 'Cookie 只是一小段文字数据，不是程序，自己不会运行，也读不了你电脑上的文件。服务器也看不到浏览器里存的全部 Cookie，只能看到这次请求实际带上来的那几条。网站知道你的姓名、地址，是因为你在表单里填过，或者它把多次访问记录关联在了一起，而不是 Cookie 自己“查到”的。'],
 ['Cookie = 服务器交给浏览器保存、浏览器下次按规则带回来的一小段数据。','Cookie 里常常只有一个编号，真正的用户资料存在服务器上。','长期保存的 Cookie 也可以只是记住语言偏好，不一定用于追踪。'],
 question=question('浏览器只发送 sid=abc，服务器怎么知道用户是谁？','abc 是一个编号。服务器在登录成功时创建了一条记录“abc 对应用户 7”，之后收到 sid=abc，就去这张表里查出用户 7。Cookie 里不需要写姓名或密码。')))
c.append(section('属性分工：范围、期限、发送与读取',[5,6,15],[
 '一条 Cookie 除了 `name=value` 本身，还带着几条属性，告诉浏览器怎么管理它。按问题分成四组最好记：**发给谁**（Domain、Path）、**存多久**（Expires、Max-Age）、**什么情况下才带上**（Secure、SameSite）、**页面里的 JS 能不能读**（HttpOnly）。浏览器每发一个请求，都要把这几组条件全部检查一遍，全部满足才会带上这条 Cookie。',
 '**Domain 和 Path** 决定哪些网址能收到它。不写 Domain 时，Cookie 只发回设置它的那个主机名，叫 host-only；写了 `Domain=example.com`，子域 shop.example.com 也能收到。Path 是路径前缀：`Path=/account` 的 Cookie 只随 /account 及其下面的路径发送。课件第 6 页说 Path 默认是 /，这不完全对：不写 Path 时，默认值是“设置它的那个请求路径所在的目录”，比如在 /docs/page 设置，默认 Path 就是 /docs。**Expires / Max-Age** 决定过期时间：Expires 写一个具体日期，Max-Age 写还剩多少秒，两个都写时以 Max-Age 为准；都不写就是**会话 Cookie**，通常关浏览器就消失（但浏览器的“恢复上次标签页”功能可能把它一起恢复）。',
 '**Secure** 表示只在 HTTPS（加密连接）上发送。**HttpOnly** 表示页面里的 JavaScript 读不到它，这样即使网页被注入了恶意脚本，也偷不走登录 Cookie；但浏览器发请求时照样会带上它。**SameSite** 管跨站请求带不带。这里要先分清两个词：**origin（源）**是“协议 + 主机名 + 端口”三者完全相同，比如 https://a.example.com 和 https://b.example.com 是两个源；**site（站点）**只看协议和主域名（如 example.com），所以这两个子域算同一个站点。**跨站**就是当前页面所在的站点和请求目标的站点不同。`SameSite=Strict`：跨站请求一律不带。`Lax`：跨站时只有用户点链接、地址栏整页跳转过去（**顶层导航**）的 GET 请求才带，跨站的 iframe、图片、fetch 不带。`None`：跨站也可以带，但必须同时写 Secure，而且浏览器还可能按自己的隐私策略拦下。'],
 ['四组问题：发给谁、存多久、何时带上、JS 能否读。全部满足才发送。','Secure 管“只走 HTTPS”，HttpOnly 管“JS 读不到”；HttpOnly 不阻止浏览器发送它。','同站（site）不等于同源（origin）：同一主域名下的不同子域是同站、跨源。'],
 table=dict(headers=['属性','控制什么','不要误解为'],rows=[['Domain / Path','哪些主机、哪些路径能收到','Path 是可靠的权限隔离'],['Max-Age / Expires','什么时候过期','关掉标签页就一定清掉所有 Cookie'],['Secure','只在 HTTPS 连接上发送','值本身被加密保存'],['HttpOnly','页面 JS 的 document.cookie 读写不到','浏览器不再发送它'],['SameSite','跨站请求时带不带','CORS，或者身份认证']]),
 question=question('HTTPS 页面上 sid 带 Secure; HttpOnly。document.cookie 能读它吗？同站请求还能带它吗？','JS 读不到它，因为有 HttpOnly。同站的 HTTPS 请求只要 Domain、Path、期限都符合，浏览器照样会带上它。Secure 管传输通道，HttpOnly 管脚本能不能读，两件事互不影响。'),
 links=[link('RFC 6265：Cookie 的范围、默认路径与替换规则','https://www.rfc-editor.org/rfc/rfc6265.html#section-5.1.4'),link('MDN：Set-Cookie 属性','https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie')]))
c.append(section('完整往返：Set-Cookie → Cookie',[20,21,22],[
 '两个 HTTP 头方向相反，不要写反。服务器想让浏览器存 Cookie，就在**响应**里写 `Set-Cookie: sid=abc; Path=/account; ...`，属性都写在这里。浏览器之后发**请求**时，在 `Cookie:` 头里只带 `name=value`，比如 `Cookie: sid=abc`，不会把 Path、HttpOnly 这些属性再发回去。一条 Set-Cookie 只设置一个 Cookie，要设两个就写两条。课件里的图片请求也带了 Cookie：页面里的图片、脚本这类**子资源**请求，只要条件满足同样会带，不是只有打开整个页面时才带。',
 '浏览器用“名字 + Domain + Path”三样一起来认一条 Cookie。三样都相同，新的就覆盖旧的；Path 不同，就是两条同名 Cookie，可以同时存在。所以删除时必须对准原来那条：发一条同名、同 Domain、同 Path 的 Set-Cookie，把 `Max-Age=0`（或 Expires 设成过去的时间），浏览器就把它删掉。如果原来是 `Path=/account`，你用 `Path=/` 去删，删的是另一条，原来那条还在。'],
 ['响应用 Set-Cookie 设置；之后的请求用 Cookie 头带回，只带 name=value。','名字 + Domain + Path 相同才是同一条；覆盖和删除都要对准这三样。'],
 example=example('http','''HTTP/1.1 200 OK
Set-Cookie: sid=abc; Path=/account; Secure; HttpOnly; SameSite=Lax

GET /account/profile HTTP/1.1
Host: shop.example
Cookie: sid=abc

HTTP/1.1 200 OK
Set-Cookie: sid=; Path=/account; Max-Age=0; Secure; HttpOnly; SameSite=Lax''',
 '三段依次是：登录时的响应（设置 Cookie）、稍后一次同站 HTTPS 请求（带回 Cookie）、退出登录的响应（删除 Cookie），省略了无关的头和正文。请求 /account/profile 在 /account 下面，所以带上 sid；请求 /catalog 或 /accounting 不带。删除时用同一个主机、同一个 Path=/account，才能删掉原来那条。'),
 question=question('Path=/account 的 Cookie 会发到 /accounting 吗？为什么设置 Path=/ 的同名空值不一定删掉它？','不会。Path 按“目录”匹配，/accounting 不是 /account 目录下的路径，只是开头字母碰巧一样。用 Path=/ 去设置空值，因为 Path 不同，浏览器认为这是另一条 Cookie，原来 Path=/account 的那条不受影响。')))
c.append(section('JavaScript：写一个，读可见的一组',[23,27,28,29,30],[
 '页面里的 JS 通过 `document.cookie` 操作 Cookie，它的读和写行为不对称。**读**：`document.cookie` 返回一个字符串，形如 `"a=1; b=2"`，包含当前页面能看到的所有非 HttpOnly 的 Cookie，只有 name=value，看不到属性。**写**：`document.cookie = "b=2; Path=/"` 只是新增或覆盖 b 这一条，不会把其他 Cookie 清掉，虽然看起来像是给整个变量赋值。',
 '课件第 27–30 页写了三个辅助函数：设置、读取、删除。原代码有几处对不上，下面的版本已经修正。第 27 页的 setCookie 要求传一个 Date 对象作为过期时间，第 32 页调用时却传了数字 30；这里统一改成“传天数，函数内部换算成 Max-Age 秒数”。第 29 页删除时名字后面少了等号，浏览器会把它当成另一种写法。',
 '第 28 页读取用的正则表达式里有排版用的弯引号，复制过来会报错；而且直接把名字拼进正则，名字里有特殊字符时会出问题。下面改成：按分号拆开，去掉空格，找以 `名字=` 开头的那一段，把前缀切掉剩下的就是值，这样值里本身有等号也不会切错。示例假设名字是简单的英文标识，同名 Cookie 只在 Path=/ 下有一条。JS 永远读不到 HttpOnly 的 Cookie，登录凭据应由服务器设置。'],
 ['写一条 ≠ 清空其他 Cookie。','设置和删除用同一个 Path；保存前编码、读取后解码。'],
 example=example('js','''// 在允许 Cookie 的 HTTP(S) 页面中运行；名称使用简单标识符。
function setCookie(name, value, days = 30) {
  const seconds = Math.floor(days * 86400);
  document.cookie = `${name}=${encodeURIComponent(value)}; Path=/; Max-Age=${seconds}; SameSite=Lax`;
}
function getCookie(name) {
  const prefix = name + '=';
  const pair = document.cookie.split(';').map(s => s.trim())
    .find(s => s.startsWith(prefix));
  if (pair === undefined) return null;
  const value = pair.slice(prefix.length);
  try { return decodeURIComponent(value); } catch { return value; }
}
function deleteCookie(name) {
  document.cookie = `${name}=; Path=/; Max-Age=0; SameSite=Lax`;
}
setCookie('reviewName', 'Ada = A; B');
console.log(getCookie('reviewName')); // Ada = A; B
deleteCookie('reviewName');
console.log(getCookie('reviewName')); // null''',
 '30 天 × 86400 秒 = 2592000 秒。值 "Ada = A; B" 里有分号，分号在 Cookie 语法里是属性分隔符，所以先用 encodeURIComponent 编码成 %3B，读回来时再解码，得到原样的字符串。deleteCookie 用同一个 Path=/ 和 Max-Age=0 把它删掉，之后找不到这一段，返回 null。'),
 question=question('已有 a=1，再执行 document.cookie="b=2; Path=/"，是否把 a 删除？','不会。给 document.cookie 赋值只设置 b 这一条。之后读 document.cookie，会得到同时包含 a=1 和 b=2 的字符串（前提是 a 还没过期、对当前页面可见）。')))
c.append(section('编码能保存特殊字符，但不是加密',[24,25,26],[
 'Cookie 的格式用分号分隔各条属性，用等号分隔名字和值。如果值里本身有分号、空格或中文，浏览器会读错。解决办法是**百分号编码**：把这些特殊字符换成 `%` 加两位十六进制数，比如空格变成 `%20`，分号变成 `%3B`；读取时再换回来。课件用的 `escape` / `unescape` 是很旧的函数，现在用 `encodeURIComponent` / `decodeURIComponent`。',
 '`encodeURI` 和 `encodeURIComponent` 的区别在于：encodeURI 是给一整条网址用的，它会保留 `;`、`=`、`&`、`/` 这些在网址里有特殊含义的字符；encodeURIComponent 是给网址里的“一个值”用的，会把这些字符也编码掉。Cookie 的值属于后一种情况。',
 '编码只是换一种写法，规则是公开的，谁都能还原，所以它既不能隐藏密码（那是**加密**的事），也不能证明值没被别人改过（那是**签名**的事）。'],
 ['编码管格式，加密管保密，签名管防篡改，三件事各不相同。','单个值用 encodeURIComponent，不要用 encodeURI。'],
 example=example('js','''const value = 'A; B=1';
const encoded = encodeURIComponent(value);
console.log(encoded);                       // A%3B%20B%3D1
console.log(decodeURIComponent(encoded));   // A; B=1
console.log(encodeURI(value));              // A;%20B=1''',
 'encodeURIComponent 把分号、空格、等号都换掉了，解码后完全还原。encodeURI 只换了空格，分号和等号原样保留，放进 Cookie 后分号会被当成属性分隔符，所以不能拿它来编码 Cookie 的值。'),
 question=question('Cookie 里显示 name=Ada%20Lovelace，是否说明姓名已经加密？','没有。%20 就是空格的百分号编码，任何人用 decodeURIComponent 都能直接还原成 Ada Lovelace。')))
c.append(section('表单偏好：保存数据，再用代码恢复界面',[31,32,33],[
 '课件做了一个表单：输入名字、选背景颜色，点保存后存进 Cookie。关键在于：Cookie 只是存了一段文字，它不会自动让页面变色。页面每次加载时，要由你的代码主动读出 Cookie，再把值填回输入框、把颜色设到背景上。表单里几个属性的意思：`name` 是这个输入项的名字（同一组单选按钮共用一个 name），`value` 是选中时代表的值，`checked` 表示这个单选按钮当前被选中。',
 '再次保存时直接用同样的名字和 Path 写入，就会覆盖旧值，不需要先删除。下面的代码复用上一节的辅助函数，并用一个“允许的颜色列表”检查读出的值，因为 Cookie 可能被用户手动改成任意内容；读不到或不在列表里时，就用默认的白色。'],
 ['完整流程四步：表单输入 → 存成 Cookie 文字 → 下次加载时读出 → 用代码改 DOM。','第 32 页传入的 30 要和辅助函数约定的单位（天）一致。'],
 example=example('html','''<!-- 先加载上一节的 setCookie / getCookie helper -->
<form id="prefs">
  <input id="review-name" name="name" aria-label="名字">
  <label><input type="radio" name="color" value="white" checked>白色</label>
  <label><input type="radio" name="color" value="lightgreen">浅绿</label>
  <button>保存偏好</button>
</form>
<script>
const form = document.querySelector('#prefs');
const nameInput = document.querySelector('#review-name');
const allowed = ['white', 'lightgreen'];
const stored = getCookie('reviewColor');
const color = allowed.includes(stored) ? stored : 'white';
nameInput.value = getCookie('reviewName') ?? '';
form.querySelector(`[value="${color}"]`).checked = true;
document.body.style.backgroundColor = color;
form.addEventListener('submit', event => {
  event.preventDefault();
  const selected = form.querySelector('[name="color"]:checked')?.value;
  const next = allowed.includes(selected) ? selected : 'white';
  setCookie('reviewName', nameInput.value, 30);
  setCookie('reviewColor', next, 30);
  document.body.style.backgroundColor = next;
});
</script>''',
 '页面加载时，脚本先读 reviewColor 和 reviewName，把单选按钮、输入框和背景恢复成上次保存的样子。选浅绿并点保存：`preventDefault()` 阻止表单默认的提交和页面刷新，把两项写进 Cookie，并立刻把背景改成浅绿。刷新页面后，开头那段读取代码会再次把背景设成浅绿。',preview=False),
 question=question('只保存 reviewColor=lightgreen，刷新后的页面会自动变绿吗？','不会。Cookie 只是存着一段文字。页面加载时必须有代码读出它，再执行 `document.body.style.backgroundColor = ...`；同时还应把对应的单选按钮设为 checked，否则选项和背景会对不上。')))
c.append(section('第三方追踪：同一个服务出现在多个站点',[14,16,34,35,36],[
 '“第一方”和“第三方”是相对于你正在看的网站说的。你在地址栏打开 shop.example，这就是**顶层站点**，也是第一方。页面里嵌了一个来自 tracker.example 的广告图片或脚本，浏览器会单独向 tracker.example 发请求；对 shop.example 这个页面来说，tracker.example 就是**第三方**。shop.example 的页面不能替 tracker.example 设置 Cookie；是 tracker.example 在回应那个嵌入请求时，用 Set-Cookie 给自己的域设了一条，比如 id=7。',
 '追踪是这样发生的：你后来打开 news.example，它也嵌了 tracker.example 的资源。如果浏览器允许跨站 Cookie，这次请求又会带上 id=7。tracker.example 于是知道“看过 shop 那双鞋的 7 号，现在在看 news”，把两个网站上的行为连在了一起。第 36 页还画了网站服务器把数据转交给广告服务器：那是服务器之间互相发送数据，并不代表浏览器允许一个网站去读另一个网站的 Cookie。'],
 ['先分清三件事：地址栏里的顶层站点、请求实际发往哪里、这条 Cookie 属于哪个域。','画像数据存在追踪方的服务器里，Cookie 里只放一个用来关联的编号。'],
 table=dict(headers=['所在页面','实际请求目标','可能发生什么'],rows=[['shop.example','tracker.example/ad','tracker 的响应设置 id=7'],['news.example','tracker.example/ad','浏览器允许的话，带上同一个 id=7'],['news.example','news.example/article','不会因此把 tracker 的 Cookie 交给 news']]),
 question=question('shop.example 能直接执行 document.cookie="id=7; Domain=tracker.example"，给无关域放 Cookie 吗？','不能。浏览器只允许一个页面给自己的域（或自己的上级域）设置 Cookie，tracker.example 和 shop.example 毫无关系，这条会被拒绝。跨站追踪靠的是页面嵌入 tracker 的资源，让 tracker 在自己的响应里给自己设 Cookie。')))
c.append(section('Analytics 与 conversion：识别访问和结果',[37,38],[
 '**Analytics（访问分析）**统计网站被怎么使用：多少人来、从哪里来、看了哪些页面、停留多久。**Conversion（转化跟踪）**要回答的是“广告有没有带来生意”：用户点了广告 A，过几天下单了，系统把这两件事关联起来，就知道广告 A 带来了一笔订单。做法通常是点广告时记下一个标识（如 campaign=A），下单时再把订单号和这个标识一起上报。',
 '“Cookie 里只有随机编号、没有姓名”并不等于匿名。只要这个编号能把同一个人的很多次访问串起来，就能拼出这个人的行为画像。课件里某个产品的 Cookie 保存期限只是那个案例的设定，不是所有 Cookie 都固定存 30 天。'],
 ['Analytics 统计访问行为；conversion 把“看到广告”和“后来下单”关联起来。','能持续关联同一个人，就不算真正匿名。'],
 question=question('一个随机 Cookie ID 不含姓名，为什么仍能用于画像？','服务器每次收到这个 ID，都把这次访问记在它名下。时间一长，同一个 ID 下积累了大量浏览和购买记录，就能推断出这个人的兴趣和习惯，并不需要知道他的真名。')))
c.append(section('CHIPS：按顶层站点分开保存第三方状态',[39,40,41,42],[
 '第三方 Cookie 不只用于广告。网页里嵌入的支付窗口、客服聊天框、视频播放器、评论区，也要靠它记住“你是谁、聊到哪了”。浏览器想阻止跨站追踪，又不想把这些正常功能弄坏，所以出现了几种不同的替代机制：分区 Cookie（CHIPS）、Storage Access API、相关网站集合、FedCM。它们解决的问题各不相同，不是同一个东西的不同名字。',
 '**CHIPS** 的意思是“分区 Cookie”。原来浏览器只按 Cookie 属于哪个域来存，widget.example 不管被嵌在哪个网站里，用的都是同一罐 Cookie，这正是追踪的基础。加上 `Partitioned` 属性后，浏览器再按**顶层站点**分开存：widget 嵌在 shop.example 里时用一罐，嵌在 news.example 里时用另一罐。这里的“顶层站点”就是**分区键**，决定用哪一罐。这样 widget 在每个网站里都能记住自己的状态，但没法把两个网站上的你连起来。'],
 ['Partitioned 必须和 Secure 一起写；跨站使用还要考虑 SameSite。','分区让每个嵌入场景各有一份状态，但不提供跨网站共用的编号。'],
 table=dict(headers=['分区键（顶层站点，简化）','第三方主机','保存的值'],rows=[['https://shop.example','widget.example','sid=A'],['https://news.example','widget.example','sid=B']]),
 example=example('http','Set-Cookie: __Host-widget=A; Path=/; Secure; SameSite=None; Partitioned',
 '这条由 HTTPS 的 widget.example 在响应里设置。名字开头的 `__Host-` 是浏览器认识的特殊前缀，要求必须带 Secure、Path=/、不能写 Domain，防止被子域覆盖。`SameSite=None` 让它在跨站嵌入时能被带上，`Partitioned` 让它按顶层站点分开存。浏览器是否接受仍取决于它的支持情况和隐私策略。'),
 question=question('分区 Cookie 在 shop 下保存 sid=A，切到 news 嵌入同一个 widget，会自动拿到 A 吗？','不会。分区键不同（一个是 shop，一个是 news），浏览器会去 news 那一罐里找。那里可能还没有这条 Cookie，或者是 widget 在 news 下另设的 sid=B。'),
 links=[link('MDN：CHIPS 与分区键','https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies/Partitioned_cookies')]))
c.append(section('Storage Access 与 FedCM：按用途辨别',[43,44],[
 '**Storage Access API** 用于这种情况：嵌在别人网站里的内容（比如一个文档编辑器 iframe），需要读取用户在它自己网站上的登录状态，也就是没有分区的那罐 Cookie。它可以调用 `document.requestStorageAccess()` 请求访问；浏览器会检查条件，可能弹窗问用户，用户同意才放行。这个请求一般要放在用户点击按钮的处理函数里，因为浏览器只信任用户真实操作触发的请求；还要处理被拒绝的情况。',
 '**FedCM**（Federated Credential Management，联合凭据管理）处理的是“用 Google 账号登录”这类**联合登录**：一个网站（依赖方）借另一家身份提供者来确认用户身份。它专门管登录流程，不是通用的 Cookie 读写接口。',
 '课件第 43 页的示例代码不能照抄：选项名应该是复数的 cookies；而且不带参数调用时，成功后只返回 undefined，不会返回一个能调用 `handle.cookies.set` 的对象。下面的代码用不带参数的写法，成功后就可以像平常一样读 document.cookie（HttpOnly 的仍然读不到）。'],
 ['CHIPS：分开存。Storage Access：申请访问没分区的那罐。FedCM：联合登录。','Storage Access 要在用户点击后请求，并处理拒绝。'],
 example=example('js','''// 放在需要访问状态的 iframe 中；页面已有 #connect 和 #status。
document.querySelector('#connect').addEventListener('click', async () => {
  const status = document.querySelector('#status');
  if (!document.requestStorageAccess) {
    status.textContent = '当前浏览器不支持';
    return;
  }
  try {
    await document.requestStorageAccess();
    status.textContent = '已获准访问当前嵌入来源的相应状态';
    // 此处可按业务读取 document.cookie，或重新加载嵌入内容。
  } catch {
    status.textContent = '未获准，继续使用无共享登录的界面';
  }
});''',
 '这是写在嵌入页面里的代码。用户点 #connect 按钮后：浏览器不支持这个 API，显示“当前浏览器不支持”；用户同意，await 正常结束，显示已获准；用户拒绝或条件不满足，Promise 失败进入 catch。拿到访问许可只代表能读到状态，不代表用户已经登录。'),
 question=question('希望同一个嵌入组件在两个站点各保留独立状态，应优先理解 CHIPS 还是 FedCM？','CHIPS。它就是按顶层站点把 Cookie 分开存，正好让组件在两个网站各有一份状态。FedCM 处理的是借第三方身份登录，和组件存状态无关。'),
 links=[link('MDN：requestStorageAccess 参数与返回值','https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccess')]))
c.append(section('隐私控制：信号、拦截与用途分类',[45,47,48],[
 '几种隐私控制的力度不一样。**Do Not Track** 只是浏览器在请求里附带一句“我不希望被追踪”，网站可以照做，也可以不理，它本身不拦任何东西。浏览器的 Cookie 设置（比如“阻止第三方 Cookie”）和**内容拦截器**（按规则直接不加载某些追踪脚本、图片）才是在技术上真的拦住。还有一个反直觉的地方：有些“退出追踪”功能是用一条 Cookie 记住“你已退出”，你一清空 Cookie，这个选择也跟着没了。',
 '第 48 页把 Cookie 分成 necessary（网站运行必需）、performance（性能统计）、functional（功能偏好）、targeting（广告定向），这是按**用途**分类，常见于网站的 Cookie 同意弹窗。它和 Secure、HttpOnly 这些协议属性不是一回事：一条 Cookie 被标成 functional，并不说明它带了什么属性；会话 Cookie 也可能被用来追踪。'],
 ['先看机制在技术上实际拦了什么，再看它怎么记住你的选择。','用途分类不会改变 Cookie 的发送规则。'],
 question=question('某 Cookie 被标为 functional，就代表它带有 HttpOnly 吗？','不代表。functional 是网站自己写的用途说明；HttpOnly 是 Set-Cookie 里控制 JS 能否读取的属性。两者互相独立，要看实际的 Set-Cookie 才知道有没有 HttpOnly。')))
c.append(section('认证、Session 与 Token：不要混成一件事',[49,50,51],[
 '先分清两个词。**认证（authentication）**回答“你是谁”，比如检查密码对不对。**授权（authorization）**回答“你能做什么”，比如普通用户不能删别人的订单。证明身份的证据通常分三类：你**知道**的（密码、PIN）、你**拥有**的（手机、安全钥匙）、你**本身**的特征（指纹、人脸）。用户名只是说“我声称是谁”，不算证据。密码加 PIN 都属于“知道的”，仍是同一类，算不上多因素认证。**OAuth** 主要解决授权：让一个应用在你同意后代你访问另一个服务的数据，不能简单等同于“登录协议”。',
 '登录成功后，服务器要给浏览器一个凭据，以后每次请求出示它。常见两种设计。**服务端 Session**：服务器生成一个随机编号（**不透明 ID**，意思是编号本身不包含任何信息），在自己的会话表里记“这个编号 = 用户 7”，以后每次收到编号就去查表。**自包含 Token**（如 JWT）：服务器把“用户 7、几点过期”这些信息（叫**声明**，claims）直接写进 token，再签上名；以后收到 token 只需验证签名，不用查表。',
 '另一个维度是凭据**放在哪里传**：放在 Cookie 里由浏览器自动带上，或者由 JS 放进 `Authorization` 请求头。这和上面那两种设计是交叉组合的：Cookie 里可以装 JWT，Authorization 头里也可以装一个不透明 ID。“**无状态**”指的是服务器处理请求时不依赖之前请求留下的会话记忆，不是说服务器没有用户数据库。用了 JWT 的系统，为了能强制某个用户下线，也常常在服务端留一份撤销名单，所以不能只看 token 格式就说整个系统无状态。'],
 ['先问凭据放在哪传（Cookie / Authorization 头），再问服务器怎么验证（查会话表 / 验签名）。','JWT 不是 Cookie 的替代品，两者可以组合使用。'],
 table=dict(headers=['比较','服务端 Session','自包含、已签名的 Token'],rows=[['客户端拿着什么','一个随机编号','用户声明 + 签名'],['服务器怎么验证','拿编号查会话表','验证签名，再检查声明'],['怎样让它立刻失效','删掉会话表里的那条记录','要另外设计：短过期时间、撤销名单等'],['能不能放进 Cookie','能','也能']]),
 question=question('看到 Cookie: token=某个JWT，能否断定它就是“服务器保存会话表”的方案？','不能。Cookie 只说明凭据是怎么传过去的。要继续看服务器收到后做什么：是拿它查会话表，还是验证 JWT 的签名和声明，或者两者都做。')))
c.append(section('JWT：能读声明，不等于通过认证',[52,53],[
 '课件展示的 JWT 由三段组成，用点隔开：`header.payload.signature`。header 说明用什么算法签名，payload 是声明（比如 `{"sub":"user-7","exp":1700003600}`），这两段都是 JSON 经过 **Base64URL 编码**的结果（一种把任意数据写成网址安全字符的编码，可以直接解码）。第三段 signature 是**签名**：服务器用只有自己知道的密钥，对前两段计算出的一串值。所以三段并不都是 JSON，第三段只是一串字节的编码。还有一种加密形式的 JWT 有五段，不要以为所有 JWT 都是三段。',
 '签名为什么能防伪造？任何人都能解码 payload、读到内容，甚至改掉它；但改完以后，没有密钥就算不出与新内容匹配的签名，服务器一验证就会发现对不上。所以**解码**只是读出内容，**验签**才是确认内容没被改过、确实由服务器签发。验签通过后，还要检查声明里的时间和对象：`exp` 过期时间、`nbf` 生效时间、`iss` 签发者、`aud` 这个 token 是发给哪个服务用的。签名算法也要分清：HS256 用 HMAC，签名和验证用同一把共享密钥；RS256 用一对密钥，私钥签名、公钥验证。',
 '时间声明用 **Unix 秒**表示，也就是从 1970-01-01 起经过的秒数。`iat` 是签发时间，不是过期时间；`exp` 才是过期时间。JS 的 `Date.now()` 返回的是毫秒，要先除以 1000 再和 exp 比较。'],
 ['解码 ≠ 验签 ≠ 解密；普通签名 JWT 的 payload 谁都能读，不保密。','到达 exp 那一秒就已过期：判断有效用 now < exp，不是 now <= exp。'],
 example=example('js','''// 仅演示已验签声明中的 exp 检查；不是完整 JWT 验证器。
const claims = { sub: 'user-7', iat: 1700000000, exp: 1700003600 };
function beforeExpiry(claims, nowSeconds) {
  return Number.isFinite(claims.exp) && nowSeconds < claims.exp;
}
console.log(beforeExpiry(claims, 1700003599)); // true
console.log(beforeExpiry(claims, 1700003600)); // false
// 使用真实时钟时：Math.floor(Date.now() / 1000)''',
 'exp 比 iat 晚 3600 秒，也就是签发后 1 小时过期。现在时刻 1700003599 时，比 exp 早 1 秒，仍有效，返回 true；到 1700003600 正好等于 exp，已经过期，返回 false。这段只演示“签名验证通过之后”的过期判断，真实系统应交给成熟的 JWT 库去验签并检查各项声明。'),
 question=question('把 payload 中 sub 改成 admin，再重新 Base64URL 编码，会得到有效的管理员 JWT 吗？','不会。签名是针对原来的内容算出来的，内容一改，原签名就对不上了；没有服务器的密钥，也算不出新的正确签名。服务器验签失败，直接拒绝。')))
c[-1]['links']=[link('RFC 7519：JWT 声明与验证','https://www.rfc-editor.org/rfc/rfc7519.html')]
c.append(section('发展时间线：按教授要求跳过',[3,17,18],[
 '这些页讲隐私事件，以及各浏览器对第三方 Cookie 政策的变化过程。按教授说明，发展历史不需要重读或记忆；罚款金额、年份、政策发布日期都不会出现在自测里。',
 '其中浏览器的“计划”只是课件当时的情况，不代表现在所有浏览器都这样做。判断技术问题时，仍然回到 Cookie 属性、当前是不是跨站、浏览器实际的策略。'],['跳过年份和事件，保留技术机制之间的区别。']))
c[-1]['kind']='history'
c.append(section('浏览器界面、产品截图与参考页',[10,11,12,13,19,46,54],[
 '这些页是 Chrome、Firefox、Safari 的设置界面、Cookie 列表、阻止选项和参考链接。能看懂列表里的名称、值、域、路径、过期时间就够了；菜单在哪里、默认设置是什么、旧版界面长什么样都不用背。',
 '在浏览器的存储列表里看到一条 Cookie，只说明它被存下来了，不说明每个请求都会带上它。调试时要同时看两处：存储列表里有没有，Network 面板里这个请求的 Cookie 头里有没有，再对照 Path、SameSite 等条件找原因。'],['设置截图只是背景；“存了”和“发了”要分别检查。']))
c[-1]['kind']='background'

build('cookies','Cookies 与 Privacy · 重点串讲',
 '从一个问题开始：HTTP 记不住你是谁，网站怎么知道两次请求是同一个人？先学 Cookie 怎么收发、在什么条件下被带上，再学用 JavaScript 读写它，最后看第三方追踪、浏览器的应对办法，以及 Session 和 JWT 两种登录凭据。政策时间线和浏览器菜单只作背景。',
 ['给一个请求，能判断它会不会带上某条 Cookie，以及页面 JS 能不能读到。','能读懂设置、读取、覆盖、删除 Cookie 的代码，并找出常见错误。','能分清分区存储、Session、JWT 和凭据的传输位置。'],c,'''
Cookie 这一讲学什么|主线：浏览器替服务器保存一小段数据，服务器靠它认出后续请求；再延伸到跨站追踪和登录认证。
内容路线|先看 Cookie 的数据和属性，再看 JavaScript 怎么操作，最后理解隐私机制和认证方案。
Safari 隐私事件背景|历史事件和金额不用背；复习重点是浏览器怎样限制第三方状态。
Cookie 的定义|Cookie 是浏览器保存、按条件随请求发回服务器的一小段数据，不是会自己运行的程序。
一条 Cookie 有哪些字段|name/value 是数据本身；domain、path、过期时间等是浏览器用来决定存多久、发给谁的规则。
属性与默认范围|Domain、Path、Expires、Secure、HttpOnly 各管一件事；不写 Path 时默认是设置它的请求所在的目录，不一定是根路径 /。
为什么网站需要 Cookie|登录、偏好、购物车都要把多次请求认成同一个人；Cookie 常只存编号，具体数据可以放在服务器上。
网站怎样积累信息|网站把你填的表单和多次访问记录关联起来；Cookie 不会凭空拿到你的姓名、地址或电脑上的文件。
Cookie 做不到什么|它不能自己运行，也不能绕过浏览器的域规则去读别的网站的 Cookie。
Chrome 设置截图|界面说明浏览器能查看和控制 Cookie；菜单名称和位置不用记。
Firefox 设置截图|知道这里控制隐私和网站数据即可，旧版设置路径不是重点。
Firefox 存储列表|列表里的名称、域、路径、过期时间可以帮你判断作用范围；但存着不等于每个请求都会带上。
Safari 设置截图|每个浏览器的隐私设置界面不同，技术判断要回到具体请求和浏览器策略。
第三方 Cookie 的实例|以“当前地址栏里的网站”为参照判断第一方或第三方，不是按公司名字分。
Cookie 的几种分类|按存多久、HttpOnly、Secure、SameSite 是四个不同的角度；会话 Cookie 在浏览器恢复标签页时可能不会消失。
跨站追踪的请求链|两个网站都嵌了同一个第三方，第三方就能用它自己域下的同一个编号把两次访问连起来。
第三方 Cookie 政策历史|浏览器的阶段计划属于发展历史，路线图里的年份和进度不用记。
政策转向与应用追踪背景|政策事件只是动机，不代表某个默认行为对所有用户和浏览器都成立。
浏览器隐私策略对比|默认拦截行为随版本和用户设置变化；这页是背景，判断时要看实际请求。
浏览器处理流程|响应里的 Set-Cookie 让浏览器存下；之后每个新请求，浏览器按范围、过期、HTTPS、跨站规则筛选后再带上。
原始 HTTP 往返|图片等子资源请求也会带 Cookie；响应里设置用 Set-Cookie，请求里带回用 Cookie，方向相反。
范围、覆盖与删除|同名但 Path 不同的 Cookie 可以同时存在；删除时要对准原来那条的域和路径。
document.cookie 的读写模型|读到的是当前页面能看到的全部 Cookie 拼成的字符串；写一次只设置一条，不会清空其他。
特殊字符编码|值里的分号等字符要先编码，否则会被当成 Cookie 的格式符号；编码不能保密。
escape 旧示例|课件用的 escape 是旧函数；现在改用 encodeURIComponent，并注意它和 encodeURI 的区别。
编码输出截图|空格变成 %20 只是换了写法，解码后就能还原原文。
设置 Cookie 的函数|课件的过期参数要传 Date 对象；如果调用时传的是天数，函数里必须先换算。
读取 Cookie 的函数|要按完整的“名字=”匹配，并保留值里的等号；不要照抄带弯引号或未转义的正则。
删除 Cookie 的函数|名字后面必须有等号，再把过期设为现在；Domain 和 Path 要和原来那条一致。
复用 Cookie helpers|把读写删函数放进单独的脚本文件可以复用，但引入后还要真正调用它们。
名字与颜色表单|先分清 input 的 name、value、checked 各是什么，再看保存函数实际拿到了哪个值。
保存偏好的事件代码|天数和 Date 对象不能混用；同名同路径直接写入就会覆盖；没选颜色时要有默认值。
恢复偏好的结果|背景色是代码读出 Cookie 后设置的；Cookie 存在本身不会改动页面。
广告网络的参与者|发布者提供页面，广告主出钱投广告，广告网络负责匹配，访问者的浏览器负责发出请求。
画像与标识关联|Cookie 里可以只放一个看不出身份的编号，服务器用它把访问和广告记录串起来。
广告数据流图|分清浏览器发给网站的请求和网站服务器转给广告服务器的数据；后者不代表能跨域读 Cookie。
Analytics 行为统计|统计访问来源、页面和行为；不含姓名的编号仍可能串起同一个人的多次访问。
Conversion 转化关联|把“看了广告”和“后来下单”关联起来；课件里的保存期限只是案例设定，不是固定规则。
第三方状态的正常用途|嵌入的支付、客服、登录组件也靠第三方状态工作，不能把所有第三方 Cookie 都当成广告。
嵌入内容与登录体验|视频、文档、评论等嵌入内容，要看它来自哪个域，以及能不能拿到用户在那个域的登录状态。
替代机制的内容地图|CHIPS、Storage Access、存储分区、相关网站集合、FedCM 各解决不同问题，名字不能互换。
CHIPS 分区示意|同一个第三方在不同顶层站点下各存一份 Cookie，按顶层站点分开，所以无法跨网站共用。
Storage Access API|嵌入内容可以请求读取自己没分区的状态，需要浏览器同意；课件里的参数名和返回值写法需要更正。
FedCM 联合身份|专门处理“用某个身份提供者的账号登录另一个网站”，不是通用的跨站数据读写接口。
退出追踪与浏览器控制|偏好信号、Cookie 策略、资源拦截是三种力度不同的机制；清空 Cookie 可能把“已退出”的选择一起清掉。
Do Not Track 设置截图|这个选项只是发出“请不要追踪我”的请求，网站可以不理，不等于真正拦截。
内容拦截器的作用|按规则直接不加载某些资源或请求；拦不拦取决于规则匹配，不取决于 Cookie 的名字。
按用途分类 Cookie|necessary、performance、functional、targeting 是用途说明，不能据此推断有没有 HttpOnly 或 Secure。
认证因素与身份|用户名只是声称身份；密码、持有的设备、生物特征是三类不同证据，两个密码类秘密不算多因素。
原生认证与凭据存储|分别判断：怎样验证身份、凭据存在哪里、请求时怎样带上；Cookie 自动携带，内存或 localStorage 要由 JS 手动放进请求。
有状态与无状态认证|对比“拿编号查会话表”和“验证 token 自带的签名”；两种凭据都可以放进 Cookie。
JWT 的三段结构|签名 JWT 是编码后的 header、payload 和 signature；第三段不是 JSON，能解码也不等于验过签。
JWT 声明与时间|iat 是签发时间，exp 是过期时间，单位都是秒；没过期也必须先验签名和其他声明。
课件参考链接|参考页用来追查出处，不增加背诵内容；关键规则已在相应章节附上官方文档。
''',
 ['HTTP 一讲讲了请求头和响应头；Cookie 借这些头把多次访问关联起来。','DOM / 表单负责收集和恢复偏好；Node 服务器可以设置 HttpOnly Cookie。','和 REST 对照：存资源数据、记住客户端会话、携带登录凭据是三个不同的问题。'],
 ['能否按 Domain、Path、过期、Secure、SameSite 判断这条 Cookie 发不发？','能否说明 HttpOnly 的 Cookie 为什么仍会随请求发送？','能否修正“删除时漏了等号”“Path 不一致”“Date 和天数混用”这几个错误？','能否画出同一个第三方在两个顶层站点下各自的分区？','能否分清 JWT 的解码、验签、过期检查，以及 Cookie 只是携带方式？'])

r=[]
r.append(section('Web Service：让程序通过约定接口取数据',[1,2,3,4,5],[
 '人打开网页看到书名和价格；可如果是程序想拿这些数据，从网页里猜“哪个 div 是价格”既麻烦又容易坏。**Web Service** 就是专门给程序用的网络接口：双方事先约好“发什么请求、用什么方法、会收到什么结构的数据”。这份约定叫接口**契约**，按契约写的客户端不需要解析网页。给程序调用的接口统称 **API**（Application Programming Interface）。',
 '课件把 SOAP、REST、Cloud Services 并列，但它们不在同一个层面上。**SOAP** 是一种消息协议，规定请求和响应都要用特定格式的 XML“信封”包起来。**REST** 是一种架构风格，也就是一组设计原则（下一节讲）。**Cloud Services** 说的是服务部署在云平台上，和接口怎么设计无关。设计或分析接口时，要把通信方式、传输协议（如 HTTP）、数据格式（如 JSON、XML、Protobuf）、认证方式、运行平台分开看；用 JSON 只说明数据格式，说明不了整体架构。'],
 ['先读接口契约：输入什么、得到什么，再看具体的 SDK。','同一个云服务可以同时提供多种风格的 API。'],
 question=question('某服务部署在云端、返回 JSON，是否就一定是 REST？','不一定。部署在哪、用什么数据格式，都不能说明它是 REST。要看它是否按资源组织接口、是否用统一的 HTTP 方法、每次请求是否自带完整信息等设计原则。')))
r.append(section('资源、表示与无状态请求',[8,10],[
 'REST 的出发点是把服务器上的东西都看成**资源**：一本书、一个订单、一个用户。每个资源用一个 **URI**（网址路径）来标识，比如 `/books/7` 就是“7 号书”。客户端请求时拿到的不是资源本身，而是它的一份**表示**（representation），比如一段描述这本书的 JSON；同一本书也可以表示成 HTML 或 XML。资源也不一定对应磁盘上真有一个 7.json 文件，它可能来自数据库。',
 'REST 提出了几条设计约束：客户端和服务器分离、无状态、响应可以被缓存、统一接口、分层系统，以及可选的“服务器下发代码给客户端运行”（code-on-demand）。其中**无状态**最常考：每个请求都要自带完整信息，服务器不靠记住“这个客户上一步做了什么”来理解它。`GET /books/7` 自己就说清楚了要哪本书；如果设计成 `GET /selected-book`，服务器得先回忆你之前选过哪本，这就依赖了会话上下文。注意，服务器在数据库里存图书数据并不违反无状态，那是资源本身的数据，不是“记得你上一步”。',
 '课件第 10 页用“不使用 Cookie”来强调无状态，但真正要判断的是请求是否自带完整信息，不能只看有没有 Cookie。另外，REST 本身不负责加密或认证：加密靠 HTTPS；80、443 端口能不能穿过防火墙取决于网络策略，也不是永远畅通。'],
 ['资源是被操作的对象，URI 标识它，表示是实际传输的内容。','无状态 ≠ 不用数据库，也不等于请求里不能带凭据。'],
 question=question('GET /books/7 时服务器查询数据库，是否违反 REST 的无状态约束？','不违反。数据库里存的是资源数据。无状态要求的是：请求本身已经说清要哪本书，服务器不需要记住这个客户之前的操作步骤就能处理。'),
 links=[link('Fielding：REST 的约束与无状态通信','https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm')]))
r.append(section('HTTP 方法：动作、安全性与幂等性',[16],[
 '先想清楚要做哪种动作，再选方法：读取用 GET，新建用 POST，整体替换用 PUT，改一部分用 PATCH，删除用 DELETE。判断方法还有两个性质。**safe（安全）**：这个请求的含义只是读，不打算改服务器上的数据；服务器顺手记一条访问日志不算违反。**idempotent（幂等）**：同一个请求发一次和连发多次，对资源造成的最终效果一样；每次的响应内容或状态码可以不同。',
 '为什么在乎幂等？网络不稳时，客户端没收到回复，常常会自动重发。幂等的请求重发不会出事，不幂等的就可能出问题。`DELETE /books/7`：第一次删掉了，第二次返回“不存在”，但两次之后的结果都是“书不存在”，所以幂等。`POST /orders` 重发一次可能多出一笔订单，不幂等。PATCH 要看具体操作：“把价格设为 20”重复几次都是 20，幂等；“价格加 1”每次都变，不幂等。所以不能简单地说 PUT、PATCH 都是“更新”。'],
 ['safe 的方法一定幂等；幂等的方法不一定 safe（如 PUT、DELETE）。','判断幂等就问：重发一次会不会多造成一次效果。'],
 table=dict(headers=['方法','典型用途','Safe','幂等'],rows=[['GET','读取资源的表示','是','是'],['HEAD','和 GET 一样，但响应不带正文','是','是'],['OPTIONS','询问服务器支持哪些方法等选项','是','是'],['POST','提交数据处理 / 在集合里新建一项','否','不保证'],['PUT','在指定 URI 创建，或整体替换成给定内容','否','是'],['PATCH','只修改一部分','否','不保证'],['DELETE','删除指定资源','否','是']]),
 example=example('text','''初始：/books/7 的 price = 10
PUT 同一完整表示 {"id":7,"title":"Web","price":20} 两次 → 20
PATCH 操作「price 增加 1」两次 → 12
DELETE /books/7 两次 → 资源仍不存在（响应可不同）''',
 '三个实验各自从初始状态开始。PUT 每次都把书整体替换成同样的内容，做几次都是 20。“加 1”的 PATCH 每做一次就多加一次，10 → 11 → 12。DELETE 第二次虽然可能返回 404，但资源的最终状态和删一次一样，所以是幂等的。'),
 question=question('DELETE 第一次返回 204，第二次返回 404，是否因此不幂等？','不是。幂等看的是对资源的最终效果，不看响应是否相同。删一次和删两次，结果都是这本书不存在。')))
r[-1]['links']=[link('RFC 9110：safe 与 idempotent','https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2'),link('RFC 5789：PATCH 方法','https://www.rfc-editor.org/rfc/rfc5789.html#section-2')]
r.append(section('同一资源可以返回 HTML、XML 或 JSON',[11,12,14,20],[
 '课件用同一套图书操作，分别展示 HTML、XML、JSON 三种表示。格式变了，资源“7 号书”还是同一个。客户端和服务器靠两个请求 / 响应头来商量格式：**Accept** 写在请求里，表示“我希望收到哪些格式”；**Content-Type** 写在消息上，说明“这条消息的正文实际是什么格式”。请求带正文时，请求的 Content-Type 说明请求正文的格式；响应的 Content-Type 说明响应正文的格式。服务器给不出客户端想要的格式时，可以回 406 Not Acceptable。',
 '第 20 页说 HTML 不适合作 REST 的响应，这不是协议规定：第 11 页就展示了用 HTML 和链接完成的 REST 交互，REST 也从没规定必须用 JSON。第 14 页写的 `text/json` 应该改成标准的 `application/json`；JSON 里的引号、逗号、数组也必须合法。',
 '表示里还可以带**链接**，告诉客户端下一步能做什么，比如书的详情里给出“下单”的地址，客户端顺着链接走，不用自己拼网址。REST 说的**统一接口**不只是“把函数名换成网址”，还包括：每个资源有可识别的地址，每条消息自己说明自己（比如带 Content-Type），以及通过表示里的链接推动下一步交互。'],
 ['Accept：我想要什么格式。Content-Type：这条消息实际是什么格式。先看 Content-Type 再决定怎么解析。','HTML 也可以是资源的表示；用了 JSON 也不能证明就是 REST。'],
 example=example('http','''GET /books/7 HTTP/1.1
Host: api.example
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json
Vary: Accept

{"id":7,"title":"Web","links":{"self":"/books/7","orders":"/orders"}}''',
 '上面是请求，下面是响应。客户端说想要 JSON，服务器回 200，并用 Content-Type 说明正文是 JSON。`Vary: Accept` 是写给中间缓存看的：同一个网址会因为 Accept 不同而返回不同格式，缓存要分开存。正文里的 links 告诉客户端这本书自己的地址和下单的地址。'),
 question=question('Accept:application/json 与响应 Content-Type:text/html 谁决定 response.json() 能否正确解析？','由响应实际的正文决定，Content-Type 如实描述了它：这里服务器发来的是 HTML，response.json() 会解析失败。请求里的 Accept 只是愿望，不会把 HTML 变成 JSON。应先检查状态码和 Content-Type 再解析。')))
r.append(section('创建订单：请求体、201 与 Location',[13,15],[
 '`POST /orders` 的意思是“往订单集合里新建一个订单”。订单内容放在请求**正文**（body）里，请求的 Content-Type 告诉服务器正文是什么格式，服务器才知道怎么读。创建成功后，服务器回 **201 Created**（“已创建”），并在 **Location** 响应头里给出新订单的地址，比如 `/orders/42`。Location 不是格式说明，也不会让浏览器像 302 重定向那样自动跳过去，它只是告诉客户端“新东西在这里”。',
 '课件分别用 XML 和 JSON 演示了同一个流程。下面改用合法的 JSON，并写清楚字段。要记住：价格、库存、用户有没有权限下单，都必须由服务器检查，不能因为客户端在请求里写了什么就照单全收。'],
 ['请求的 Content-Type 说明“我发的正文是什么格式”；201 + Location 说明“创建好了，在这里”。'],
 example=example('http','''POST /orders HTTP/1.1
Host: api.example
Content-Type: application/json

{"bookId":7,"quantity":2}

HTTP/1.1 201 Created
Location: /orders/42
Content-Type: application/json

{"id":42,"bookId":7,"quantity":2}''',
 '上半是请求，下半是成功的响应，是两条消息。客户端想查看新订单，就再发 `GET /orders/42`。如果把同样的 POST 再发一次，服务器可能又建一个 /orders/43，这就是 POST 不幂等的表现。'),
 question=question('创建成功后返回 201 和 Location:/orders/42，客户端怎样读取新订单？','再发一个 GET /orders/42。201 表示创建成功，Location 给出新资源的地址；但这并不能保证重发 POST 不会产生重复订单。')))
r.append(section('URI 与输入位置：让请求意图清楚',[36],[
 '网址用来标识“哪个资源”，动作交给 HTTP 方法表达：`GET /books/7` 读书，`POST /orders` 建订单，`DELETE /orders/42` 删订单。不要把动词或程序文件名塞进网址，比如 `GET /deleteOrder?id=42`。问题在于 GET 被约定为“只读”，浏览器的**预取**（提前加载你可能点的链接）和搜索引擎的**爬虫**都会放心地自动访问 GET 链接，结果订单就被误删了。',
 '**查询字符串**（query string，网址里 ? 后面的 `key=value&...`）很适合表达筛选、排序、分页，比如 `/books?author=Ada&page=2`。课件说“尽量少用 query”，不是禁止使用。读取资源通常用 GET，但查询条件很复杂、很长时，有的接口会按约定改用 POST 把条件放进正文，第 16 页提到过这种例外，所以第 36 页的 always 不能机械套用到所有 API。'],
 ['路径标识资源，query 放筛选、排序、分页参数，正文放要提交的内容。','路径里用名词只是一个好迹象，不足以证明整个接口符合 REST。'],
 example=example('js','''const url = new URL('/books', 'https://api.example');
url.searchParams.set('author', 'Ada & Bob');
url.searchParams.set('page', '2');
console.log(url.href);
// https://api.example/books?author=Ada+%26+Bob&page=2
console.log(url.searchParams.get('author')); // Ada & Bob''',
 '`searchParams.set` 会自动编码参数值：& 在 query 里是参数分隔符，所以被写成 %26，空格写成 +，作者名不会被拆成两个参数。读回来时又自动解码成 "Ada & Bob"。不要自己先编码一遍再交给 searchParams，否则会被编码两次。'),
 question=question('GET /books?author=Ada&page=2 是否因为使用 query string 就不符合资源化设计？','不是。这个请求读的是“图书集合”，query 只是说明筛选条件和第几页，完全符合按资源设计的思路。不能看到问号就判定不符合 REST。')))
r.append(section('客户端调用：原始 HTTP、SDK 与凭据',[6],[
 '调用 API 有两种方式：自己用 `fetch` 拼 HTTP 请求，或者用服务商提供的 **SDK**（一组封装好的函数）。SDK 替你处理了请求格式、数据转换这些细节，但底层仍是 HTTP 请求，状态码、调用次数限制（配额）、身份凭据、错误处理这些问题你还是要懂。访问受保护的接口时，常在请求头里写 `Authorization: Bearer <token>`。**Bearer** 的意思是“持有者”：谁拿着这个 token，服务器就认谁有权限，所以 token 不能泄露。token 常通过 **OAuth** 流程获得，OAuth 解决的是授权问题。',
 '客户端代码要先检查 HTTP 状态再解析数据。前面 Node 一讲讲过：fetch 收到 404，Promise 照样正常完成，不会自动进 catch。下面的代码只展示调用的写法，地址和 token 都是占位值；真要运行，需要对应的服务器、有效凭据，跨源时还需要服务器开启 CORS。'],
 ['CORS（浏览器能否读跨源响应）、认证（你是谁）、HTTPS（传输加密）、数据解析是四个不同问题。'],
 example=example('js','''async function loadBook(apiBase, accessToken) {
  const response = await fetch(new URL('/books/7', apiBase), {
    headers: {
      Accept: 'application/json',
      Authorization: `Bearer ${accessToken}`
    }
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}
// 有真实 API 时调用：await loadBook(apiBase, accessToken)
// 200 + {"id":7,"title":"Web"} → 返回对象
// 404 → 抛出 Error("HTTP 404")''',
 '定义函数时不会发请求，调用时才发。服务器回 200 和 JSON 正文：response.ok 为 true，解析后返回书的对象。服务器回 404：ok 为 false，函数主动抛出 Error("HTTP 404")，调用方可以用 try/catch 接住。把 token 写进 Authorization 头只是出示凭据，是否有效由服务器验证；跨源时也要服务器在响应里允许，客户端自己加 CORS 头没有用。'),
 question=question('fetch 返回 404 时，为什么直接写 response.json() 可能把错误对象当成正常数据？','404 不会让 fetch 失败。如果服务器的错误响应正文也是 JSON（比如 {"error":"not found"}），response.json() 照样能解析成功，代码就会把这个错误信息当成书的数据。所以要先检查 response.ok。')))
r.append(section('REST、SOAP、RPC、GraphQL 如何比较',[9],[
 '区分它们，就问“接口是围绕什么组织的”。**REST** 围绕资源：每样东西有一个网址，用统一的 HTTP 方法操作。**RPC**（Remote Procedure Call，远程过程调用）围绕函数：像调用本地函数一样，告诉服务器“执行 getBook，参数是 7”。**SOAP** 规定了一套 XML 信封格式来包装请求和响应。**GraphQL** 先用 schema 描述有哪些数据和字段，客户端用一种查询语言写明“我要哪本书的哪些字段”。它们都可以跑在 HTTP 上，但不会因此变成同一种东西。',
 '不要背“哪个永远更简单、更强”。比如只想要书名：GraphQL 可以只查 title 字段；REST 也可以专门提供一个精简的表示，或者支持字段筛选参数。哪个更合适，还要看缓存、错误处理、版本升级和团队实现。'],
 ['把协议、架构风格、查询语言、数据格式放在不同层面比较。'],
 table=dict(headers=['方式','读 7 号书的写法示意','抓住的区别'],rows=[['REST 风格 HTTP','GET /books/7','资源 + 方法'],['JSON-RPC','{"method":"getBook","params":[7],"id":1,"jsonrpc":"2.0"}','调用远程函数'],['SOAP','把请求放进 XML Envelope（信封）里','规定消息的封装格式'],['GraphQL','{ book(id:7) { title } }','按 schema 选择要哪些字段']]),
 question=question('请求 body 使用 JSON-RPC 的 method:getBook，就因为 JSON + HTTP 而变成 REST 吗？','不会。这个接口是按“调用哪个函数”来组织的，属于 RPC。用 JSON 只是数据格式，用 HTTP 只是传输方式，都不改变它的接口风格。')))
r.append(section('读懂 Flickr 示例：JSONP 不是 JSON',[21,22,23,24],[
 '先说 **JSONP** 是怎么来的。早年浏览器不允许页面用 JS 读取别的网站的响应，但 `<script src="别的网站">` 标签加载跨站脚本是允许的。于是一些服务把数据包在一个函数调用里返回，比如 `jsonFlickrApi({...数据...})`；页面先定义好 jsonFlickrApi 这个函数，再用 script 标签加载，数据就作为参数传进函数里了。所以 JSONP 的响应其实是一段 JavaScript 代码，不是 JSON。',
 '课件第 23–24 页标题写着 JSON，正文却带着 `jsonFlickrApi(...)` 包装，这就是 JSONP。`JSON.parse` 只接受纯 JSON 文本，遇到前面的函数名就报语法错误；网址里写了 `format=json` 也说明不了实际返回的是什么，要看响应本身。更不能用 `eval` 去执行不可信的响应，那等于让对方在你的页面里运行任意代码。现在跨站读数据应使用 CORS。',
 '把包装去掉，看里面的数据结构：`photos` 是一个装分页信息的对象，里面的 page、pages、perpage、total 分别是当前第几页、总页数、每页几张、总共几张；`photos.photo` 才是照片数组。对外层的 photos 对象直接调用 map 会报错，因为它不是数组。下面只用本地数据练习，不访问课件里的旧服务和 key。'],
 ['先看响应有没有函数名包装，再沿着字段找到真正的数组。','JSONP 是可执行的 JS，不是 JSON；不要用 eval 处理不可信响应。'],
 example=example('js','''const raw = '{"photos":{"page":1,"pages":10,"photo":[{"id":"7","title":"Sun"},{"id":"8","title":"Moon"}]}}';
const data = JSON.parse(raw);
console.log(data.photos.photo.map(item => item.title)); // ["Sun", "Moon"]
const jsonp = `jsonFlickrApi(${raw})`;
try { JSON.parse(jsonp); } catch (error) {
  console.log(error.name); // SyntaxError
}''',
 'raw 是合法 JSON，解析成对象后，沿 data.photos.photo 找到数组，map 取出每张照片的标题。jsonp 前面多了函数名和括号，变成了 JS 的函数调用语法，JSON.parse 看到第一个字母 j 就报 SyntaxError。这和跨域没有关系，纯粹是格式不对。'),
 question=question('JSON.parse("jsonFlickrApi({\"photos\":{}})") 为什么失败？','整段文字是一个 JS 函数调用，不是 JSON。JSON 只能以对象、数组、字符串、数字等开头，不能以函数名开头。应该请求接口提供的纯 JSON 格式，或按接口约定的方式处理。')))
r.append(section('地图与商品案例：读请求和数据结构',[25,26,29,30],[
 '地图例子里有两种方向相反的查询：**地理编码**（geocoding）是输入地址、得到经纬度坐标；**反向地理编码**是输入坐标、得到地址。不管哪个服务，读接口都按同一个顺序：输入哪些参数 → 服务做什么 → 返回什么结构的数据。旧服务的网址、key、完整参数列表不用背，真正接入时查当时的接口文档。',
 '第 29 页的数据流图把系统分成三层：客户端、处理请求消息的中间层、存数据的数据层。第 30 页是商品相关数据之间的关系图（哪个实体通过哪个 ID 关联哪个实体）。图上写着 XML/HTTP，只说明用什么格式、走什么协议，不能证明它满足 REST 的全部约束。读响应时要沿着层级一层层找字段，不要把实体的 ID 和显示用的名称搞混。'],
 ['参数和字段的含义以接口文档为准，不能凭服务商名字或字段名猜。'],
 example=example('js','''const response = {
  resources: [{ name: 'Campus', point: { coordinates: [34.02, -118.29] } }]
};
// 本例明确约定 coordinates 顺序为 [latitude, longitude]。
const place = response.resources[0];
const [lat, lon] = place.point.coordinates;
console.log(`${place.name}: lat=${lat}, lon=${lon}`);
// Campus: lat=34.02, lon=-118.29''',
 '沿着 resources[0] → point → coordinates 一层层取到坐标数组，再用解构 `[lat, lon]` 拿出前两项。这是为了练习自己编的响应结构，不代表任何服务现在的真实字段。有些格式（如 GeoJSON）规定的顺序是 [经度, 纬度]，正好相反，读之前必须看文档。'),
 question=question('看到 coordinates:[34.02,-118.29]，能否只凭数组名称确定第一项是纬度？','不能。字段名 coordinates 只说明这是坐标，没说明顺序。本例是事先声明了 [纬度, 经度]；另一些格式用相反的顺序，必须看接口文档。')))
r.append(section('API 调试工具：会配置请求即可',[17,18,19],[
 'Postman、Hoppscotch、Apidog 的截图展示的是同一件事：选方法、填网址、设置请求头和正文，发出请求后查看状态码、响应头和正文。课程重点是读懂 HTTP，不是记工具的价格或按钮位置。',
 '比如测试 POST /orders：先确认请求头 Content-Type 是 application/json、正文是合法 JSON，再检查返回的是不是 201、有没有 Location。响应窗口里显示了一段漂亮的 JSON，不代表状态码就是对的。'],['工具只是用来观察请求的窗口；方法、头、正文要你自己配对。']))
r[-1]['kind']='background'
r.append(section('云平台、目录与产品配额：背景阅读',[7,27,28,31,32,33,34,35],[
 '这些页展示云上的各种服务：运行程序的计算服务、存储、内容分发、商品 API、搜索、云同步。要分清三件事：云平台提供运行环境和各种服务；SDK 让你的程序调用这些服务；REST 是设计接口的一种风格。三者不能互相替代。“不用自己维护服务器”也不代表没有服务器，只是服务器由云厂商管理。',
 'App Engine 的旧配额、EC2 的示例价格、支持的语言和操作系统、产品目录都会变，不用背，也不能当成现在的服务承诺。第 34 页的可编程搜索，重点是理解“把外部服务的能力嵌进自己的页面”。'],['记住“把程序托管在云上”和“调用云服务的 API”是两回事，产品列表、价格、旧版本都跳过。']))
r[-1]['kind']='background'

build('rest','Web Services 与 REST · 重点串讲',
 '围绕“书”和“订单”两个例子，读懂一条 API 请求：要操作哪个资源、用什么方法、正文是什么格式、服务器怎样回应。少背产品列表，多练方法的含义、无状态和代码的输出。',
 ['能按资源和动作选出合适的网址、方法和参数位置。','能分清 safe 与幂等、JSON 与 JSONP。','能解释 Accept、Content-Type、201、Location 和无状态通信。'],r,'''
Web Services 与 REST|本讲把前面的 HTTP、JSON、Node 串起来，讲程序之间的接口怎样设计、怎样调用。
内容地图|先分清几类服务，再看 REST 的方法、格式和认证，最后把云服务当作应用场景。
从网页到程序接口|人读网页；程序通过约定好输入输出的 API 获取数据，不用去解析网页结构。
几类 Web Services|SOAP 是消息协议，REST 是设计风格，云服务说的是部署位置，三者不是同一层面的分类。
设计 API 的考虑维度|通信方式、协议、数据格式、认证、平台要分别判断；用了 JSON 不代表定下了接口架构。
调用方式与访问凭据|直接发 HTTP 和用 SDK 都要遵守接口约定；OAuth、Bearer token、错误状态码、调用配额是不同的问题。
云服务范围|计算托管、存储、备份、内容分发是按能力分类；价格和产品例子只是背景，不用逐个背。
REST 的资源视角|网址标识资源，表示传递资源当前的内容，统一接口组织操作；提出者和年份不用记。
接口风格比较|REST、SOAP、RPC、GraphQL 组织接口的方式不同，不能只凭是否用 HTTP 或 JSON 来判断。
无状态与传输保护|每个请求要自带完整信息；服务器有数据库不违反无状态；REST 本身不负责加密和认证。
HTML 图书流程|书单链接、详情链接和下单操作说明 HTML 也能作为资源的表示，并引导下一步操作。
XML 图书表示|同样的书单和详情可以用 XML 表达；换了格式，被标识的资源还是同一个。
XML 创建订单|客户端用 POST 提交订单内容，服务器回 201 Created，并用 Location 给出新订单的地址。
JSON 图书表示|用 JSON 对象和链接表达书单和详情；Content-Type 应写 application/json，不是课件里的 text/json。
JSON 创建订单|请求正文必须是合法 JSON；成功响应的 Location 让客户端下次能 GET 到新订单。
方法与复杂参数|分清 GET、POST、PUT、PATCH、DELETE、HEAD、OPTIONS；safe 和幂等要分别判断。
Postman 请求检查|会设置方法、网址、请求头和正文就够了，套餐和配额不是考点。
Hoppscotch 请求检查|工具换了，看的还是同一套 HTTP 请求和响应字段，不能凭界面名称推断结果。
Apidog 请求检查|调试窗口只是载体；状态码对不对、正文格式对不对、业务数据对不对要分三步检查。
响应格式的边界|JSON、XML、CSV、HTML 都可以作为表示；“REST 不能返回 HTML”不是协议规定。
Flickr 接口案例|按实际的请求和响应来理解接口；不要用课件里的示例 key，也不能凭品牌断定它完全符合 REST。
Flickr 网站截图|这页只是照片服务的背景；重点在后面几页的请求和响应数据结构。
JSONP 响应文本|jsonFlickrApi(...) 是一段 JS 函数调用，不能整段交给 JSON.parse。
分页对象与照片数组|photos 里装的是分页信息，photos.photo 才是要逐项遍历的照片数组。
地图查询的输入|地址查坐标和坐标查地址输入不同；参数要按接口约定填写，并正确编码。
地图响应约定|格式参数和回调参数可能改变返回形式；最后要核对实际的 Content-Type 和正文结构。
AWS 服务与价格示例|计算服务、机型和收费方式用来说明云的能力；旧价格和机型不用记，也不是现在的报价。
商品服务的调用者|联盟网站、商家和开发者是不同的 API 使用者；产品名称和旧申请流程只是背景。
商品服务数据流|分清客户端、处理消息的中间层和数据存储层；用 XML 加 HTTP 不代表完全遵守 REST。
商品数据模型|实体之间通过 ID 关联；读嵌套响应时沿正确的字段路径找，完整字段树不用背。
Google API 目录|目录展示能调用哪些服务，不是本章要记的清单。
App Engine 托管|平台负责运行你的程序，你仍要写处理请求的代码；调用 API 和把程序托管到云上是两回事。
托管配额截图|旧配额、版本和收费表会变，看看即可，不能用来推断现在平台的限制。
可编程搜索集成|可以把外部搜索服务嵌进自己的页面；重点是谁负责调用、谁负责显示，不是配置界面的旧名字。
iCloud 开发者能力|云同步和存储是另一类服务场景，历史系统版本和套餐规格不用记。
REST 设计原则|用表示资源的网址、正确的方法、可跟随的链接表达操作；query 可用于筛选；GET 不能用来做删除这类修改。
''',
 ['HTTP 旧章讲了报文格式；Node / Express 把方法、路径、正文对应到处理函数。','React 发请求后，用返回的资源数据更新 state；界面怎么排版交给响应式 CSS。','Cookie / Token 讲凭据怎么携带；REST 的无状态还要另外检查请求是否依赖会话记忆。'],
 ['能否为查书、建订单、整体替换、局部修改、删除选对方法？','能否说明重复 DELETE 响应不同仍然是幂等？','能否解释 201 + Location，以及 Accept 和 Content-Type 各自的方向？','能否指出 HTML 也能作为表示、JSONP 不是 JSON？','能否分清“资源数据库”和“记住客户之前的操作步骤”？'])

print('Wrote Cookies (54 pages) and REST (36 pages), with examples and final-review questions.')
