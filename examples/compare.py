"""Build an offline UX comparison from local screenshots. Python 3.9+."""
import argparse
import base64
import json
from pathlib import Path


def screenshot(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"이미지 경로를 확인하세요 — {name}")
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        kind = "png"
    elif data.startswith(b"\xff\xd8\xff"):
        kind = "jpeg"
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        kind = "webp"
    else:
        raise ValueError(f"PNG, JPEG, WebP 파일만 지원합니다 — {name}")
    return f"data:image/{kind};base64," + base64.b64encode(data).decode("ascii")


def build(source):
    rows = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("한 개 이상의 비교 사례를 배열로 넣어 주세요.")
    keys = "title device size state status problem change term evidence base head"
    allowed = set(keys.split()) | {"tested", "capture", "before", "after", "code"}
    cache, images = {}, []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"{i}번 사례 형식을 확인하세요.")
        row = {key: value for key, value in row.items() if key in allowed}
        rows[i - 1] = row
        if row.get("code") is not None and not isinstance(row["code"], str):
            raise ValueError(f"{i}번 사례의 code는 파일 위치를 적은 문자열이어야 합니다.")
        for key in keys.split():
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"{i}번 사례의 {key} 항목을 확인하세요.")
        if row["status"] not in ("통과", "부분 해결", "실패", "미실행"):
            raise ValueError(f"{i}번 판정은 통과, 부분 해결, 실패, 미실행 중 하나입니다.")
        for key in ("tested", "capture", "before", "after"):
            value = row.get(key)
            if value is not None and not isinstance(value, str):
                raise ValueError(f"{i}번 사례의 {key}는 문자열이어야 합니다.")
            row[key] = (value or "").strip() or None
        if row["before"] is None and row["after"] is None:
            continue
        if not row["capture"]:
            raise ValueError(f"{i}번 사례의 capture 버전을 확인하세요.")
        for key in ("before", "after"):
            name = row.get(key)
            if not isinstance(name, str) or not name:
                raise ValueError(f"{i}번 사례의 {key} 캡처가 없습니다.")
            if name not in cache:
                cache[name] = len(images)
                images.append(screenshot(source.resolve().parent, name))
            row[key] = cache[name]
    payload = json.dumps([rows, images], ensure_ascii=False).replace("<", "\\u003c")
    return PAGE.replace("/*DATA*/", payload)


PAGE = """<!doctype html>
<html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'">
<title>화면 전후 비교</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f6fa;color:#17263a;font:16px/1.55 system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:1190px;margin:auto;padding:32px 4%}header,.bar,.filters,nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
header,.bar{justify-content:space-between}h1,h2,p,figure{margin:0}h1{font-size:clamp(24px,4vw,34px);letter-spacing:-.04em}
h2{font-size:22px}small,figcaption,label,footer{color:#475870;font-size:14px}
button,select{padding:8px 14px;border:1px solid #8795aa;background:white;color:inherit;border-radius:10px;min-height:44px;font:inherit;max-width:100%;cursor:pointer}
:focus-visible{outline:3px solid #2361ca;outline-offset:3px}button:disabled{opacity:.5;cursor:default}
[aria-pressed=true]{background:#164cbc;color:white;border-color:#164cbc}
.filters{margin:18px 0}.filters label{flex:1;min-width:min(142px,100%)}select{display:block;width:100%;margin-top:4px}
article{border:1px solid #dfe4ee;background:white;border-radius:20px;padding:clamp(14px,3vw,30px)}
#badge{border-radius:8px;padding:5px 10px;font-weight:650;color:#87370d;background:#fff0df}
#badge.good{color:#006348;background:#daf6ed}.meta{margin:6px 0 16px}#pictures,.notes{display:grid;grid-template-columns:1fr 1fr;gap:16px}
figure{min-width:0;background:#f3f5fa;border-radius:12px;padding:10px;align-self:start}img{display:block;width:100%;height:auto}
figcaption{font-weight:700;padding:0 0 8px}#pictures{margin:16px 0}#pictures.over{display:block;max-width:740px;margin:16px auto}
.over figure{position:relative;padding:0;overflow:hidden}.over #top{position:absolute;inset:0}.over #line{position:absolute;inset-block:0;width:3px;background:#174fe4;box-shadow:0 0 0 1px white}
input{width:100%;accent-color:#164cbc;min-height:40px}strong{display:block;font-size:14px;color:#204fa7;margin-bottom:4px}
.notes p{border-top:1px solid #e2e7f1;padding-top:14px}.bar{margin-top:14px}footer{margin:16px 0}#warning{color:#8b380d}
[hidden]{display:none!important}@media(max-width:650px){#pictures,.notes{grid-template-columns:1fr 1fr;gap:6px}.notes{grid-template-columns:1fr;gap:12px}figure{padding:3px}main{padding:18px 3%}button,select{font-size:14px;padding:8px}h2{font-size:19px}}
</style>
<main><header><h1>화면 전후 비교</h1><span id="summary"></span></header>
<div class="filters" id="filters"></div>
<article id="card"><header><h2 id="title" aria-live="polite"></h2><span id="badge"></span></header>
<p class="meta"><small id="meta"></small></p>
<p id="proof" role="status"></p><nav aria-label="비교 방식" id="modes"><button id="side">나란히</button><button id="over">겹쳐 보기</button><button id="single">한 장씩</button></nav>
<div id="pictures"></div><label id="slider" hidden>왼쪽은 변경 전, 오른쪽은 변경 후<input id="range" type="range" value="50" aria-label="변경 전 영역 비율"></label>
<p id="warning" role="status"></p><div class="notes" id="notes"></div></article>
<div class="bar"><button id="prev">← 이전</button><span id="position" role="status"></span><button id="next">다음 →</button></div>
<footer>캡처는 화면 배치를 보여 줍니다. 동작 판정은 검증 근거에서 확인하세요. 공유 전 개인정보를 확인하세요.</footer>
</main><script>
const [rows,images]=/*DATA*/;
const $=id=>document.getElementById(id);
const el=(tag,txt)=>{let n=document.createElement(tag);n.textContent=txt;return n};
let subset=rows,index=0,mode='side',version=0;
const filters=[];
for(const [k,label] of Object.entries({device:'환경',size:'창 크기',state:'데이터',status:'원래 판정',title:'화면'})){
 const box=el('label',label),s=el('select','');box.append(s);$('filters').append(box);
 s.add(new Option('전체',''));for(const v of new Set(rows.map(r=>r[k])))s.add(new Option(v,v));
 filters.push([k,s]);s.onchange=()=>{subset=rows.filter(r=>filters.every(([key,node])=>!node.value||r[key]===node.value));index=0;render()};
}
const current=r=>r.tested===r.head;
const states=new Array(images.length);
function proof(r){
 if(r.before==null)return '캡처 없음';
 const pair=[states[r.before],states[r.after]];
 if(pair.includes(false))return '캡처 확인 불가';
 if(pair.includes(undefined))return '캡처 확인 중';
 return r.capture===r.head?'캡처 일치':'캡처 버전 불일치';
}
function summary(){
 const count=fn=>rows.filter(fn).length;
 const missing=count(r=>['캡처 없음','캡처 확인 불가'].includes(proof(r)));
 const pending=count(r=>proof(r)==='캡처 확인 중');
 $('summary').textContent='전체 '+rows.length+'건 · 최종 버전 시험 통과 '+count(r=>current(r)&&r.status==='통과')+
 '건 · 판정 버전 확인 필요 '+count(r=>!current(r)&&r.status!=='미실행')+
 '건 · 캡처 누락·손상 '+missing+'건 · 촬영 버전 불일치 '+count(r=>r.before!=null&&r.capture!==r.head)+'건'+(pending?' · 확인 중 '+pending+'건':'');
 if(subset[index])$('proof').textContent=proof(subset[index]);
}
// 검사 중 동시에 해석하는 이미지 수를 제한한다.
let cursor=0;
async function inspectImages(){
 while(cursor<images.length){
  const i=cursor++,image=new Image();image.src=images[i];
  try{await image.decode();states[i]=true}catch{states[i]=false}
  image.removeAttribute('src');summary();
 }
}
function pressed(actual){
 for(const b of $('modes').children)b.setAttribute('aria-pressed',b.id===actual);
}
function split(){
 const x=$('range').value;$('top').style.clipPath='inset(0 '+(100-x)+'% 0 0)';$('line').style.left=x+'%';
}
$('range').oninput=split;
function render(){
 const r=subset[index],ticket=++version;
 $('card').hidden=!r;$('prev').disabled=index===0;$('next').disabled=index>=subset.length-1;
 $('position').textContent=r?(index+1)+' / '+subset.length:'조건에 맞는 화면이 없어요';
 if(!r)return;
 $('title').textContent=r.title;$('badge').textContent=r.status;$('badge').className=current(r)&&r.status==='통과'?'good':'';
 $('proof').textContent=proof(r);
 const verdict=r.status==='미실행'?'미실행':current(r)?'최종 버전 판정':'판정 버전 확인 필요';
 $('meta').textContent=[r.device,r.size,r.state,r.base+' → '+r.head,verdict,'시험 '+(r.tested||'미기재'),'촬영 '+(r.before==null?'없음':r.capture)+(r.before!=null&&r.capture!==r.head?' (버전 불일치)':'')].join(' · ');
 $('notes').replaceChildren();
 for(const [k,label] of Object.entries({problem:'어디가 불편했나요?',change:'어떻게 바꿨나요?',term:'알아둘 용어',evidence:'검증 근거',code:'관련 파일'})){
  if(!r[k])continue;let p=el('p','');p.append(el('strong',label),document.createTextNode(r[k]));$('notes').append(p);
 }
 const area=$('pictures');area.replaceChildren();area.className='';$('slider').hidden=true;$('warning').textContent='';
 $('modes').hidden=r.before==null;if($('modes').hidden)return;
 pressed(mode==='single'?'single':'side');
 const imgs=['before','after'].map((key,i)=>{
  let f=el('figure',''),img=new Image();img.alt=r.title+(i?' 변경 후':' 변경 전');
  img.src=images[r[key]];f.append(el('figcaption',i?'변경 후':'변경 전'),img);area.append(f);return img;
 });
 if(mode==='single')area.style.gridTemplateColumns='1fr';else area.style.gridTemplateColumns='';
 Promise.all(imgs.map(i=>i.decode())).then(()=>{
  if(ticket!==version||mode!=='over')return;
  const [a,b]=imgs;
  if(a.naturalWidth!==b.naturalWidth||a.naturalHeight!==b.naturalHeight){
   $('warning').textContent='이미지 크기가 달라 나란히 표시합니다.';return;
  }
  pressed('over');area.className='over';let f=el('figure',''),line=el('div','');line.id='line';a.id='top';f.append(b,a,line);area.replaceChildren(f);
  $('slider').hidden=false;split();
 }).catch(()=>{if(ticket===version)$('warning').textContent='이미지를 읽지 못했습니다. 캡처를 확인하세요.'});
}
for(const b of $('modes').children)b.onclick=()=>{mode=b.id;render()};
for(const [id,d] of [['prev',-1],['next',1]])$(id).onclick=()=>{index+=d;render();$('card').scrollIntoView()};
render();summary();inspectImages();inspectImages();
</script></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html":
            raise ValueError("출력 파일은 .html로 지정하세요.")
        page = build(args.source)
        with args.output.open("x", encoding="utf-8") as out:
            out.write(page)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
