#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
import html as H

out = Path("/workspace/bd-thai-all/_buddhadhamma/reader-kit/rounds/reader-d/stage-1/stage-1-review.html")

def esc(s):
    return H.escape(s)

# Judgment data
# status: adopt | adopt-mod | reject | discuss
items = []

def add(mod, id_, title, status, reason, note=""):
    items.append(dict(mod=mod, id=id_, title=title, status=status, reason=reason, note=note))

add("一","1.1","阶段一增量修补 / 阶段四归档重构设想","adopt",
    "同意：阶段二专家1–6仍引用旧编号，阶段一不可重构。作废用删除线+文首裁决总表。阶段四仅意向。")
add("二","2.1","括注总则重订（R12-6/T40-1等，15字上限）","adopt",
    "同意拆解连环补丁。唯一纯巴利禁区限于列表冒号前词头；正文短括注放行；五项禁区与RT19-9对齐。字数：中文≤15，巴利与标点不计入；嵌套〔pali〕内巴利亦不计入。")
add("二","2.2","blockquote括注暂缓（T40-10 vs RC-3）","adopt",
    "同意D轮暂缓符号重排；已决称呼/词表/硬伤文字仍改。")
add("二","2.3","等号（=）专有体例","adopt",
    "同意半角两侧空格；更新标点脚本放行合规式。取舍以语境为准、优先保留EN原式——执行时记入台账，不另开死规则。")
add("二","2.4a","T40-5「：即」改为可选","adopt","同意；冒号已承担解释功能时「即」可省。")
add("二","2.4b","T40-2破折号按句限额","adopt","同意按句；标题禁双破折号；夹注后不挂「的」。")
add("二","2.4c","T40-7一句多冒号豁免/严改","adopt","四类豁免与四类严改边界清楚，可执行。")
add("二","2.4d","列表规则T40-3/RT15-4/RT27-1","adopt","纠正T40-3写反；允许无释义纯名词项与带释义项并存但句式分区一致。")
add("二","2.4e","斜杠体例唯一化","adopt","四类边界可消弭1.5/concepts-03/#17互搏；同步修错例。")
add("二","2.4f","并列引号三刀切与R12-2更正","adopt","同意；Ch.10「乐于（…）涅槃」类范围标示予以保留例外。")
add("二","2.5","数字空格、交叉引用、脚注位置与双向互核","adopt",
    "采纳保留数字两侧ASCII空格（本书既有体例）。专家0 faith章以GB排版惯例反对——记录异议，本轮不改既定空格规则。附注引用前置、参见不加冒号、T40-12升格双向互核：同意。")
add("三","3.1","拉丁冻结四类免批登记+取消同章不复注硬限","adopt-mod",
    "方向完全同意：不废除冻结；绝对冻结区不动；四类免请示但逐处登记latin-allow（why写类别）。「自动准入」≠跳过frozen_check。",
    "修改点：白名单中 Namassamāno sambuddho→sambuddhaṁ 建议移入第二级（语法格位，非单纯typo）。其余第一级词形同意；sampaṭicchanna/pittivisaya保留不改。")
add("三","3.2","h2–h4有限解冻、Ch.15/19、配图边界","adopt",
    "同意条件解冻；第九章章名不改；nav短名「佛法」授权为例外（见商量项确认书名号）；配图alt入勘误队列、正文错引立即改。")
add("三","3.3","敬称规范与非正文纳管","adopt",
    "同意尊者前、长老等后、禁双叠；修正1.3旧「长老前置」；非正文22份入D01/D21。")
add("四","4.1","RB01-1纠偏、废Rule45、导论/后记人称","adopt",
    "同意硬伤直接改；脚注保号改写；人称还原严格限导论+作者后记。")
add("四","4.2","经文/偈颂尺度、重引、人称、经vs注疏","adopt",
    "同意；自他/讹误移出R14-3禁用；Style#5有情主语保留「被称为」。")
add("四","4.3","禁机械「靠」与负面清单","adopt","同意扩充RC-1。")
add("五","5.1","pali-auto抢救后剥离、去重正字","adopt","同意先抢救18组再剥离，避免误删有效术语。")
add("五","5.2-1","kāma-guṇa五欲境/五欲","adopt","同意分工，不采一刀切。")
add("五","5.2-2","Sīvaka→尸婆迦","adopt","同意；#锚点不动。")
add("五","5.2-3","asmimāna→「我是」之慢","adopt-mod","同意与一般我慢区分。",
    "修改：全书定名「我是」之慢；首现须短夹注说明异于māna之我慢。")
add("五","5.2-4","nirodha灭/止息；寂灭→nibbuta","adopt-mod",
    "同意并明确作废v3「其他地方一般用寂灭」。保留固定偈「其止息是究竟之乐」。",
    "书稿落实走queue-d Q-D-009，按章+D22，不在阶段一改书。")
add("五","5.2-5","十福业事…之福德","adopt","同意；注销T1 Q4=b冲突。")
add("五","5.2-6","T40-13语言名口语/书面分工","adopt","同意从CSV细化。")
add("五","5.2-7","第九章supernatural例外","adopt","同意保留章名+章内「超自然现象」例外；重写附注9.1。")
add("五","5.2-8","典籍/三藏/如是语/论藏书名体例","adopt","同意Q-19四项。")
add("五","5.2-9","samādhi定力；vinaya禁戒律；vinipāta入表","adopt","同意四分；对比辨义时vinaya≠戒律。")
add("五","5.2-10","abhiññā五神通/六证智拆解","adopt","同意跨界句式。")
add("五","5.2-11","无取般涅槃维持+夹注","adopt","与6.2(3)一致；保留燃料训诂句。")
add("五","5.2-12","R4-r3/T1/citta/RT16-1/词族等","adopt","同意；心识仅限心识刹那/心识过程。")
add("五","5.2-13","其余11组专项定名","adopt","按推荐方案A。")
add("五","5.3","高危词条补库","adopt","同意补阿毗达摩/律藏/防错边界；阶段二按章消化，不一次改完全书。")
add("六","6.1","阶段二衔接","adopt","已写入PROJECT-PLAN-D/workflow-d；专家0书稿项入queue-d。")
add("六","6.2","不重开底线六条","adopt","全部维持：比丘们；心识刹那；无取般涅槃；第九章章名；脚注数量；RB01-1与敬称一次落实。")

# Expert0 supplemental (not in user-request or needing explicit reject)
supp = [
    ("S1","introduction-to-the-middle-way.md 标题写「专家2视角」","内容实为规范诊断长报告，仍作专家0资料；HTML与台账注明标题笔误，不丢弃。","adopt"),
    ("S2","专家0多章建议彻底废除拉丁冻结","与user-request 3.1及结构安全目标冲突。","reject"),
    ("S3","dependent-origination建议恢复诸比丘","撞6.2(1)。","reject"),
    ("S4","calm-and-insight建议cittakkhaṇa改回心刹那","撞6.2(2)。","reject"),
    ("S5","nibbana章质疑无取般涅槃主名","撞6.2(3)；仅加夹注。","reject"),
    ("S6","要求改第九章章名","撞6.2(4)。","reject"),
    ("S7","删脚注/改脚注总数","撞6.2(5)。","reject"),
    ("S8","faith章反对数字与汉字间ASCII空格","与既定1.5及user-request 2.5冲突；保留空格。","reject"),
    ("S9","指南考古层/编号跳号/4.1五表/清单过时项","user-request 1.1已覆盖；阶段一顺手修悬空指针与清单，不重构。","adopt"),
    ("S10","R12-2正反例写反、RT15-5自挂违规斜杠、#17错例","纳入2.4修订时一并改正文例句。","adopt"),
]

discuss = [
    dict(id="D-A", title="拉丁白名单：sambuddhaṁ 是否留在第一级",
         a="留在第一级免批直接改",
         b="移入第二级：先对勘原偈/VRI再改或入P-xx（推荐）",
         c="本轮一律不改该形，只登记待决",
         rec="B", why="此条是语法格位（呼格/业格），不是字母typo；与upekkhā缺长音等真正拼写错误不同。误改有偈颂风险。"),
    dict(id="D-B", title="asmimāna 中文定名形态",
         a="「我是」之慢（推荐；首现短夹注）",
         b="我是慢（无引号）",
         c="有我慢／存在慢（更白话，但易与māna混淆）",
         rec="A", why="需在书面上与「我慢」(māna)一眼可分；引号标出「我是」对应 asmi。"),
    dict(id="D-C", title="nav首页短名书名号",
         a="维持现状 nav「佛法」（无书名号），1.1写明为例外（推荐）",
         b="改为「《佛法》」并同步titlepage可见短名",
         c="暂不写入1.1，留待阶段四",
         rec="A", why="nav已是「佛法」；强加书名号会牵动目录视觉，收益小。授权例外即可结案。"),
]

counts = dict(adopt=0, adopt_mod=0, reject=0, discuss=len(discuss))
for it in items:
    if it["status"]=="adopt": counts["adopt"]+=1
    elif it["status"]=="adopt-mod": counts["adopt_mod"]+=1
    elif it["status"]=="reject": counts["reject"]+=1
for s in supp:
    if s[3]=="adopt": counts["adopt"]+=1
    elif s[3]=="reject": counts["reject"]+=1

status_lab = {
    "adopt": ("采纳", "#3fb950"),
    "adopt-mod": ("修改后采纳", "#d29922"),
    "reject": ("不采纳", "#f85149"),
    "discuss": ("需商量", "#a371f7"),
}

rows = []
for it in items:
    lab, color = status_lab[it["status"]]
    rows.append(f"""<tr>
<td>{esc(it['mod'])}</td><td><code>{esc(it['id'])}</code></td><td>{esc(it['title'])}</td>
<td><span class="badge" style="background:{color}">{lab}</span></td>
<td>{esc(it['reason'])}{'<br><em>'+esc(it['note'])+'</em>' if it['note'] else ''}</td>
</tr>""")

supp_rows = []
for sid, title, reason, st in supp:
    lab, color = status_lab[st]
    supp_rows.append(f"<tr><td><code>{esc(sid)}</code></td><td>{esc(title)}</td><td><span class=\"badge\" style=\"background:{color}\">{lab}</span></td><td>{esc(reason)}</td></tr>")

disc_html = []
for d in discuss:
    disc_html.append(f"""<article class="disc">
<h3>{esc(d['id'])}. {esc(d['title'])}</h3>
<ul>
<li><b>A</b>：{esc(d['a'])}</li>
<li><b>B</b>：{esc(d['b'])}</li>
<li><b>C</b>：{esc(d['c'])}</li>
</ul>
<p><b>推荐 {esc(d['rec'])}</b>：{esc(d['why'])}</p>
</article>""")

css = """
:root{color-scheme:dark}
body{background:#0d1117;color:#e6edf3;font:15px/1.65 ui-sans-serif,system-ui,"PingFang SC","Noto Sans CJK SC",sans-serif;margin:0 auto;max-width:1100px;padding:24px}
h1,h2,h3{color:#9cdcfe}h1{font-size:22px}h2{font-size:18px;border-bottom:1px solid #30363d;padding-bottom:6px;margin-top:28px}h3{font-size:15px}
a{color:#58a6ff}
.card{border:1px solid #30363d;border-radius:8px;background:#161b22;padding:14px 16px;margin:14px 0}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;color:#0d1117;font-weight:700;font-size:12px}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{border:1px solid #30363d;padding:8px 10px;vertical-align:top}
th{background:#21262d;color:#9cdcfe;text-align:left}
tr:nth-child(even){background:#12161c}
.stats span{display:inline-block;margin:4px 10px 4px 0;padding:6px 10px;border-radius:6px;background:#21262d}
.disc{border-left:3px solid #a371f7;padding-left:12px;margin:12px 0}
.muted{color:#8b949e}
code{background:#21262d;padding:1px 5px;border-radius:4px}
.warn{color:#d29922}
.ok{color:#3fb950}
.bad{color:#f85149}
"""

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Reader-D 阶段一审阅：规范与词表增量方案</title>
<style>{css}</style>
</head>
<body>
<h1>Reader-D 阶段一审阅 HTML</h1>
<p class="muted">供商量 / 审阅 / 批准。批准前：不改 43 个书稿 md；不把 revision-guide.md、reader-style-guide.md、glossary-final.csv 写成生效版；不改 tools/latin-allow.json；不 push。</p>
<p class="muted">分支 <code>m-review-reader-d</code> · 输入：专家0 全部 23 个 md（含 user-request）· 对照现行两份指南与 glossary-final.csv</p>

<div class="card stats">
<h2 style="margin-top:0;border:0">摘要计数</h2>
<p>
<span class="ok">采纳 {counts['adopt']}</span>
<span class="warn">修改后采纳 {counts['adopt_mod']}</span>
<span class="bad">不采纳 {counts['reject']}</span>
<span style="color:#a371f7">需商量 {counts['discuss']}</span>
</p>
<p>说明：计数按 user-request 拆条 + 专家0补充关键点。阶段一<strong>无书稿 diff</strong>（不伪造左右对照）。拟改条文见 <code>proposed-revision-guide-notes.md</code>；书稿问题清单见 <code>reader-kit/queue-d.md</code>（Q-D-001–044）。</p>
</div>

<div class="card">
<h2 style="margin-top:0;border:0">独立判断总述</h2>
<ul>
<li>user-request 总体方向合理，且与专家0分章实证高度同向；阶段一采用<strong>增量修补</strong>正确。</li>
<li>拉丁机制：同意「不废除 + 四类免请示 + 仍逐处登记」。这与 frozen_check 的 file+line+before+after 模型一致。</li>
<li>6.2 不重开底线全部维持；专家0反向意见在补充表中否决。</li>
<li>真正需要你拍板的只有下方 3 条商量项；其余修改后采纳项若你无异议，批准后即按修改口径写入规范。</li>
</ul>
</div>

<h2>一、user-request 逐条结论</h2>
<table>
<thead><tr><th>模块</th><th>编号</th><th>议题</th><th>结论</th><th>理由</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody>
</table>

<h2>二、专家0补充关键点（user-request 未单列或需显式表态）</h2>
<p class="muted">已归并同类，不逐句搬迁22份报告。分章书稿硬伤见 queue-d。</p>
<table>
<thead><tr><th>ID</th><th>要点</th><th>结论</th><th>理由</th></tr></thead>
<tbody>
{''.join(supp_rows)}
</tbody>
</table>

<h2>三、需用户商量（A/B/C + 推荐）</h2>
{''.join(disc_html)}

<h2>四、拉丁／巴利冻结方案（单列推荐）</h2>
<div class="card">
<h3>绝对冻结</h3>
<p>URL与#锚点；经号与出处点号；脚注序号与数量；配图文件与alt；Dhamma/dhamma原则B；h1/nav/yml；第九章章名。</p>
<h3>四类免批登记（推荐采纳；批准前不改 latin-allow.json）</h3>
<ol>
<li>邻句冗余复注精简</li>
<li>同一套法数内部T40-11对称</li>
<li>消裸巴利、去-s、普通巴利小写</li>
<li>第一级白名单拼写（建议将 sambuddhaṁ 条移出，见商量 D-A）</li>
</ol>
<p><strong>强调：</strong>「自动准入」= 免逐条请示，<strong>不是</strong>跳过检查。每处仍写 latin-allow.json（file/line/before/after/round/why）。</p>
<h3>复注与对称</h3>
<p>取消同章不复注硬限；保留紧邻无辨义可删的软原则；T40-11收窄为同一套法数内部。</p>
<h3>链接显示名</h3>
<p>仅方括号内中文经名与书中同步；纯代码出处与#锚点不动。</p>
</div>

<h2>五、《Reader-D 阶段一生效裁决总表》草案</h2>
<p>全文见 <code>proposed-revision-guide-notes.md</code> §0。批准后贴入两份规范文首；旧条文保留原文并标作废，不抹掉。</p>

<h2>六、将进入 queue-d 的正文问题（只列不改书）</h2>
<div class="card">
<p>完整表：<code>_buddhadhamma/reader-kit/queue-d.md</code></p>
<ul>
<li><b>A类</b> Q-D-001–018：规范更新后须全书落实（括注、复注、等号、斜杠、引号、敬称、nirodha、kāma-guṇa、第九章例外、samādhi、典籍名、十福业事、导论人称、脚注保号改写、禁「靠」、词表落实）。</li>
<li><b>B类</b> Q-D-019–041：专家0分章硬伤（按 D01–D21 消化）。</li>
<li><b>B7</b> Q-D-042–044：配图勘误；Ch.18正文错引立即改。</li>
<li><b>C类</b>：6.2六条不重开，不入修改队。</li>
</ul>
</div>

<h2>七、待决编号</h2>
<p>现有最高 <code>P-028</code>。阶段一三项商量若你当场定案，<strong>不新开P</strong>。若有保留，再从 <code>P-029</code> 起编入 pending-items.md 的 Reader-D 节。</p>

<h2>八、本交付未做之事（确认）</h2>
<ul>
<li>未修改任何书稿 md</li>
<li>未覆盖正式 revision-guide / reader-style-guide / glossary-final.csv</li>
<li>未修改 tools/latin-allow.json</li>
<li>未 push</li>
</ul>

<p class="muted">Agent：Buddhadhamma · Reader-D 阶段一 · 时区 Asia/Shanghai</p>
</body>
</html>
"""
out.write_text(html, encoding="utf-8")
print("wrote", out, "bytes", out.stat().st_size)
print("COUNTS", counts)
print("items", len(items), "supp", len(supp), "discuss", len(discuss))
