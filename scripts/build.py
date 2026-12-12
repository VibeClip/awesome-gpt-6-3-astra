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

from html import escape
from email.utils import parsedate_to_datetime

repo = 'https://github.com/VibeClip/awesome-gpt-6-3-astra'
clips = [r for r in rows if 'video' in r]
projects = [r for r in rows if 'video' not in r]
assert len({r['media_id'] for r in clips}) == len(clips)
assert all(r['video'].startswith('https://video.twimg.com/') and '/'+r['media_id']+'/' in r['video'] for r in clips)
picks = ['mylifcc','leo114119','janstevens','sharifshameem','golovko_art','MrTacticalX','UniverseIce','_nilni','EthanAI_Lab']
featured = [next(r for r in clips if r['author']==a) for a in picks]


def grid(items, prefix):
    out = ['<table>']
    for start in range(0,len(items),3):
        out.append('<tr>')
        for r in items[start:start+3]:
            title = escape(r['title'][i])
            date = parsedate_to_datetime(r['posted']).date()
            video,post = r['video'],r['url']
            out.extend(['<td width="33%" valign="top">',
                f'<a href="{video}"><img src="{prefix}{r["preview"]}" width="100%" alt="{title}"></a><br>',
                f'<b>{title}</b><br>',
                f'<sub><a href="{post}">@{r["author"]}</a> · {date}</sub><br>',
                f'<a href="{video}">▶ {watch}</a> · <a href="{post}">{source}</a> · <code>{r["tag"]}</code>'])
            if 'prompt' in r:
                out.append(f'<details><summary>📝 Prompt</summary>{escape(r["prompt"])}</details>')
            out.append('</td>')
        if len(items) - start < 3:
            out.append(f'<td colspan="{3-len(items)+start}"></td>')
        out.append('</tr>')
    return '\n'.join(out+['</table>'])


def listing(items):
    result=[f'| {project} | GitHub | {kind} |','| :--- | :--- | :--- |']
    for r in items:
        link=f'[{r["title"][i]}]({r["url"]})'
        if r['author']=='MiaAI-Lab':
            link+=f' · [📝 Prompt]({r["url"]}/blob/HEAD/001-brine-cathedral.txt)'
        result.append(f'| {link} | [{r["author"]}]({r["url"]}) | `{r["tag"]}` |')
    return '\n'.join(result)


for i,lang in enumerate(langs):
    def tr(s):
        return s.split('|')[i]
    watch=tr('Full video|完整视频|全編|전체 영상|Vídeo')
    source=tr('Post|原帖|元投稿|원문|Publicación')
    project=tr('Project|项目|プロジェクト|프로젝트|Proyecto')
    kind=tr('Format|类型|形式|유형|Tipo')
    browse=tr('Browse by category|按创作方向浏览|分野から探す|분야별 탐색|Explorar por categoría')
    start=tr('Editor’s picks|从这些作品开始|まずはこの9作|추천 작품|Selección')
    code=tr('Projects on GitHub|源码、实验与工具|GitHubプロジェクト|GitHub 프로젝트|Proyectos en GitHub')
    summary=tr('Explore a reconstructed city, play a rhythm game or listen to a score written in code.|走进重建的古城，玩一局太鼓游戏，听一首用代码写成的曲子。|古都を歩き、太鼓をたたき、コードで書かれた音楽に耳を傾けよう。|복원된 도시를 걷고 리듬 게임을 즐기며 코드로 만든 음악을 들어보세요.|Recorre una ciudad reconstruida, juega al ritmo del taiko o escucha música escrita en código.')
    intro=tr('VibeClip collects GPT-6.3 Astra creations, benchmarks and API applications. Click a preview to watch the full clip or open the post for the creator’s process.|VibeClip 整理的 GPT-6.3 Astra 创作案例、评测与 API 应用。点击动图观看完整演示，打开原帖查看作者的制作过程。|VibeClipが集めたGPT-6.3 Astraの作品、評価実験、API活用例。プレビューから全編へ、元投稿から制作過程へ進めます。|VibeClip이 모은 GPT-6.3 Astra 작품과 벤치마크, API 활용 사례입니다. 미리보기에서 전체 영상을, 원문에서 제작 과정을 확인하세요.|VibeClip reúne obras, pruebas y aplicaciones de la API de GPT-6.3 Astra. Abre la vista previa para ver el vídeo o la publicación para conocer el proceso.')
    count=tr('cases|个案例|件|개 사례|casos')
    detail=tr('Explore|查看分类|一覧|전체 보기|Ver categoría')
    nav=' · '.join(f'<a href="{f}">{n}</a>' for n,f in zip(names,files))
    home=[f'<p align="center"><a href="https://awesome.re"><img alt="Awesome" src="https://awesome.re/badge.svg"></a> <a href="{repo}/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/VibeClip/awesome-gpt-6-3-astra?style=flat"></a> <img alt="Cases" src="https://img.shields.io/badge/cases-{len(rows)}-18786f"></p>',
          '![GPT-6.3 Astra](assets/cover.svg)',
          f'<div align="center">\n<h1>Awesome GPT-6.3 Astra</h1>\n<p><b>{summary}</b></p>\n<p>{nav}</p>\n</div>',
          intro,f'**{len(rows)} {count}** · X × {len(clips)} · GitHub × {len(projects)} · [{start}](#featured) · [{code}](#github-projects)',
          f'<a id="browse"></a>\n\n## {browse}']
    table=[f'| {browse} | X | GitHub | Σ | {detail} |','| :--- | ---: | ---: | ---: | :--- |']
    sections=[]
    for key,label in cats.items():
        title=tr(label)
        videos=[r for r in clips if r['category']==key]
        repos=[r for r in projects if r['category']==key]
        total=len(videos)+len(repos)
        path=f'categories/{lang}/{key}.md'
        table.append(f'| [{title}](#{key}) | {len(videos)} | {len(repos)} | **{total}** | [{detail} →]({path}) |')
        back=f'[← Awesome GPT-6.3 Astra](../../{files[i]}#browse)'
        parts=[back,f'# {title} · {total}']
        if repos:
            parts+=[listing(repos)]
        parts+=[grid(videos,'../../'),back]
        save(path,parts)
        sections += [f'<a id="{key}"></a>\n\n## [{title} · {total}]({path})',grid(videos,''),f'[↑ {browse}](#browse) · [{detail} →]({path})']
    home+=['\n'.join(table),f'<a id="featured"></a>\n\n## {start}',grid(featured,''),
           f'<a id="github-projects"></a>\n\n## {code}',listing(projects)]
    save(files[i],home+sections+['[Data](data/cases.json) · [Sources & rights](SOURCES.md)'])
print(len(rows),'cases,',len(clips),'animations,',len(langs),'languages')
