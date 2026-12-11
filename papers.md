---
layout: default
title: Papers
permalink: /papers/
math: false
---
<h1>Papers</h1>
{% assign papers = site.papers | sort: 'date' | reverse %}
{% if papers.size > 0 %}
<ol class="paper-list">
  {% for paper in papers %}
  <li>
    <a href="{{ paper.url | relative_url }}">{{ paper.title | escape }}</a>
    {% if paper.authors %}<br>{{ paper.authors | escape }}{% endif %}
    {% if paper.venue or paper.date %}<br><span class="meta">{% if paper.venue %}{{ paper.venue | escape }}{% endif %}{% if paper.venue and paper.date %} · {% endif %}{% if paper.date %}{{ paper.date | date: '%Y' }}{% endif %}</span>{% endif %}
  </li>
  {% endfor %}
</ol>
{% else %}
<p>No papers listed yet.</p>
{% endif %}
