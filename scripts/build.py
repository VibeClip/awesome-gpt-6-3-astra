from pathlib import Path
import json, sys
from PIL import Image

root = Path(__file__).resolve().parents[1]
rows = json.loads((root/'data/cases.json').read_text())
langs = ['en','zh-CN','ja','ko','es']
names = ['English','简体中文','日本語','한국어','Español']
files = ['README.md']+[f'README.{l}.md' for l in langs[1:]]
cats = dict(zip('worlds play film web music tools'.split(),[
'3D & architecture|3D 与建筑重建|3Dと建築|3D와 건축|3D y arquitectura',
'Games & simulation|游戏与模拟|ゲームとシミュレーション|게임과 시뮬레이션|Juegos y simulación',
'Film & motion|影像与动画|映像とアニメーション|영상과 애니메이션|Cine y animación',
'Web & design|网页与设计|ウェブとデザイン|웹과 디자인|Web y diseño',
'Music & sound|音乐与声音|音楽と音響|음악과 소리|Música y sonido',
'Tools & analysis|工具与分析|ツールと分析|도구와 분석|Herramientas y análisis']))
assert len(set(r['url'] for r in rows)) == len(rows)
for r in rows:
    assert r['category'] in cats and len(r['title']) == len(langs)
    if 'x.com/' in r['url']:
        with Image.open(root/r['preview']) as im:
            assert im.n_frames > 1 and im.info['loop'] == 0
            im.seek(im.n_frames-1)
            im.load()

def save(path, parts):
    p = root/path
    body = '\n\n'.join(parts)+'\n'
    if '--check' in sys.argv:
        assert p.read_text() == body, path
    else:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body)

for i,lang in enumerate(langs):
    def tr(s):
        return s.split('|')[i]
    intro = tr('Explore GPT-6.3 Astra through creator demos, source code and API projects. Follow each link for the full post or project. Model use is based on creator reports.|从作者演示、源码和 API 应用了解 GPT-6.3 Astra。点击作品查看完整原帖或项目。模型使用情况以作者披露为准。|作者のデモ、コード、API応用からGPT-6.3 Astraを探る。モデルの利用情報は作者の申告に基づきます。|제작자의 데모와 코드, API 프로젝트로 GPT-6.3 Astra를 살펴보세요. 모델 사용 정보는 제작자가 밝힌 내용입니다。|Explora GPT-6.3 Astra mediante demos, código y aplicaciones de API. El uso del modelo se basa en lo declarado por sus autores.')
    home = ['# Awesome GPT-6.3 Astra [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)','![GPT-6.3 Astra](assets/cover.svg)',' · '.join(f'[{n}]({f})' for n,f in zip(names,files)),intro]
    nav=[]
    cards=[]
    for key,label in cats.items():
        group=[r for r in rows if r['category']==key]
        path=f'categories/{lang}/{key}.md'
        nav.append(f'[{tr(label)}]({path}) ({len(group)})')
        parts=[f'# {tr(label)} · {len(group)}',f'[← Awesome GPT-6.3 Astra](../../{files[i]})']
        cards.append(f'## [{tr(label)}]({path})')
        for r in group:
            url=r['url']
            card=[f"### [{r['title'][i]}]({url})",f"{r['author']} · "+('X' if 'preview' in r else 'GitHub')]
            if 'preview' in r:
                card.append(f"[![{r['title'][i]}]({r['preview']})]({url})")
                parts+=card[:2]+[card[2].replace('(assets/','(../../assets/'),r['posted']]
            else:
                if 'MiaAI' in url:
                    card.append('[Brine Cathedral · Prompt]('+url+'/blob/HEAD/001-brine-cathedral.txt)')
                parts+=card
            cards+=card
        save(path,parts)
    save(files[i],home+['**'+str(len(rows))+'** · '+' / '.join(nav)]+cards+['[Data](data/cases.json) · [Sources & rights](SOURCES.md)'])
print(len(rows),'entries,',len(langs),'languages')
