"""Shared shell for the case study pages.

The nav and footer are LIFTED FROM projects.html at generation time, not
retyped, so the ten generated pages cannot drift from the other sixteen.
If the nav changes, regenerate rather than hand-editing ten files.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'projects.html')


def blocks():
    s = open(SRC).read()
    nav = s[s.index('  <!-- ============ SHARED NAV'):
            s.index('<!-- ============ /SHARED NAV ============ -->') + len('<!-- ============ /SHARED NAV ============ -->')]
    # A case study is UNDER Work, it is not Work. aria-current="true" marks
    # the section without a screen reader announcing it as this page.
    assert nav.count('href="/projects" aria-current="page"') == 1
    nav = nav.replace('href="/projects" aria-current="page"', 'href="/projects" aria-current="true"')
    foot = s[s.index('  <!-- ============ SHARED FOOTER'):
             s.index('<!-- ============ /SHARED FOOTER ============ -->') + len('<!-- ============ /SHARED FOOTER ============ -->')]
    return nav, foot


HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#FDF9F5">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">

  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://www.amberfugedi.com/projects/{slug}">

  <!-- Open Graph -->
  <meta property="og:type" content="article">
  <meta property="og:url" content="https://www.amberfugedi.com/projects/{slug}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="https://www.amberfugedi.com/og-image-v3.jpg">
  <meta property="og:image:alt" content="Amber Fugedi &#8212; senior marketing leader and consultant. Leading, consulting, building.">
  <meta property="og:image:width" content="2400">
  <meta property="og:image:height" content="1260">
  <meta property="og:site_name" content="Amber Fugedi">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="https://www.amberfugedi.com/og-image-v3.jpg">
  <meta name="twitter:image:alt" content="Amber Fugedi &#8212; senior marketing leader and consultant. Leading, consulting, building.">

  <!-- Fonts: preconnect + async load so nothing render-blocks -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Manrope:wght@400;500;600;700;800&display=swap">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Manrope:wght@400;500;600;700;800&display=swap" media="print" onload="this.media='all'">
  <noscript>
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Manrope:wght@400;500;600;700;800&display=swap">
  </noscript>

  <link rel="stylesheet" href="/styles.css">

  <!-- Structured data: Person + the breadcrumb this page actually has.
       No Article: a case study here has no honest publication date, and
       inventing one to satisfy a schema is a worse answer than omitting
       the type. -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Person",
        "@id": "https://www.amberfugedi.com/#amber",
        "name": "Amber Fugedi",
        "jobTitle": ["VP of Growth Marketing & Enablement", "Marketing Consultant"],
        "url": "https://www.amberfugedi.com/",
        "sameAs": ["https://www.linkedin.com/in/amberfugedi"],
        "worksFor": {{ "@type": "Organization", "name": "PERQ" }}
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.amberfugedi.com/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Work", "item": "https://www.amberfugedi.com/projects" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://www.amberfugedi.com/projects/{slug}" }}
        ]
      }}
    ]
  }}
  </script>
  <noscript><style>.reveal{{opacity:1;transform:none}}.glyph .stroke{{stroke-dashoffset:0}}.glyph .fill{{opacity:1}}.squiggle{{transform:none}}.reveal .tab-em::before,.reveal .tab-em::after{{opacity:1;transform:none}}</style></noscript>
</head>
<body class="page-sub page-case">

  <a class="skip-link" href="#main">Skip to content</a>
  <div class="aura" aria-hidden="true">
    <span class="aura-blob aura-blob-1"></span>
    <span class="aura-blob aura-blob-2"></span>
    <span class="aura-blob aura-blob-3"></span>
    <span class="aura-blob aura-blob-4"></span>
  </div>

'''

def anonymize(head):
    """Strip the employer from an anonymized case study's structured data.

    The Person schema carries worksFor: PERQ on every page of the site,
    which is accurate and useful everywhere except here. On a page whose
    whole premise is that the organization is not named, structured data
    naming the author's employer beside a case study about leading a
    marketing function is the identification the page is trying not to
    make. Section 17 of the brief names structured data explicitly.
    """
    line = '        "sameAs": ["https://www.linkedin.com/in/amberfugedi"],\n'
    works = '        "worksFor": { "@type": "Organization", "name": "PERQ" }\n'
    assert head.count(works) == 1, 'worksFor not found, check the head template'
    # The current job title identifies the role this page declines to name,
    # beside an account of doing that job. Same leak as worksFor, one field
    # over. It stays on every other page.
    title = re.search(r'^\s*"jobTitle": \[[^\]]*\],\n', head, re.M)
    assert title, 'jobTitle not found, check the head template'
    head = head[:title.start()] + head[title.end():]
    # drop worksFor, and the trailing comma on the line above it
    head = head.replace(line + works, '        "sameAs": ["https://www.linkedin.com/in/amberfugedi"]\n')
    assert 'PERQ' not in head
    return head


CTA = '''
    <!-- ============ Pre-footer CTA ============ -->
    <section class="cta-band-wrap" aria-label="Get in touch">
      <div class="wrap">
        <div class="cta-band reveal">
          <h2>{cta_h}</h2>
          <p>{cta_p}</p>
          <a class="btn btn-arrow" href="{cta_href}">{cta_label}</a>
        </div>
      </div>
    </section>
'''
