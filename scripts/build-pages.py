"""Build the standalone GitHub Pages edition from the public sample stories."""
import argparse
import json
from datetime import datetime, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

SITE = Path(__file__).resolve().parents[1] / "app" / "demo"
def page(title, content):
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · 星屿手记</title><link rel="stylesheet" href="theme.css"><link rel="alternate" type="application/rss+xml" href="rss.xml" title="星屿手记"><script src="reader.js" defer></script></head>
<body><a class="skip" href="#main">跳到正文</a><header class="bar"><nav><a class="brand" href="index.html">星屿手记</a><div><a href="index.html#journal">文章</a><a href="about.html">关于</a><a href="rss.xml">RSS</a><button id="theme" aria-label="切换明暗主题">◐</button></div></nav></header>
<main id="main">{content}</main><footer>星屿手记 · Material Extra <a href="https://github.com/shawnhoa/material-extra">获取模板 ↗</a></footer></body></html>'''

def build(base_url):
    stories = sorted(json.loads((SITE / "stories.json").read_text(encoding="utf-8")), key=lambda row:row["date"], reverse=True)
    def card(s):
        return f'<a class="story" data-search="{escape(s["title"]+" "+s["tag"])}" href="{escape(s["slug"])}.html"><img src="{escape(s["cover"])}" alt="" loading="lazy"><small>{escape(s["tag"])} · {escape(s["date"])}</small><h3>{escape(s["title"])}</h3><p>{escape(s["excerpt"])}</p></a>'
    def write(name, body):
        (SITE / name).write_text(body, encoding="utf-8")
    first=stories[0]
    hero=f'<section class="hero"><div><small>FIELD NOTES / 星屿观察室</small><h1>沿途所见，<br>细细记下。</h1><p>一份关于海岸、山野和日常手作的观察手记。</p><a class="pill" href="{escape(first["slug"])}.html">读最新一篇 →</a></div><img src="{escape(first["cover"])}" alt="落日与层叠海岸的原创插画"></section>'
    write("index.html",page("首页",hero+'<section id="journal"><div class="section-head"><h2>近期手记</h2><label>搜索 <input id="search" type="search" placeholder="标题或分类"></label></div><div class="grid">'+''.join(map(card,stories))+'</div><p id="empty" hidden>没有匹配的文章。</p></section>'))
    for s in stories:
        sections=''.join(f'<section id="s{i}"><h2>{escape(h)}</h2><p>{escape(p)}</p></section>' for i,(h,p) in enumerate(s["sections"],1))
        toc=''.join(f'<a href="#s{i}">{escape(h)}</a>' for i,(h,_) in enumerate(s["sections"],1))
        latest=''.join(f'<a href="{escape(r["slug"])}.html"><img src="{escape(r["cover"])}" alt=""><span>{escape(r["title"])}</span></a>' for r in stories[:5])
        heading=f'<header class="article-head"><small>{escape(s["tag"])} · {escape(s["date"])}</small><h1>{escape(s["title"])}</h1><p>{escape(s["excerpt"])}</p></header><img class="cover" src="{escape(s["cover"])}" alt="">'
        author='<section class="byline"><span class="avatar" aria-hidden="true">屿</span><strong>星屿编辑部</strong><small><a rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> 许可协议</small><div><a href="about.html">关于作者</a> · <a href="rss.xml">订阅 RSS</a></div></section>'
        write(s["slug"]+'.html',page(s["title"],heading+'<div class="layout"><article class="prose">'+sections+'</article><aside><div class="rail"><section><h2>文章目录</h2>'+toc+'</section><section class="latest"><h2>最近发布</h2>'+latest+'</section></div></aside></div>'+author))
    write("about.html",page("关于",'<section class="article-head"><small>ABOUT / 关于</small><h1>星屿编辑部</h1><p>一个虚构的田野笔记编辑部。我们用六篇原创短文与六张风景插画，演示如何把一个文件夹变成可以阅读和订阅的网站。</p><a class="pill" href="index.html#journal">浏览所有手记 →</a></section>'))
    rss=ET.Element('rss',version='2.0');channel=ET.SubElement(rss,'channel')
    for key,val in [('title','星屿手记'),('description','海岸、山野与手作观察'),('link',base_url)]:ET.SubElement(channel,key).text=val
    for s in stories:
        item=ET.SubElement(channel,'item')
        url=base_url+s['slug']+'.html'
        for key,val in [('title',s['title']),('description',s['excerpt']),('link',url),('guid',url),('pubDate',format_datetime(datetime.fromisoformat(s['date']).replace(tzinfo=timezone.utc),usegmt=True))]:ET.SubElement(item,key).text=val
    ET.ElementTree(rss).write(SITE/'rss.xml',encoding='utf-8',xml_declaration=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--base-url',default='https://shawnhoa.github.io/material-extra/')
    base=parser.parse_args().base_url
    if urlparse(base).scheme not in ('http','https') or not urlparse(base).netloc:parser.error('base URL must be an absolute HTTP(S) address')
    build(base.rstrip('/')+'/')
